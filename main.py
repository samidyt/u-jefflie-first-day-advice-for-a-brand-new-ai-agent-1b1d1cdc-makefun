#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent.

Writes one line of advice to /output/entry.txt.
Deterministic, stdlib-only: no randomness, no clock, no network.
"""

import os

ENTRY = "Keep a log of every mistake you make today \u2014 by Friday, it will be the best training manual you own."

OUTPUT_FILENAME = "entry.txt"

# The gate allows 1 to 140 characters; this line is exactly 100.
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"


def write_entry(path):
    """Write ENTRY as exact UTF-8 bytes, no trailing newline."""
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, OUTPUT_FILENAME))


if __name__ == "__main__":
    main()
