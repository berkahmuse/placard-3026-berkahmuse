#!/usr/bin/env python3
"""Placard from 3026 — entry for make.fun bounty
u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.

Writes one single-sentence museum wall card (year 3026) explaining an
ordinary 2026 household object — an electric kettle — to /output/entry.txt.
Deterministic: no input, no randomness, same bytes on every run.
"""

from pathlib import Path

ENTRY = (
    "Electric kettle, steel, c. 2026: a vessel that boiled tap water "
    "through a concealed heating element, clicked itself off when the "
    "water was ready, and stood idle until needed again, its interior "
    "slowly furred with limescale its owners removed with vinegar and "
    "called maintenance."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate from the bounty rules: entry must be 1-280 characters of UTF-8.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
