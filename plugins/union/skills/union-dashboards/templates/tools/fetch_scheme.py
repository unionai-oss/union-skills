"""Download one published scheme version into a folder.

    python fetch_scheme.py <scheme-name> <version-or-latest> <dest-folder>

Reads storage directly with the user's own cloud credentials. Prints the version it fetched.
"""

import argparse

import flyte
from flyte.io import Dir
from flyte.remote import Artifact


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("name")
    parser.add_argument("version")
    parser.add_argument("dest")
    args = parser.parse_args()

    flyte.init_from_config()
    artifact = Artifact.get(f"scheme-{args.name}", args.version)
    artifact.to_python(Dir).download_sync(args.dest)
    print(artifact.version)


if __name__ == "__main__":
    main()
