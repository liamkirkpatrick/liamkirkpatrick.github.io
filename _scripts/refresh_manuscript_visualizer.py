"""Refresh only the encrypted manuscript viewer. Never build from the website."""

import getpass
from pathlib import Path
import shutil
import sys

from refresh_alhic2501 import SITE, refresh


VIEWER = (Path.home() / "Desktop/UW/paper3/Allan_Hills_summary/side_projects"
          / "manuscript_visualizer/viewer.html")
PAGE = Path("tools/manuscript_visualizer/index.html")


if __name__ == "__main__":
    if len(sys.argv) > 2 or not sys.stdin.isatty():
        raise SystemExit("Run interactively: python3 _scripts/refresh_manuscript_visualizer.py [external-viewer.html]")
    source = Path(sys.argv[1]).expanduser() if len(sys.argv) == 2 else VIEWER
    password = getpass.getpass("Viewer password: ")
    if not password or password != getpass.getpass("Confirm password: "):
        raise SystemExit("Enter matching, nonempty passwords.")
    refresh(source, password, PAGE)
    # Match Quarto's resource copy without regenerating unrelated site pages.
    deployed = SITE / "docs" / PAGE
    deployed.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SITE / PAGE, deployed)
    print(f"Copied encrypted page to docs/{PAGE}")
