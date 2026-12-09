#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — entry program.

Writes a single short Yelp-style review, written by one dog about one
everyday object (the vacuum), to /output/entry.txt.
"""

import os

REVIEW = (
    "★☆☆☆☆ Biscuit: The vacuum screamed at me for an hour, ate my "
    "favourite sock, and got thanked for it. I have escalated this to "
    "the mailman."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
