#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes - make.fun entry.

Writes one single-line changelog patch note for Planet Earth v2.0 to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when the variable
is unset). Standard library only, no network, no input files.
"""

import os

ENTRY = (
    "v2.0.1: Fixed rain starting the moment you leave home without an "
    "umbrella. Reverted: the fix now schedules it for every outdoor wedding."
)


def main():
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit("entry must be 1-180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
