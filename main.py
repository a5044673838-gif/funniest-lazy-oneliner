#!/usr/bin/env python3
"""Funniest Lazy One-Liner: a single joke line about being lazy.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only.
"""

import os
import sys

ENTRY = "I set my alarm for 5 a.m. so I can lie awake resenting the idiot who set it \u2014 me."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range 1..200"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    assert ENTRY.strip(), "entry must not be only whitespace"

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    print(f"Wrote {len(ENTRY)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
