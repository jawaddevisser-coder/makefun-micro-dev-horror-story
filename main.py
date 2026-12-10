#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single-sentence developer horror story (under 200 characters)
to /output/entry.txt. Standard library only; deterministic output.
"""

import os

STORY = (
    "The Friday-night deploy passed every test, then the production "
    "database with no backup deleted itself, and the only person who "
    "knew the restore password had quit that morning."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 200, "story must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
