# Bitcoin Price Call: One Number, One Case

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/LBS16ST/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/LBS16ST/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Bounty: https://make.fun/c/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78

One definite BTC/USD call for 21:00 WIB, 5 December 2026, derived by visible
arithmetic from live-verified levels: spot $52,121 (Finnhub, 2026-12-04
03:01 UTC) plus the $2,202 average payroll move lands at $54,323, under the
$54,759 resistance, after the $60,177 → $50,730 liquidation flush overshot the
NSA post-quantum warning. Invalidation: a break below $50,730.

## Run

Python 3.13, standard library only, deterministic, no network:

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # local test override
```

The program validates its own output before writing: at most 279 characters
including the trailing newline, and it must carry a `$` price, `21:00 WIB`,
`5 Dec`, and a `Dies …` invalidation line.

## License

MIT — see [LICENSE](LICENSE).
