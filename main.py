#!/usr/bin/env python3
"""news-image-20261126: reproduce the bundled front-page image.

The front page (entry.jpg) is generated once and shipped in this repo.
This program only copies it byte-for-byte to /output/entry.jpg, so every
run writes identical output with no network access.
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.jpg")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("missing bundled image: " + SOURCE, file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    source_hash = sha256_of(SOURCE)
    dest_hash = sha256_of(DEST)
    if source_hash != dest_hash:
        print("copy mismatch: " + SOURCE + " != " + DEST, file=sys.stderr)
        return 1
    print("wrote " + DEST + " (" + str(os.path.getsize(DEST))
          + " bytes, sha256 " + dest_hash + ")")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
