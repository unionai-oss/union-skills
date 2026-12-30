"""Start a scheme's preview from its mounted folder, so Streamlit finds ``.streamlit/config.toml``."""

import os
from pathlib import Path

SCHEME_DIR = Path("/tmp/scheme")

theme = SCHEME_DIR / ".streamlit" / "config.toml"
print(f"scheme files: {sorted(str(p.relative_to(SCHEME_DIR)) for p in SCHEME_DIR.rglob('*'))}")
print(f"theme: {theme if theme.is_file() else 'none, Streamlit defaults'}", flush=True)

os.chdir(SCHEME_DIR)
os.execvp(
    "streamlit",
    ["streamlit", "run", "preview.py", "--server.port", "8080", "--server.headless", "true"],
)
