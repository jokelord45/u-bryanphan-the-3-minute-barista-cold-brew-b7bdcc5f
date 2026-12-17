#!/usr/bin/env python3
"""Write one short cold brew concentrate recipe to /output/entry.txt.

Design notes (180-char cap, judged on precision and repeatability):
- 80g coffee : 640g water is an exact 1:8 concentrate ratio; diluted
  1:1 it lands at a balanced drinking strength.
- Coarse, breadcrumb-size grounds and a 16h steep at 20C extract
  sweetness without the harshness of fine grounds or heat; an exact
  temperature beats a vague "room temperature" for repeatability.
- The anti-bitterness secret is concrete: never squeeze the grounds
  (that forces bitter fines through the paper) and add a pinch of
  salt, which suppresses perceived bitterness.
"""

import os

RECIPE = (
    "80g coarse (breadcrumb) coffee + 640g cold water (1:8) in jar; "
    "stir, cover, steep 16h at 20C. Paper-strain; never squeeze "
    "grounds (bitterness). Dilute 1:1 water/ice; pinch salt."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, f"recipe is {len(RECIPE)} chars, cap is 180"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(f"{len(RECIPE)} chars: {RECIPE}")


if __name__ == "__main__":
    main()
