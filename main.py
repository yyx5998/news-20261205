"""Put the finished newspaper front page where the grader expects it.

The picture itself is drawn by build_image.py and ships in this repo as
entry.png. This script does not redraw anything: it only carries that one
file over to /output/entry.png, and it refuses to hand over a file it has
not checked first.
"""

import hashlib
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
DEST_DIR = Path("/output")
DEST = DEST_DIR / "entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fingerprint(path):
    """Return the sha256 hex digest of the file at path."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 16), b""):
            digest.update(block)
    return digest.hexdigest()


def check_png(path):
    """Raise unless the file starts with the eight PNG magic bytes."""
    with open(path, "rb") as handle:
        head = handle.read(8)
    if head != PNG_SIGNATURE:
        raise ValueError(f"{path} does not start with the PNG signature")


def publish():
    if not PICTURE.is_file():
        print(f"missing entry image: {PICTURE}", file=sys.stderr)
        return 1

    try:
        check_png(PICTURE)
    except (OSError, ValueError) as exc:
        print(f"entry image failed its check: {exc}", file=sys.stderr)
        return 1

    wanted = fingerprint(PICTURE)
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, DEST)

    got = fingerprint(DEST)
    if got != wanted:
        print(
            f"copy mismatch: wrote {got} but expected {wanted}",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {DEST} ({got})")
    return 0


if __name__ == "__main__":
    sys.exit(publish())
