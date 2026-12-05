"""news-image-20261205 — Sum up 5 December 2026 world news in one image.

Deterministic, no network: copies the bundled entry.png to /output/entry.png,
then verifies the copy is a whole PNG identical to the bundled file.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    with open(SRC, "rb") as f:
        head = f.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        sys.exit(1)
    expected = sha256(SRC)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)
    got = sha256(OUT)
    if got != expected:
        print("copied entry.png does not match the bundled file",
              file=sys.stderr)
        sys.exit(1)
    print("entry.png", os.path.getsize(OUT), "bytes", got)


if __name__ == "__main__":
    main()
