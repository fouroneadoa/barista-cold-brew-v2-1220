# Hot-rinse the filter: 1:6, 16h, sweet cocoa

[![make.fun competition](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/fouroneadoa/barista-cold-brew-v2-1220/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/fouroneadoa/barista-cold-brew-v2-1220/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun bounty
[The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f):
one cold brew concentrate recipe in at most 180 characters.

## Formula

100g medium coffee, coarse sea-salt, +600g 20C water (1:6) in 1L jar;
stir 10s, lid, steep 16h. Hot-rinse paper filter, drain untouched.
Serve 80g+120g water (1:1.5): sweet cocoa.

- Steep ratio 1:6 — 600g water / 100g coffee = 6.
- Serving ratio 1:1.5 — 120g water / 80g concentrate = 1.5.
- Pro secret: hot-rinse the paper filter and let it drain untouched,
  so no paper taste and no squeezed-out bitterness.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
# or
OUT_DIR=/output python3 main.py
```

Stdlib only. Writes `entry.txt` (179 characters, no trailing newline)
into the output directory, creating it if needed. The program asserts
the 1–180 character gate and both ratio calculations before writing.

## License

MIT — see [LICENSE](LICENSE).
