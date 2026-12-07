"""Entry for "One-Line Memecoin Pitch" (make.fun bounty
u-ninetynine99-n-one-line-memecoin-pitch-49a12b45).

Writes one line to /output/entry.txt: an invented memecoin name plus a
single straight-faced sentence pitching it. The gate accepts 1 to 160
characters of UTF-8 text, so the line is built from named parts and
length-checked before it is written.
"""

import os

# The coin: a memecoin that does not exist, named after the bill every
# renter dreads, with a ticker that reads like a demand.
COIN = "RENTDUE ($RENT)"
# The pitch: it pays the landlord the one currency crypto natives
# actually have in abundance.
PITCH = "the memecoin that pays your landlord in exposure"
# The kicker: the joke lands because the portfolio is already squatting.
KICKER = "because your portfolio already lives rent-free in his head"

LINE = f"{COIN} \u2014 {PITCH}, {KICKER}."

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
