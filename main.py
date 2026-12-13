"""Write a one-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry, I helped an old lady cross the street while she fled the "
    "police with a bank bag, so I'm her getaway driver now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
