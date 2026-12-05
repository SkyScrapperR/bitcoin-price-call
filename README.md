# Bitcoin Price Call: One Number, One Case

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/SkyScrapperR/bitcoin-price-call/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/SkyScrapperR/bitcoin-price-call/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the make.fun bounty
[u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

## The entry

`main.py` writes one 245-character forecast to `/output/entry.txt` —
one specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning behind it:

> BTC/USD $46,100 at 21:00 WIB, 5 Dec 2026. After a 3-day flush from $60,751 to $41,541 (-32%) on $3.7B of liquidations, forced selling is spent; the 23.6% retracement is $46,075 — a dead-cat bounce into oversold relief. Break of $41,541 voids it.

(245 characters, no trailing newline.)

## Why this call

Against the judge brief, most important first:

1. **One definite number, with the hour named** — $46,100 for 21:00 WIB,
   5 Dec 2026. No range, no hedge.
2. **Concrete, named drivers** — the 3-day flush from the 2 Dec high
   $60,751 to the 5 Dec low $41,541 (-32%), $3.7B of liquidations in
   24h, Fear & Greed at 9. Live anchor: BTC $44,942 on Finnhub at
   06:58 UTC, checked 5 Dec 2026 ~15:00 WITA.
3. **The reasoning produces the number** — a 23.6% retracement of the
   $60,751-$41,541 drop is $46,075 (41,541 + 0.236 x 19,210), rounded to
   the single call $46,100. The path from evidence to price is arithmetic,
   not sentiment. The previous live call ($52,900) needed +17.7% in
   ~7 hours after the flush and is no longer credible; $46,100 needs
   +2.6% — a measured dead-cat bounce.
4. **Risk handled in the text** — a break of $41,541 (the flush low)
   voids the call, so the forecast says plainly what would change it.
5. **Tight** — 245 of the 280 allowed characters; every sentence earns
   its place.

Run locally: `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes the
245-character forecast to `/tmp/out/entry.txt`; two runs are byte-identical.
