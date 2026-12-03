#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one line (under 160 characters) to /output/entry.txt:
the funniest excuse for turning up late to work.

Only the Python standard library is used. The output directory is
/output by default, or $MAKEFUN_OUTPUT_DIR when set (handy for a
local run: MAKEFUN_OUTPUT_DIR=out python3 main.py).
"""

import os

LINE = (
    "Sorry I'm late \u2014 my smart fridge updated overnight and locked "
    "the kitchen until I accepted its new terms and conditions."
)


def main() -> None:
    # The gate only accepts 1-159 non-blank characters: refuse to write
    # anything else rather than submitting an invalid entry.
    if not 1 <= len(LINE) <= 159 or not LINE.strip():
        raise SystemExit("entry line must be 1-159 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
