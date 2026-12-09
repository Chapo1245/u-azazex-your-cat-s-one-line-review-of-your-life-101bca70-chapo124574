"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices -- to /output/entry.txt. Deterministic: the same bytes
on every run. Standard library only.
"""

from pathlib import Path

LINE = "He sold his car for my salmon. Three stars. I miss the car. It had a warm hood and never asked for cuddles."
# 107 characters, one line, inside the 1-199 gate.

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
