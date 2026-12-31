"""Shop window poster story, make.fun entry."""

import os

STORY = """THE WHOLE POSTER

In the shop window, between a kettle that had boiled ten thousand mornings and a scarf nobody bought in summer, there was a poster with no picture at all.

It only said: "Everything here was once needed by someone."

People stopped for that. Not to buy, not even to browse - to remember. A man saw the kettle and called his mother. A girl saw the scarf and forgave winter. The shopkeeper never sold the poster. It was the only thing in the window that was not for sale, and somehow it sold everything else."""


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STORY)


if __name__ == "__main__":
    write_entry()
    print(STORY)
