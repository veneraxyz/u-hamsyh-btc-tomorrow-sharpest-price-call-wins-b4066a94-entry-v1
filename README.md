# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg?owner=veneraxyz&repo=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-entry-v1)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg?owner=veneraxyz&repo=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-entry-v1)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg?owner=veneraxyz&repo=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-entry-v1)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small deterministic program that writes tomorrow's Bitcoin price call to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## The call (for 9 Dec 2026)

> Bitcoin rallies toward $50,000 tomorrow after the Fed's Dec 9 decision, as
> a soft 2027 dot plot would pull rate expectations lower and lift risk assets
> through the $48,650 resistance. Call dead on a daily close (UTC) below
> $45,875.

- **Direction:** up, toward $50,000 — one direction, one target.
- **Catalyst:** the FOMC rate decision on Wed 9 Dec, 2:00 PM ET. A 25bp hike
  to 4.00–4.25% is ~95% priced in, so the decision itself is not the
  surprise — the 2027 dot plot is. A soft dot plot pulls rate expectations
  lower and lifts risk assets, driving the rally through resistance.
- **Invalidation:** a daily close (UTC) below $45,875 (the 24h low).
- **Context at writing (8 Dec 2026 ~07:12 WIB):** BTC ~$47,492, +1.96% 24h,
  24h range roughly $45,875–$48,653 (CoinGecko).

## Run

```sh
python3 main.py
```

Writes `entry.txt` (2 sentences, well under 400 characters) to the output
directory. No network access at runtime — the call text is baked in.
