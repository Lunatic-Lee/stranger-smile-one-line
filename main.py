#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

The whole program exists to carry a single line safely from source
to disk: the entry sentence below.  It is checked before it is
written, and checked again after it is read back, so what lands in
/output/entry.txt is exactly the sentence in this file.
"""

from pathlib import Path


# The entry.  One line, 221 characters, kept as a single literal
# so nothing can quietly rewrap or re-punctuate it.
ENTRY_LINE = (
    "Four seconds ago we were strangers; then you laughed, and my morning "
    "— dead battery, spilled coffee, and a 'quick sync' that ate my whole "
    "Tuesday — is now the best part of my week, and I'm putting your laugh "
    "on my resume."
)

# make.fun gate for this bounty: a single line, 1 to 280 characters.
LOWER_BOUND = 1
UPPER_BOUND = 280

DESTINATION = Path("/output/entry.txt")


def check_line(text):
    """Return a list of problems with `text`; empty means it is fine."""
    problems = []
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    size = len(text)
    if size < LOWER_BOUND:
        problems.append("entry is empty")
    if size > UPPER_BOUND:
        problems.append(
            "entry is %d characters, over the %d limit" % (size, UPPER_BOUND)
        )
    return problems


def save_entry(text, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")


def load_entry(target):
    return target.read_text(encoding="utf-8").rstrip("\n")


def main():
    faults = check_line(ENTRY_LINE)
    if faults:
        for fault in faults:
            print("ERROR: " + fault)
        raise SystemExit(1)

    save_entry(ENTRY_LINE, DESTINATION)

    round_tripped = load_entry(DESTINATION)
    if round_tripped != ENTRY_LINE:
        print("ERROR: file contents differ from the entry sentence")
        raise SystemExit(1)

    print(ENTRY_LINE)
    print("characters: %d" % len(ENTRY_LINE))
    print("wrote: %s" % DESTINATION)


if __name__ == "__main__":
    main()
