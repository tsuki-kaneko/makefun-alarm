"""Entry for make.fun: One Line You Say to Your Alarm Clock."""

import os

SENTENCE = (
    "Okay alarm, you win round one, but my blanket has filed an appeal "
    "and the snooze button is my lawyer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
