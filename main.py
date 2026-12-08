#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single, deterministic BTC price call for tomorrow (9 Dec 2026)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Call context (checked 2026-12-08 ~07:12 WIB, CoinGecko):
  BTC ~$47,492, +1.96% 24h, 24h range roughly $45,875-$48,653.
  Catalyst: FOMC rate decision Wed 9 Dec, 2:00 PM ET. Markets price a
  25bp hike to 4.00-4.25% at ~95%, so the hike itself is already in the
  price; a hold or a soft 2027 dot plot is the surprise that lifts risk.
"""

import os
import sys

CALL = (
    "Bitcoin rallies toward $50,000 tomorrow after the Fed's Dec 9 decision, "
    "as a soft 2027 dot plot would pull rate expectations lower and lift "
    "risk assets through the $48,650 resistance. "
    "Call dead on a daily close (UTC) below $45,875."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
