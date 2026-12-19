#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

Writes the baked entry image (1024x1024 PNG, <= 1 MiB) to /output/entry.png.
Falls back to ./output/entry.png when /output is not writable (local runs).
No dependencies beyond the Python standard library.

Semi-realistic revision: a real orange cat, belly-up in earmuffs and a
sleep mask, sleeping through a trumpet-blasting alarm clock at dawn.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing baked image: {SOURCE}", file=sys.stderr)
        return 1

    candidates = ["/output/entry.png", os.path.join(HERE, "output", "entry.png")]
    last_error = None
    for dest in candidates:
        try:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            if os.path.abspath(dest) != os.path.abspath(SOURCE):
                shutil.copyfile(SOURCE, dest)
            size = os.path.getsize(dest)
            print(f"wrote {dest} ({size} bytes)")
            return 0
        except OSError as exc:  # /output not writable locally -> try fallback
            last_error = exc
            continue

    print(f"could not write entry image: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
