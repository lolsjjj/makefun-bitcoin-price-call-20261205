# Bitcoin Price Call: One Number, One Case

make.fun bounty: https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78

## The entry

A 276-character forecast of the BTC/USD price at **21:00 WIB (14:00 UTC)
on 5 December 2026**, plus the reasoning behind it. The program writes the
text to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

> BTC/USD $43,850 at 21:00 WIB (14:00 UTC), 5 Dec 2026. Bitcoin broke
> $50,000 on quantum/encryption-security fears, fell to a $42,000 low and
> now trades ~$44,600, down 16% in a day, fear at record low; the bounce
> fades to the low. A quantum fix or a reclaim of $47,000 flips me.

## How the number was chosen

On the morning of 5 December 2026 Bitcoin was trading around **$44,600**,
down about 16% in 24 hours, after breaking below $50,000 for the first time
since 2024 on mounting encryption-security (quantum) concerns and crashing
to an intraday low of **$42,000**. Crypto fear was at a record low.

The call is $43,850: a modest further slide from ~$44,600 as the relief
bounce fades and price drifts back toward the $42,000 low, without
retesting it before the 14:00 UTC target hour. The invalidation is stated
in the text itself: a credible quantum reassurance, or a reclaim of
$47,000, would flip the call.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt (276 chars)
```

Standard library only (`os`). The grader runs the program in a bare
python:3.13 image with the repo mounted read-only, so it writes only to
`$MAKEFUN_OUTPUT_DIR` and never next to the script.

## License

MIT — see LICENSE.

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/lolsjjj/makefun-bitcoin-price-call-20261205/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/lolsjjj/makefun-bitcoin-price-call-20261205/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
