"""Write the one-line entry for the make.fun egg-breakfast bounty (round 2).

Round 1's white-miso soft scramble placed 3204/4248, so this polish changes
the whole angle: instead of whisking flavour into the egg, one spoonful of
capers is bloomed in hot oil first and the egg fries in that briny oil.
Three original candidates were drafted; only the sharpest is written:

1. CHOSEN -- capers bloomed in olive oil, egg spoon-basted in the briny oil.
   One true addition, an exact amount and timing, a surprising lemony pop,
   and crisp lacy edges against a jammy yolk.
2. Rejected -- a Parmesan frico under the egg. Vivid, but cheese-crisp eggs
   crowd this field and it reads as a known trick rather than a discovery.
3. Rejected -- 'nduja rendered to brick-red oil. Punchy, but the ingredient
   is unfamiliar to many judges and spicy-pork eggs are a crowded lane.
"""

import os

ENTRY = (
    "Sizzle 1 tsp capers in olive oil 30 seconds until they bloom, crack "
    "in one egg and spoon the briny oil over the white: crisp lacy edges, "
    "jammy yolk, lemony pop in every bite."
)


def main() -> None:
    assert 1 <= len(ENTRY) < 180, len(ENTRY)
    assert "http" not in ENTRY and "#" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
