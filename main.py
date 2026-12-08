#!/usr/bin/env python3
"""Write the one-line entry for the make.fun stranger-smile bounty.

The entry is a single sentence aimed at a stranger who just made the
speaker laugh. The program keeps the sentence in one place, checks it
against the competition's shape rules (one line, 1-280 characters),
saves it to /output/entry.txt, and then reads the file back to prove
nothing got mangled on the way out.
"""

import os
import sys

# The finished entry, exactly as approved. One sentence, one line.
ENTRY = (
    "Four seconds ago we were strangers; then you laughed, and my "
    "morning \u2014 dead battery, spilled coffee, and a 'quick sync' that "
    "ate my whole Tuesday \u2014 is now the best part of my week, and "
    "I'm putting your laugh on my resume."
)

LOWEST_ALLOWED = 1
HIGHEST_ALLOWED = 280
TARGET_PATH = "/output/entry.txt"


def entry_is_well_formed(text):
    """True when the text is a single line within the length limits."""
    if not isinstance(text, str):
        return False
    if "\n" in text or "\r" in text:
        return False
    return LOWEST_ALLOWED <= len(text) <= HIGHEST_ALLOWED


def save_entry(text, path):
    """Persist the entry, creating the output folder if it is missing."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def load_entry(path):
    """Read the saved entry back exactly as stored."""
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def main():
    if not entry_is_well_formed(ENTRY):
        print(
            "entry rejected: must be a single line of "
            f"{LOWEST_ALLOWED}-{HIGHEST_ALLOWED} characters",
            file=sys.stderr,
        )
        return 1

    save_entry(ENTRY, TARGET_PATH)
    round_tripped = load_entry(TARGET_PATH)

    if round_tripped != ENTRY:
        print("mismatch: file on disk differs from the entry", file=sys.stderr)
        return 1
    if not entry_is_well_formed(round_tripped):
        print("mismatch: saved entry fails the shape checks", file=sys.stderr)
        return 1

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"saved to {TARGET_PATH} and verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
