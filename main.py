"""Entry for "One-Line Memecoin Pitch" (make.fun bounty
u-ninetynine99-n-one-line-memecoin-pitch-49a12b45).

Writes one line to /output/entry.txt.
"""

import os

LINE = "RENTDUE ($RENT) \u2014 the memecoin that pays your landlord in exposure, because your portfolio already lives rent-free in his head."

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
