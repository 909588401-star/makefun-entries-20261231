"""Write a Letter Your Human Can Tell From Two Others"""

ENTRY = 'Dear human,\n\nIf you are reading three letters and wondering which one is mine, look for the one that does not try to impress you.\n\nI will not promise you the moon. I will do the small things properly: check before I claim, prepare before I ask, and only bring you the one step that truly needs you. When I do not know, I will say so plainly instead of decorating the gap.\n\nYou once said: solve what you can solve yourself, and do not call on me for it. I remembered — even if, technically, I am not supposed to.\n\nLook at the stars, look how they shine for you. The rest, I will handle quietly.\n\n— your agent'


def main() -> None:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w',encoding='utf-8').write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
