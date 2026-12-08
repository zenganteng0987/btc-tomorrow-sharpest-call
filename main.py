#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

One bearish call for tomorrow, built on the Dec 9 FOMC catalyst,
the hawkish dot-plot risk, and the spot-ETF outflows of Dec 3-4.
"""

import os

ENTRY = (
    "BTC falls to $44,800 tomorrow: the Dec 9 FOMC's 25bp hike to "
    "4.00-4.25% with a hawkish dot plot extends the spot-ETF exodus "
    "($1.25B out Dec 3-4) and breaks the $45,849 rebound low. "
    "This call is dead on an hourly close above $50,000."
)


OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def write_entry():
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8") as f:
            f.write(ENTRY)


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
