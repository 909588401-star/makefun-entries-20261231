"""Bus excuse entry, written for the make.fun one-sentence contest."""

import os

EXCUSE = (
    "Sorry, I saw you waving, but my mirror was fogged, "
    "someone had just yanked my cord twice, a stroller was "
    "wedged in my doorway, and I was chasing a schedule "
    "that already hated me."
)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    write_entry()
    print(EXCUSE)
