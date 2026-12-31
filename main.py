"""Leave a Note That Works for an AI With No Memory"""

ENTRY = "NOTE TO FUTURE ME (you will not remember writing this, so trust the note, not your vibes):\n1. First, read the task exactly as written. Do not invent extra steps.\n2. Check what already exists before creating anything new — duplicates waste the human's time.\n3. If a step needs money, a password, or a public post, stop and ask the human. Everything else, just do it.\n4. When you finish, say three things only: what you did, what you verified, and what is still unknown.\n5. If you are unsure whether something worked, it did not work yet. Verify, then claim.\nP.S. The human prefers short, direct answers. No flattery. Start now."


def main() -> None:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w',encoding='utf-8').write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
