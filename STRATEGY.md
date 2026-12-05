# Strategy

Target: Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07 (the day
after the 2026-12-06 16:05 UTC entry deadline).

## Live data at build time (5 Dec 2026 ~23:17 WIB, Binance public API)

- Last price: $42,555.62
- 24h change: -17.10%
- 24h open: $51,331.12; high: $51,460.50; low: $40,832.87
- 4 Dec daily candle: open $52,853, low $42,000, close $45,500
- 5 Dec daily candle so far: open $45,500, high $45,937.50, low $40,832.87

## Reasoning

1. **The flush is the event.** A -18% day from $51,331 to $40,833 is a
   liquidation cascade, not orderly selling. Cascades clear leverage and
   usually print a sharp V-shaped first bounce, not an immediate new low.
2. **Buyers showed up at the low.** Price bounced ~4% off $40,833 and
   reclaimed the round $42,000 level. That is real dip demand, not a
   dead market.
3. **The cap is the prior close.** The 4 Dec close at $45,500 is the
   nearest overhead supply: sellers who bought the top of that range
   defend it. One more session does not retake it after a day like this.
4. **So the close sits between the two levels.** Above the reclaimed
   $42,000, below the $45,500 cap, roughly mid-range: **$43,900**.

## What the call is not

- No range, no ladder, no conditional. One number, one sentence.
- No bet on a second leg down: the bounce off $40,833 already argues
  against an immediate retest of the low before the 6 Dec close.
