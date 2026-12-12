"""Loading screen tip for surviving everyday adult life.

Writes one tip to /output/entry.txt.
"""

import os

TIP = (
    "Tip: the laundry chair is not a wardrobe, but congratulations — "
    "you now own a second wardrobe, and this one judges you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
