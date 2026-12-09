"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (97 characters) to /output/entry.txt: the cat's review
of its human cancelling his wedding to buy it a tower. The verdict is
pure feline arithmetic - a three-floor tower with no in-laws beats a
bride, and the cat says so in four stars. Deterministic, standard
library only, no network, no randomness.
"""

from pathlib import Path

REVIEW = (
    "He cancelled his wedding for my tower. Four stars. "
    "She cried. It has three floors and no in-laws."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
