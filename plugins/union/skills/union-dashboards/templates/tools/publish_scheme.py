"""Publish a scheme folder as the next version of artifact ``scheme-<name>`` and deploy its app.

    python publish_scheme.py <scheme-folder>

The upload runs as a task on this machine so that subfolders (``.streamlit/``) are kept; it
writes with the user's own cloud credentials. Prints one JSON line: artifact, version, url.
"""

import argparse
import asyncio
import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path

import flyte
import flyte.remote
from flyte.io import Dir
from flyte.remote import Artifact

env = flyte.TaskEnvironment(name="union-dashboards-publish")

# Never published: caches and editor files left in the scheme folder.
LEFTOVERS = ("__pycache__", "*.pyc", ".DS_Store", ".ipynb_checkpoints")


@env.task
async def upload_scheme(src: str) -> Dir:
    # Inside a task, Dir.from_local writes to the run's storage path and keeps subfolders.
    return await Dir.from_local(src)


def storage_prefix() -> str:
    """The project's storage prefix, as Union hands it out for uploads. Nothing is uploaded."""
    from flyte._initialize import get_client, get_init_config
    from flyteidl2.dataproxy import dataproxy_service_pb2

    cfg = get_init_config()
    request = dataproxy_service_pb2.CreateUploadLocationRequest(
        project=cfg.project,
        domain=cfg.domain,
        org=cfg.org or "",
        filename="probe",
        filename_root="union-dashboards",
        content_md5=hashlib.md5(b"").digest(),
    )
    response = asyncio.run(get_client().dataproxy_service.create_upload_location(request))
    return response.native_url.rsplit("/union-dashboards/", 1)[0]


def next_version(artifact: str) -> str:
    numbers = [
        int(m.group(1))
        for a in Artifact.listall(name=artifact)
        if (m := re.fullmatch(r"v(\d+)", a.version or ""))
    ]
    return f"v{max(numbers, default=0) + 1}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder.resolve()

    manifest = folder / "scheme.json"
    scheme = json.loads(manifest.read_text())
    artifact = f"scheme-{scheme['name']}"

    # The code bundle is rooted at this folder, so the app finds run_preview.py by name.
    flyte.init_from_config(root_dir=Path(__file__).parent)
    version = next_version(artifact)
    scheme["version"] = version
    manifest.write_text(json.dumps(scheme, indent=2) + "\n")

    with tempfile.TemporaryDirectory() as tmp:
        clean = Path(tmp) / folder.name
        shutil.copytree(folder, clean, ignore=shutil.ignore_patterns(*LEFTOVERS))
        run = flyte.with_runcontext(
            mode="local", raw_data_path=f"{storage_prefix()}/union-dashboards/{artifact}"
        ).run(upload_scheme, src=str(clean))
        uploaded = run.outputs()[0]

    Artifact.create(
        uploaded,
        name=artifact,
        version=version,
        description=scheme.get("description", ""),
        attrs={"union-dashboards": "scheme"},
        external_ref="union-dashboards/scheme",
    )

    from scheme_app import scheme_app

    flyte.deploy(scheme_app(scheme["name"], version))
    url = flyte.remote.App.get(artifact).endpoint
    print(json.dumps({"artifact": artifact, "version": version, "url": url}))


if __name__ == "__main__":
    main()
