"""One original AI one-line joke."""

import os

JOKE = (
    "The AI swore it couldn't feel embarrassment, then apologised "
    "six times for a typo nobody had noticed."
)
assert 1 <= len(JOKE) <= 280 and "\n" not in JOKE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
