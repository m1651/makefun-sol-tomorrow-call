#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes a one/two-sentence Solana price call for tomorrow (Dec 5) to
/output/entry.txt.

The grading sandbox has no network, so the call text is fixed at build time
from the live SOL price fetched while building:

  - CoinGecko simple price: SOL $66.73 USD (2026-12-04T10:13Z)
  - Kraken SOLUSD last: $66.64; 24h range $65.98-$69.74; open $68.68
  - Binance SOLUSDT: geo-blocked from this host, not used

Thesis: SOL is pinned between the $66 support that held today's dip
(24h low $65.98) and $70 overhead supply, so a quiet range day into the
weekend is the base case. Invalidation: a daily close below $63 opens a
flush toward $58.
"""

import os

ENTRY_TEXT = (
    "SOL trades $64-$68 tomorrow: at $66.73 it sits between the $66 support "
    "that held today's dip to $65.98 and $70 overhead supply, so a quiet range "
    "day into the weekend is the base case. "
    "Invalidated by a daily close below $63, which opens a flush toward $58."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
