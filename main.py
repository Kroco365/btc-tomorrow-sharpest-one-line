#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing-price
call for Friday 11 December 2026 and the single catalyst behind it.

Grounded at build time (Thu 10 Dec 2026 ~08:15 WIB): BTC ~$49,700
(CoinGecko $49,750 / Coinbase $49,652 / Kraken $49,647), +4.9% in 24h,
having reclaimed $50,000 after the 5 Dec waterfall to $40,833. The Fed
decided 9 Dec (a 25 bp cut was the market expectation); the November CPI
print lands today, 10 Dec, 8:30 a.m. ET, with consensus near -0.1% m/m
headline. A soft print extends the post-Fed rally, so the call is a
Friday close above $50,000 at $51,250 on that print.

Deterministic: the output is a fixed string. No network, no clock, no
randomness. Python 3.13, standard library only.
"""

import os

ENTRY = "Bitcoin closes Friday at $51,250 as today's November CPI print extends the post-Fed rally past $50,000."


def main() -> None:
    # OUTPUT_DIR exists only so the entry can be verified locally; the
    # grader sandbox runs with the default /output and no env set.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
