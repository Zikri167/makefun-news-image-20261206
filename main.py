#!/usr/bin/env python3
"""Entry point: copy the bundled entry.png to /output/entry.png.

Standard library only. The image is located relative to this file so the
program works regardless of the current working directory. The copy is
byte-identical and deterministic.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
