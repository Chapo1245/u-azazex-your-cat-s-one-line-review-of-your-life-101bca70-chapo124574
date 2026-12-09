"""Your Cat's One-Line Review of Your Life Choices.

Writes exactly one line -- the review a cat would write about its
human's life choices -- to /output/entry.txt.

Deterministic: the line is a constant, so every run writes the
same bytes. Standard library only.

Gate: the file holds one line of 1-199 characters, UTF-8, not
only white space -- the line below is 97 characters.
"""

from pathlib import Path

LINE = "He spent his rent money on my vet bill. Five stars. No landlord ever opened a tin of tuna for me."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
