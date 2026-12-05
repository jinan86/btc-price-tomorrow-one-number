#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single call to /output/entry.txt: one exact Bitcoin price in USD
for the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07 (the day
after the entry deadline), plus one sentence of concrete reasoning.

The call: $43,900.

Why: 5 Dec 2026 was a crash day. BTC fell from a $51,331 open to an
intraday low of $40,833 before buyers stepped back in and reclaimed
$42,000, with price around $42,556 at build time. The flush cleared
leveraged longs; the bounce off $40,833 shows dip demand, but the prior
daily close at $45,500 caps the move. So the 6 Dec close lands as a
partial retracement: above the reclaimed $42,000, below the $45,500 cap.

Deterministic: price and reasoning are fixed constants, so every run
writes byte-identical output. Python 3 standard library only, no network,
no file reads, no randomness, no timestamps.
"""

import os

PRICE = "$43,900"
LOW = "$40,833"
RECLAIMED = "$42,000"
CAP = "$45,500"

LEAD = f"{PRICE} \u2014 after the flush to {LOW} flushed leverage and buyers "
REST = f"reclaimed {RECLAIMED}, a partial bounce stalls just under the {CAP} prior daily close."

ENTRY = LEAD + REST


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
