"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short, funny Yelp review, in a dog's voice, to /output/entry.txt.
The review must stay one line of 1-200 UTF-8 characters.
"""

import os

REVIEW = (
    "★★★★★ The garden gnome next door: three years I barked at him and "
    "he never flinched, never blinked, never once shared a treat. "
    "Finally, a man I can respect. Would guard against him again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
