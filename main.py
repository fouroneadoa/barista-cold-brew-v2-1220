#!/usr/bin/env python3
"""Cold brew concentrate formula entry writer (stdlib only).

Writes the fixed 179-character recipe to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR, then
to ./output. The directory is created if needed and never deleted.
"""

import os
from pathlib import Path

ENTRY = (
    "100g medium coffee, coarse sea-salt, +600g 20C water (1:6) in 1L jar; "
    "stir 10s, lid, steep 16h. Hot-rinse paper filter, drain untouched. "
    "Serve 80g+120g water (1:1.5): sweet cocoa."
)


COFFEE_G = 100
STEEP_WATER_G = 600
CONCENTRATE_G = 80
DILUTION_WATER_G = 120


def check_formula() -> None:
    # Ratio arithmetic behind the recipe text, verified in code.
    assert STEEP_WATER_G / COFFEE_G == 6  # 1:6 concentrate steep
    assert DILUTION_WATER_G / CONCENTRATE_G == 1.5  # 1:1.5 serving
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY) == 179
    for token in ("100g", "600g", "1:6", "16h", "80g", "120g", "1:1.5"):
        assert token in ENTRY, token


def main() -> None:
    check_formula()
    out = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "output"
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
