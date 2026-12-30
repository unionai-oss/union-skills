"""Deploy this dashboard as an app on Union: ``python deploy.py`` from the project root."""

from pathlib import Path

import flyte
import flyte.app
import flyte.remote

env = flyte.app.AppEnvironment(
    name="weekly-bookings",
    image=flyte.Image.from_debian_base(python_version=(3, 12)).with_pip_packages(
        "streamlit==1.69.0", "pandas"
    ),
    args="streamlit run app.py --server.port 8080 --server.headless true",
    port=8080,
    resources=flyte.Resources(cpu=1, memory="1Gi"),
    include=["app.py", "scheme_ui.py", "scheme.json", ".streamlit/config.toml"],
)

if __name__ == "__main__":
    # The code bundle is rooted at this folder, so `streamlit run app.py` and the theme are found.
    flyte.init_from_config(root_dir=Path(__file__).parent)
    flyte.deploy(env)
    print(flyte.remote.App.get(env.name).endpoint)
