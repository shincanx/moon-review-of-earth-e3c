"""The Moon's review of Earth, in one line.

Four billion years of tidal labor, repaid with applause only during
the brief moments the Moon steps in front of the sun.
"""

import os

LINE = (
    "Four billion years pulling your oceans twice a day, and you still "
    "only applaud when I briefly block the sun."
)


def main():
    # The brief caps the line at 140 characters; fail loudly if a future
    # edit ever pushes the review past what the judge will read.
    assert len(LINE) <= 140, f"line is {len(LINE)} characters, over the cap"
    assert "\n" not in LINE, "the review must stay a single line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
