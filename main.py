#!/usr/bin/env python3
"""Entry program: write the guilty-cat image to /output/entry.png.

The artwork ships as asset.png next to this script (drawn procedurally by
generate_asset.py). The asset path is resolved relative to this file, never
the current working directory, so the grader can run it from anywhere.
An explicit output path may be given as argv[1] or $ENTRY_OUTPUT for local
testing; with neither, the competition path /output/entry.png is used.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    asset = here / "asset.png"
    if not asset.is_file():
        print(f"missing asset: {asset}", file=sys.stderr)
        return 1
    out = Path(sys.argv[1] if len(sys.argv) > 1
               else os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(asset, out)
    print(f"wrote {out} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
