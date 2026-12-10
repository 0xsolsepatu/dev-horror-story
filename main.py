#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one horror story for developers, a single sentence of 200
characters or fewer, to /output/entry.txt.

The story stacks three real developer nightmares into one breath:
a Friday deploy, a decade of orders gone in seconds, and a backup
that turns out to be empty. The scare lands in the final clause —
the safety net was never there.

Deterministic by design: the entry is a fixed string, so every run
writes byte-identical output.
"""

import os

ENTRY = (
    "The Friday deploy completed in nine seconds: "
    "ten years of orders gone, and the backup empty."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
