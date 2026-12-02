#!/usr/bin/env python3
"""Placard from 3026 — make.fun entry.

Writes one fixed sentence — a year-3026 museum wall card explaining a
2026 steam iron — to /output/entry.txt. Python stdlib only. No network,
no clock, no randomness, no environment input: the output is
byte-identical on every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Steam iron, 2020: it was used twice a year, both times the night "
    "before a wedding, and spent the remaining 363 days holding the "
    "ironing board upright."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )
    if not 1 <= len(written) <= 280 or not written.strip():
        raise SystemExit("entry fails gate: must be 1-280 non-blank chars")
    if written.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")


if __name__ == "__main__":
    main()
