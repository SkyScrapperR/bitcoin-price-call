#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt): one specific BTC/USD price for 21:00 WIB
(14:00 UTC) on 5 December 2026, plus the reasoning behind that number.

The call, written 4 Dec 2026 ~13:15 WITA against live data:
- BTC/USD $51,489 on CoinGecko, -12.2% in 24h, after a 14% flush to an
  intraday low of $50,819 on 3 Dec (quantum-fear sell-off: NSA / US tech
  post-quantum warnings of 2 Dec, $2B+ of leveraged longs liquidated,
  10 straight sessions of spot-ETF outflows totalling $4.18B, Fear &
  Greed 13, and all 93 Reuters-polled economists expecting a 25bp Fed
  hike on 9 Dec).
- The number: 23.6% retracement of the $59.5k -> $50.8k drop is $52,868
  (50,819 + 0.236 * (59,500 - 50,819) = 52,868), rounded to one definite
  call of $53,000; upside capped below the $55,100 level by ETF
  outflows and the expected Dec 9 Fed hike.
- Risk handled in the text itself: a break of $50,800 voids the call.
"""

import os

ENTRY = (
    "BTC/USD $53,000 at 21:00 WIB, 5 Dec 2026. "
    "The 14% quantum flush to $50,819 flushed $2B+ of longs, "
    "so forced selling is done; "
    "23.6% retracement of the $59.5k-$50.8k drop is $52,868. "
    "Capped below $55,100 by ETF outflows and the expected Dec 9 Fed hike. "
    "Break of $50,800 voids it."
)

MAX_LEN = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_LEN, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
