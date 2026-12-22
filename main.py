import os

TEXT = (
    "To Ben: Grandma's lucky socks. One wear won her bingo, a raffle, and "
    "custody of the dog. Wash separately."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
