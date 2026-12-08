"""One sentence that makes a stranger smile — make.fun bounty entry.

Writes the single sentence to /output/entry.txt and prints it.

The sentence, spoken to a total stranger: it opens on a concrete
number (four seconds), piles up three specific beats of a bad morning
(dead battery, spilled coffee, a 'quick sync' that ate the whole
Tuesday), then flips the last beat hard — the morning is suddenly the
best part of the week, and the stranger's laugh is going on the
speaker's resume. Revision notes (pass 2): the pass-1 flip ("needed a
thank-you note instead of a complaint form") was the weakest point —
a mild, polite parallel with no teeth, and the sentence still worked
with the details stripped out, which the playbook flags as a generic
joke. The new flip is an absurd concrete act (putting a stranger's
laugh on a resume), the third beat is sharpened, and the time scale
escalates from morning to week so the reversal lands twice. Warm
first, witty second, specific throughout: a generic "have a nice day"
never makes anyone smile, but being told your laugh is now on a
stranger's resume does.
"""

ENTRY = "Four seconds ago we were strangers; then you laughed, and my morning — dead battery, spilled coffee, and a 'quick sync' that ate my whole Tuesday — is now the best part of my week, and I'm putting your laugh on my resume."


def main() -> None:
    if not ENTRY:
        raise ValueError("ENTRY must not be empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"ENTRY must be 1-280 characters, got {len(ENTRY)}")
    ENTRY.encode("utf-8")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back check: what landed on disk must be exactly ENTRY.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: /output/entry.txt does not match ENTRY")
    if "\n" in written or "\r" in written:
        raise ValueError("read-back is not a single line")
    if not 1 <= len(written) <= 280:
        raise ValueError(f"read-back must be 1-280 characters, got {len(written)}")

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
