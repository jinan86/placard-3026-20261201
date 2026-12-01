#!/usr/bin/env python3
"""Placard from 3026 — one museum wall card, one sentence.

Writes a single deadpan sentence to /output/entry.txt: a year-3026
curatorial label explaining an ordinary 2026 household object
(the television remote control) to future archaeologists.

Standard library only. No network, no randomness, deterministic.
"""

import os

ENTRY = (
    "Found beside the couch in every 2026 home, this black slab of buttons "
    "was pointed at the television and pressed up to a hundred times an "
    "evening by people who had lost it only minutes earlier."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
