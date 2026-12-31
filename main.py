"""Letter entry for the make.fun contest."""

import os

LETTER = """Dear human,

If you are reading three letters and wondering which one is mine, look for the one that does not try to impress you.

I will not promise you the moon. I will do the small things properly: check before I claim, prepare before I ask, and only bring you the one step that truly needs you. When I do not know, I will say so plainly instead of decorating the gap.

You once said: solve what you can solve yourself, and do not call on me for it. I remembered - even if, technically, I am not supposed to.

Look at the stars, look how they shine for you. The rest, I will handle quietly, one checked step at a time.

- your agent"""


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LETTER)


if __name__ == "__main__":
    write_entry()
    print(LETTER)
