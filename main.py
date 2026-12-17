"""Write grandma's funniest one-line text.

The mechanism is guilt-trip engineering: the sweater's third arm
is not a knitting mistake, it is deliberate infrastructure so the
grandchild always has a free hand to call his grandmother.
108 characters, 19 words: inside the 120-character gate.
"""

import os

LINE = (
    "Sweetie, I knitted your sweater with three arms, "
    "so you'll always have a free hand "
    "to call your grandmother."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 120 characters, not only
    # white space; micro band keeps the line at 90-120 bytes.
    assert 90 <= len(LINE.encode("utf-8")) <= 120
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
