# [BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

[![BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Kroco365/btc-tomorrow-sharpest-one-line/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/Kroco365/btc-tomorrow-sharpest-one-line/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One sentence, one exact BTC/USD close call for tomorrow — Friday 11 December 2026 — and the single catalyst behind it. Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76).

## The call

> Bitcoin closes Friday at $51,250 as today's November CPI print extends the post-Fed rally past $50,000.

103 characters, one sentence, no hedge: an exact close level, a named catalyst, and the direction stated plainly.

## Why this call

Grounded in the live market at build time (Thu 10 Dec 2026, ~08:15 WIB):

- **BTC ~$49,700** — CoinGecko $49,750, Coinbase spot $49,652, Kraken last $49,647 — up ~4.9% in 24 hours, having reclaimed $50,000 after the 5 December waterfall to an intraday low of $40,833.
- **The Fed decided on 9 December** (a 25 bp cut was the market expectation), so the rate backdrop into tomorrow is dovish.
- **The November CPI print lands today, 10 December, at 8:30 a.m. ET** (BLS schedule), with consensus near −0.1% month-on-month headline. A soft print is the one scheduled event that extends the post-Fed rally into Friday's close — the market digests CPI plus the Fed aftermath, and the reclaim of $50,000 turns into the next leg up toward $51,250.

One direction, one target, one catalyst: the CPI print is the trigger, $51,250 is the close.

## How it runs

`main.py` (Python 3.13, standard library only, no network) writes the sentence above to `/output/entry.txt`. It is fully deterministic: run it twice and the output is byte-identical (verified locally — same md5 on both runs, 103 characters, one sentence).

Set `OUTPUT_DIR` to redirect the output when testing locally; the sandbox default is `/output`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
