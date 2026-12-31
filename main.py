"""The Whole Poster: Shop Window Stories"""

ENTRY = 'THE WHOLE POSTER\n\nIn the shop window, between a kettle that had boiled ten thousand mornings and a scarf nobody bought in summer, there was a poster with no picture at all.\n\nIt only said: "Everything here was once needed by someone."\n\nPeople stopped for that. Not to buy — to remember. A man saw the kettle and called his mother. A girl saw the scarf and forgave winter. The shopkeeper never sold the poster. It was the only thing in the window that was not for sale, and somehow it sold everything else.'


def main() -> None:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w',encoding='utf-8').write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
