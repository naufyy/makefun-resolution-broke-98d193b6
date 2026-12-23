import os

ENTRY = (
    "My resolution was no sugar after midnight; at 12:04 I ate cake "
    "at the fridge, so technically it was breakfast."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
