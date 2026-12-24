"""Run Burrow locally with `python app/dev.py`.

The first run creates `app/.venv`. Every run installs `requirements.txt` with pip,
using whatever package index pip is configured for, then starts `flask run`.
"""

import subprocess
import sys
import venv
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
VENV_DIR = APP_DIR / ".venv"
VENV_PYTHON = VENV_DIR / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")


def main() -> int:
    """Prepare the virtual environment and run the development server."""
    if sys.version_info[:2] != (3, 12):
        print(
            f"Burrow needs Python 3.12, but this is Python {sys.version.split()[0]}. "
            "On Windows, try: py -3.12 app/dev.py",
            file=sys.stderr,
        )
        return 1
    if not VENV_PYTHON.exists():
        venv.create(VENV_DIR, with_pip=True)
    installed = subprocess.call([
        VENV_PYTHON, "-m", "pip", "install", "--quiet", "--disable-pip-version-check",
        "-r", APP_DIR / "requirements.txt",
    ])
    if installed != 0:
        return installed
    try:
        return subprocess.call([VENV_PYTHON, "-m", "flask", "run", "--reload"], cwd=APP_DIR)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    sys.exit(main())
