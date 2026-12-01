#!/usr/bin/env python3
"""Write one upgraded instant-noodle recipe to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The recipe is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, and enforces the
competition gate: 1 to 1000 characters, not only white space.
"""

import os
import sys
from pathlib import Path

ENTRY = """THE PEANUT-MISO MIDNIGHT BOWL
One pack instant noodles, any flavour.
Broth: 1 tbsp peanut butter, 1 tsp white miso, 1 tsp chilli crisp, 1 tsp vinegar, 1/2 tsp sesame oil. Protein: 1 egg. Veg: 30g frozen peas, 1 spring onion. Toppings: 2 tbsp crushed peanuts, 1 tsp sesame seeds, 1 lime wedge.
1. Egg in 500ml cold water in a small pan. High heat to boil, 6:30, lift out, cool, peel, halve.
2. Same water, rolling boil, noodles in. Medium-high, 2 min.
3. Stir in sachet, peanut butter, miso, chilli crisp. 30 sec, till glossy.
4. Peas in, 1 min. Off the heat.
5. Stir in vinegar and sesame oil. Bowl it up, top with egg, spring onion, peanuts, seeds, lime.
Variations: Breakfast: swap peanuts for 2 rashers crisp bacon. Green: swap peas for shredded cabbage and more lime.
Tips: Cook noodles 1 min under packet time; they finish in the broth, springy not soggy. Never hard-boil peanut butter and miso or the broth splits. Acid goes in last, off the heat, to keep the bowl bright and balanced."""


def main() -> int:
    if len(ENTRY) < 1 or len(ENTRY) > 1000 or not ENTRY.strip():
        print("entry fails the 1 to 1000 character gate", file=sys.stderr)
        return 1
    if "\u2014" in ENTRY:
        print("entry contains an em dash", file=sys.stderr)
        return 1
    dest = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    path = Path(dest)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    # Self-check: what was written must be byte-identical to the entry,
    # so a failed disk write can never pass as a good run.
    if path.read_bytes() != ENTRY.encode("utf-8"):
        print("written entry does not match the entry text", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
