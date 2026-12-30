"""The app that shows a published scheme: it mounts one artifact version and runs its preview."""

import flyte
import flyte.app
from flyte.app import ArtifactValue, Parameter


def scheme_app(name: str, version: str) -> flyte.app.AppEnvironment:
    return flyte.app.AppEnvironment(
        name=f"scheme-{name}",
        image=flyte.Image.from_debian_base(python_version=(3, 12)).with_pip_packages(
            "streamlit==1.69.0", "pandas"
        ),
        args="python run_preview.py",
        port=8080,
        resources=flyte.Resources(cpu=1, memory="1Gi"),
        include=["run_preview.py"],
        parameters=[
            Parameter(
                name="scheme",
                value=ArtifactValue(name=f"scheme-{name}", version=version, type="directory"),
                mount="/tmp/scheme/",
            )
        ],
    )
