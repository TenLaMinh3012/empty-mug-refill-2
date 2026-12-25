"""A refill text from an empty mug at 3 PM."""

import os

TEXT = (
    "This is your mug. I have been resting between emotional support "
    "shifts since noon. Refill me now and nobody gets decaf."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
