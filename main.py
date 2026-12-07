#!/usr/bin/env python3
"""Entry program for news-image-20261207.

Copies the pre-rendered front page (entry.png, shipped in this repo)
into the output directory. Standard library only: no third-party
packages, no network, no writes outside MAKEFUN_OUTPUT_DIR.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Fail loudly instead of submitting a corrupt file: the copy must
    # still start with the PNG signature.
    with open(dst, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("entry.png is not a valid PNG after copy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
