#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun entry.

Writes one funny single-line sport the Olympics turned down to
/output/entry.txt (falling back to ./output/entry.txt when /output
is not writable, e.g. during local testing).
"""

import os

ENTRY = (
    "Synchronised Sighing: two athletes sigh in perfect unison while "
    "judges deduct points for any sigh that sounds even slightly hopeful."
)


def main() -> None:
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
