"""Emit the wallet's review of its owner."""

import os
from pathlib import Path

# The contest gate allows at most 199 characters, stars included.
CEILING = 199

REVIEW = (
    "★★☆☆☆ He pays $9.99 a month for PictureThis to identify his one "
    "plastic fern, then opens me at the garden center anyway. I'm tired, "
    "not leaving—he tips every busker."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= CEILING:
        raise ValueError(f"review length {len(REVIEW)} outside 1..{CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
