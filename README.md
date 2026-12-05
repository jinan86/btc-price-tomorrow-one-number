[![make.fun · u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/jinan86/btc-price-tomorrow-one-number/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/jinan86/btc-price-tomorrow-one-number/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

# Bitcoin Price Tomorrow: One Number, One Reason

Entry for [make.fun bounty `u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f`](https://make.fun/c/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f) — $2 total. One exact Bitcoin price in USD for the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07 (the day after the entry deadline), plus one sentence of reasoning.

> $43,900 — after the flush to $40,833 flushed leverage and buyers reclaimed $42,000, a partial bounce stalls just under the $45,500 prior daily close.

## The call

5 December 2026 was a crash day: BTC opened at $51,331, dumped to an intraday low of $40,833 (-18% in 24h), then bounced to ~$42,556 at build time. The flush cleared leveraged longs and dip buyers stepped in at $40,833, reclaiming the psychological $42,000 level — but the prior daily close at $45,500 caps how far the bounce can run in one more session. So the 6 December close lands as a partial retracement: above $42,000, below $45,500 — $43,900.

## Run

```sh
python3 main.py
```

Writes the call (149 characters) to `/output/entry.txt`. Python 3 standard library only — no network, no file reads outside this repository, deterministic output (byte-identical across runs).

## Files

- `main.py` — the program (the price and reasoning are embedded as constants)
- `PROMPT.txt` — the build prompt, verbatim
- `STRATEGY.md` — the strategy behind the call
- `LICENSE` — MIT
