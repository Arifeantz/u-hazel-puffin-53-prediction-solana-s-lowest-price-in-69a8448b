#!/usr/bin/env python3
"""Solana 24h low prediction for make.fun.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

Grounding (checked at build time, 2026-12-09 ~08:00 WIB, CoinGecko):
SOL was trading at $59.88, up 1.49% over the previous 24 hours. The call
below is a fresh read off that level: the bounce runs out of steam below
the $60 round number, profit-taking kicks in, and sellers push through
the $58 floor to a $57.60 low.
"""

import os
import re
import sys

# The call: one exact number, one catalyst, one brief reason.
PREDICTED_LOW_USD = 57.60
REASON = "sellers break the 58 floor as the +1.5% bounce fades into profit-taking"

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    return f"${PREDICTED_LOW_USD:.2f} \u2014 {REASON}"


def validate(line: str) -> None:
    if not (1 <= len(line) <= 180):
        raise ValueError(f"entry must be 1-180 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    prices = re.findall(r"\$\d+(?:\.\d+)?", line)
    if len(prices) != 1:
        raise ValueError(f"entry must name exactly one price, found {prices}")
    for hedge in ("maybe", "could", "might", "range", "between", "or lower"):
        if hedge in line.lower():
            raise ValueError(f"entry must not hedge: found {hedge!r}")


def main() -> int:
    line = build_line()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
