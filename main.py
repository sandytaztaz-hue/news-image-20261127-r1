#!/usr/bin/env python3
"""Sum 27 Round 1 entry point (stdlib only).

Copies the pre-rendered entry.png into /output/entry.png.
No third-party imports: the make.fun sandbox installs nothing.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied", src, "->", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    sys.exit(main())
