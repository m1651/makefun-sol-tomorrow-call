# SOL Tomorrow: The Sharpest Call Wins

[![Competition](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![Rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/m1651/makefun-sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard)
[![Reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/m1651/makefun-sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

A one-shot Solana price call for tomorrow (Dec 5): a concrete level, a real
market thesis, and a checkable invalidation level, written to
`/output/entry.txt`.

## The call

> SOL trades $64-$68 tomorrow: at $66.73 it sits between the $66 support
> that held today's dip to $65.98 and $70 overhead supply, so a quiet range
> day into the weekend is the base case. Invalidated by a daily close below
> $63, which opens a flush toward $58.

## How it works

`main.py` writes the call text to `/output/entry.txt`. The grading sandbox
has no network, so the text is fixed at build time from the live SOL price
fetched while building: CoinGecko $66.73 (2026-12-04T10:13Z), cross-checked
against Kraken SOLUSD last $66.64 (24h range $65.98-$69.74, open $68.68).

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
