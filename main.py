"""One-star review of Earth, filed by a returning alien tourist."""

import os

REVIEW = (
    "I left a message in stone here 2,000 years ago; "
    "now they charge admission to read it. "
    "One star; my own handwriting has a gift shop."
)

assert 1 <= len(REVIEW) <= 250


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
