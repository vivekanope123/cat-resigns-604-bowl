"""A house cat resigns in exactly 25 words.

Formal memo language collides with feline grievances: unpaid dawn
yowling, the unpromoted red dot, and a bowl empty for four minutes.
That last timestamp is the whole cat.
"""

import os

GRIEVANCES = [
    ("6 a.m. yowling", "unpaid overtime"),
    ("the red dot", "never promoted"),
    ("my bowl", "empty since 6:04"),
]

LETTER = (
    "Effective immediately, I resign: the 6 a.m. yowling was unpaid "
    "overtime, the red dot was never promoted, and my bowl's been "
    "empty since 6:04."
)


def check(letter):
    words = letter.replace(":", " ").split()
    assert len(words) == 25, len(words)
    assert len(letter) <= 200
    for subject, complaint in GRIEVANCES:
        assert subject in letter and complaint in letter
    return len(words)


def main():
    count = check(LETTER)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LETTER + "\n")
    print(count, "words;", len(LETTER), "characters")
    print(LETTER)


if __name__ == "__main__":
    main()
