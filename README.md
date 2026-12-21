# Compounding cash versus fresh believers

![make.fun](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/rayarvan77/ai-stocks-vs-bitcoin-1221b/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/rayarvan77/ai-stocks-vs-bitcoin-1221b/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-year-out-c498642b)

A single-line market call for the [make.fun](https://make.fun) AI stocks
versus Bitcoin bounty, written out by a deterministic Python program.

## The call and the mechanism

The line commits without a hedge: AI stocks outperform Bitcoin over the
next twelve months. The reason is a contrast in where returns come
from.

- AI companies collect money every quarter. Chips ship, cloud capacity
  is rented by the hour, software renews; earnings and buybacks can
  compound even in a year when sentiment merely goes sideways.
- Bitcoin books no revenue and pays no dividend. Its price advance
  depends on the next buyer arriving with more conviction than the
  last seller, which is a fine engine in a mania and a fragile one
  when liquidity tightens.

"Compounding cash" against "fresh believers" is the whole thesis in
four words: one side is paid by customers, the other is paid by
successors. That asymmetry is why the horizon matters — twelve months
is long enough for four earnings seasons to accumulate, and long
enough for a belief-driven asset to meet a quarter where belief
pauses.

## Form

Both assets are named, the winner is named, the twelve-month window is
stated, and the because-clause arrives in the same breath. The program
asserts the 180-character ceiling plus the presence of both names
before writing, so the submitted text cannot drift from the argument
described here.

## Run it

```bash
python3 main.py
```

Output goes to `/output/entry.txt` under the harness and to
`./output/entry.txt` locally. Python standard library only, no
network calls, byte-identical text on every run.
