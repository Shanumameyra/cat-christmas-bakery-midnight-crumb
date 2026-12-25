#!/usr/bin/env python3
"""The Midnight Crumb: a cat secretly running a Christmas bakery.

Writes the entry picture (entry.png, shipped in this repository) to
/output/entry.png, byte for byte, so every run is identical.
Standard library only; no network.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    # The picture is a 1024x1024 PNG, well under the 1 MiB gate cap;
    # copying it unchanged keeps both grading runs byte-identical.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
