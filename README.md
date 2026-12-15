# crack-128-big-numbers-entry

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rendelsu/crack-128-big-numbers-entry/rank.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rendelsu/crack-128-big-numbers-entry/reward.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fastest Python factorer for the make.fun "Crack 128 Big Numbers" bounty: batch-gcd trial division by the primorial of the primes below 1000, tiered deterministic Miller-Rabin (exact below 2^62), square/cube/Fermat shortcuts, a Pollard p-1 stage for hard composites, and Pollard-Brent rho with an unrolled batch-gcd inner loop. Standard library only, single file `main.py`.

Entered on make.fun with referral code `rkkz4bh8`.

## Run it

```sh
python3 -P -s main.py
```

Reads the single case in `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes prime factors, one line per number, to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).
