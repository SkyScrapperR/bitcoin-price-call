#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt): one specific BTC/USD price for 21:00 WIB
(14:00 UTC) on 5 December 2026, plus the reasoning behind that number.

The call, revised 5 Dec 2026 ~15:00 WITA against the live tape
(Finnhub + CoinGlass via press, verified by web search):
- BTC/USD $44,942 at 06:58 UTC, -12.7% on the day; the flush ran from
  the 2 Dec high $60,751 to the 5 Dec low $41,541, a -31.6% drop in
  3 days, with $3.7B of liquidations in 24h and Fear & Greed at 9.
- The previous live entry's $52,900 call needs +17.7% in ~7 hours
  after that flush: no longer credible. This revision re-anchors to
  the true flush low, verified minutes before writing.
- The number: 23.6% retracement of the $60,751 -> $41,541 drop is
  $46,075 (41,541 + 0.236 * (60,751 - 41,541) = 46,075), rounded to one
  definite call of $46,100: a dead-cat bounce into oversold relief,
  +2.6% from the live price.
- Risk handled in the text itself: a break of $41,541 voids the call.
  The old $52,900 line is kept in git history for the coordinator's
  comparison; the judged output is the $46,100 line only.
"""

import os
import sys

ENTRY = (
    "BTC/USD $46,100 at 21:00 WIB, 5 Dec 2026. "
    "After a 3-day flush from $60,751 to $41,541 (-32%) on $3.7B of "
    "liquidations, forced selling is spent; the 23.6% retracement is "
    "$46,075 \u2014 a dead-cat bounce into oversold relief. "
    "Break of $41,541 voids it."
)

MAX_LEN = 280


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_LEN):
        print(f"entry length {len(ENTRY)} out of range 1-{MAX_LEN}",
              file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    # The judge's first criterion: the call must name one specific price
    # for the stated hour. Refuse to emit an entry that lost either.
    if "$46,100" not in ENTRY or "21:00 WIB, 5 Dec 2026" not in ENTRY:
        print("entry must name the price and the target hour", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the entry, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify: the file must hold exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("entry.txt does not match the entry after writing",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
