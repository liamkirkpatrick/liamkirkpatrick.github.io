"""Encrypt the external standalone viewer for the Quarto site."""

import filecmp
import getpass
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


SITE = Path(__file__).resolve().parents[1]
VIEWER = (Path.home() / "Desktop/UW/paper3/Allan_Hills_summary/side_projects"
          / "ALHIC2501_sample_planning/viewer.html")
PAGE = Path("tools/alhic2501/index.html")


def refresh(source, password, page=PAGE):
    source = source.resolve(strict=True)
    # StatiCrypt copies files with unrecognized (including uppercase) extensions.
    if SITE in source.parents or source.suffix != ".html" or not source.is_file():
        raise SystemExit("Choose a standalone HTML viewer outside the website.")
    cli = Path.home() / ".local/share/alhic2501/node_modules/.bin/staticrypt"
    if not cli.is_file():
        raise SystemExit("Install StatiCrypt using the command in README.md.")
    node = shutil.which("node") or "/Applications/ChatGPT.app/Contents/Resources/node"
    if not os.access(node, os.X_OK):
        raise SystemExit("Install Node.js to run StatiCrypt.")

    # Round-trip the page in a private directory before replacing the published input.
    with tempfile.TemporaryDirectory(prefix="alhic2501-", dir="/tmp") as temp:
        work = Path(temp)
        # The CLI uses this directory's fresh salt for both encryption and verification.
        command = [node, str(cli)]
        env = dict(os.environ, STATICRYPT_PASSWORD=password)
        subprocess.run([*command, str(source), "--remember", "false", "-d", "encrypted"],
                       cwd=work, env=env, check=True)
        encrypted = work / "encrypted" / source.name
        subprocess.run([*command, str(encrypted), "--decrypt", "-d", "verified"],
                       cwd=work, env=env, check=True)
        verified = work / "verified" / source.name
        if not verified.is_file() or not filecmp.cmp(source, verified, shallow=False):
            raise SystemExit("The decrypted file differs from the source viewer.")

        destination = SITE / page
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as staged:
            try:
                with encrypted.open("rb") as stream:
                    shutil.copyfileobj(stream, staged)
                staged.close()
                os.chmod(staged.name, 0o644)
                os.replace(staged.name, destination)
            finally:
                Path(staged.name).unlink(missing_ok=True)
    print(f"Encrypted and verified {page}")


if __name__ == "__main__":
    if len(sys.argv) > 2 or not sys.stdin.isatty():
        raise SystemExit("Run interactively: python3 _scripts/refresh_alhic2501.py [external-viewer.html]")
    source = Path(sys.argv[1]).expanduser() if len(sys.argv) == 2 else VIEWER
    password = getpass.getpass("Viewer password: ")
    if not password or password != getpass.getpass("Confirm password: "):
        raise SystemExit("Enter matching, nonempty passwords.")
    refresh(source, password)
