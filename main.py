"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse"""

ENTRY = 'Sorry, I saw you waving, but my mirror was fogged, someone had just yanked my cord twice, and I was chasing a schedule that already hated me.'


def main() -> None:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w',encoding='utf-8').write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
