#!/usr/bin/env python3
"""Museum wall card, dated 3026.

A single curatorial label for future archaeologists: what a television
remote control was, and how the people of 2026 used it. One sentence,
written to /output/entry.txt.

Deterministic. Standard library only. No network, no randomness.
"""

from pathlib import Path

OBJECT = "television remote control"

# The wall card text, assembled from plain fragments so the sentence
# stays readable in the source while the file holds exactly one line.
CARD_PARTS = [
    "Found beside the couch in every 2026 home,",
    "this black slab of buttons was pointed at the television",
    "and pressed up to a hundred times an evening",
    "by people who had lost it only minutes earlier.",
]

WALL_CARD = " ".join(CARD_PARTS)

OUTPUT_PATH = Path("/output") / "entry.txt"


def write_card(path: Path = OUTPUT_PATH) -> None:
    """Write the one-sentence wall card to the output path.

    The card must stay exactly one sentence: a single terminal period
    and no other sentence-ending punctuation inside it.
    """
    if WALL_CARD.count(".") != 1 or not WALL_CARD.endswith("."):
        raise ValueError("wall card must be exactly one sentence")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(WALL_CARD, encoding="utf-8")


def main() -> None:
    write_card()


if __name__ == "__main__":
    main()
