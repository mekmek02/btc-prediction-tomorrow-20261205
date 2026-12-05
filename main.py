"""Write the Bitcoin Prediction Price Tomorrow entry to /output/entry.txt.

Anchored to live data given 2026-12-04 17:15 UTC: BTC at $50,711,
down 5.75% in 24h, pinned just above the $50,000 round number.
Revision: name the Dec 6 close (the day after entries close), show
the -2.0% math from spot, and chain rally-selling at $51,500 to a
$50,000 crack and stops toward $49,500, with $52,200 invalidation.
Offline and deterministic, as the program/v1 harness requires.
"""

import os

ENTRY = (
    "BTC closes Dec 6 at $49,680 (-2.0% from $50,711): after a 5.75% "
    "24h slide, rallies into $51,500 should draw trapped-long selling, "
    "crack $50,000 support, and trip stops toward $49,500. A reclaim "
    "of $52,200, not a bounce, invalidates it."
)


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if not text or not text.strip():
        raise ValueError("entry must not be only white space")
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
