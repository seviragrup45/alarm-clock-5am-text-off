"""Print a one-sentence 5am alarm-clock text and save it when possible."""

import os

ENTRY = "It's 5am and I've been screaming for ten minutes, so either you get up or I start reading your search history out loud."

assert len(ENTRY) <= 140
assert ENTRY.endswith(".")


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
