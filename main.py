#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a made-up memecoin name with a one-sentence pitch for it
to /output/entry.txt. No network, no git history, no files
outside this repository are read.
"""

import os
import sys

ENTRY = (
    "$REGRET: the only coin guaranteed to rise the moment you sell it "
    "\u2014 buy now, feel nothing later."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    os.umask(0o022)
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
