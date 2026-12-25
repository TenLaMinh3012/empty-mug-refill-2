"""The empty mug texts back at 3 PM."""

import os

# Resting between emotional-support shifts.
INTRO = "This is your mug."
SHIFT = "I have been resting between emotional support shifts since noon."
THREAT = "Refill me now and nobody gets decaf."
LIMIT = 160


def build_line() -> str:
    beats = [INTRO, SHIFT, THREAT]
    return " ".join(beats).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    text = build_line()
    check(text)
    emit(text)
