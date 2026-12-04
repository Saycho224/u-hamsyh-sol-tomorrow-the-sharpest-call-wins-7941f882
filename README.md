# SOL Tomorrow: The Sharpest Call Wins

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Saycho224/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Saycho224/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

A one-call Solana price prediction for tomorrow (5 December 2026), built for the
[SOL Tomorrow: The Sharpest Call Wins](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
bounty on make.fun.

## The call

> SOL closes tomorrow at $68.40: after Thursday's flush to $62–63 liquidated
> $56.5M of longs, spot buyers are absorbing perps selling while RSI sits near
> 30, so the oversold bounce has room toward the $67.52 Bollinger band. The
> call is wrong if SOL closes the day below $63.00.

Built from live market data on 4 December 2026 (SOL $66.95 at build time):
Thursday's sell-off flushed leveraged longs, spot flow turned net buyer while
perps kept selling, and RSI near 30 marks an oversold tape — a modest bounce
toward the lower Bollinger band is the sharpest read, with the flush low as a
clean, checkable invalidation.

## How it works

`main.py` (Python 3.13, standard library only) reads `entry.txt` shipped
beside it, checks the 1–300 character gate, copies it byte-identically to
`/output/entry.txt`, and verifies the SHA-256 of the written file matches the
source before exiting.

## License

MIT — see [LICENSE](LICENSE).
