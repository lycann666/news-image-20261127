#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261127.

Copies the pre-drawn entry image (entry.png, shipped beside this file)
to the output directory as entry.png. Standard library only, no network,
no randomness, no clock: two runs write byte-identical files.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
