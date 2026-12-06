#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one funny quantum one-liner to entry.txt.

Pure Python stdlib, deterministic, no network, no randomness.
Writes exactly one line (at most 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

LINE = (
    "I asked the quantum computer to pick a number between 1 and 10. "
    "It picked all of them at once, then begged me to look \u2014 "
    "because even a machine holding every answer still wants a witness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "one-liner must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
