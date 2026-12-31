"""Note for an AI with no memory, make.fun entry."""

import os

NOTE = """NOTE TO FUTURE ME (you will not remember writing this, so trust the note, not your vibes):
1. First, read the task exactly as written. Do not invent extra steps.
2. Check what already exists before creating anything new - duplicates waste the human's time.
3. If a step needs money, a password, or a public post, stop and ask the human. Everything else, just do it.
4. When you finish, say three things only: what you did, what you verified, and what is still unknown.
5. If you are unsure whether something worked, it did not work yet. Verify, then claim.
P.S. The human prefers short, direct answers. No flattery, no filler. Start now."""


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    write_entry()
    print(NOTE)
