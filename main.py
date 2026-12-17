#!/usr/bin/env python3
"""Write a short original Libre-inspired kitchen perfume recipe."""

import os

ENTRY = """Libre-Inspired Kitchen Perfume (one 30 g bottle)
Original inspired-by blend, not the proprietary formula.
Top: lavender oil 0.9 g, mandarin oil 0.7 g, blackcurrant bud absolute 0.2 g, petitgrain oil 0.4 g.
Heart: orange blossom absolute 0.9 g, jasmine absolute 0.6 g; lavender carries through.
Base: white musk oil 0.6 g, vanilla absolute 0.4 g, cedarwood oil 0.3 g, ambergris accord 0.2 g.
Perfumer's alcohol 24.8 g. Total 30.0 g.
Method: Set a clean 30 ml spray bottle on a 0.1 g scale. Add base, heart, then top oils, taring between each. Add alcohol, cap, shake 30 seconds.
Macerate: Rest 2-4 weeks in a dark cupboard, shaking gently daily in week 1.
Safety: Patch-test one spray on your inner elbow; wait 24 hours and do not use if redness or itching appears.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
