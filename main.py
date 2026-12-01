#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the complete upgraded instant-noodle recipe to /output/entry.txt.
"""

import os

ENTRY = """Midnight Miso-Butter Bowl: one pack instant noodles.

Boost: 15g white miso, 10g butter, 5ml sesame oil, 400ml water, sachet. Protein: 80g chicken thigh, 5mm slices, 10g gochujang + 5g honey. Veg: 50g spinach, 2 spring onions, 30g. Egg: 1. Topping: 15g peanuts, 5g sesame.

1. Boil water, high heat; add the egg, 6½ minutes, ice water 2 minutes, peel.
2. Boil 400ml water, high heat. Add noodles + sachet; 2 minutes, stir in miso, butter, sesame oil; 1 minute, medium heat.
3. Add chicken; 2 minutes, medium-high heat, turn once, until glazed; heat off, fold in spinach, spring onions; rest 60 seconds.
4. Serve, halve the egg, scatter peanuts, sesame.

Variations: Peanut-lime: 20g peanut butter for miso, 10ml lime juice. Mushroom: 80g mushrooms for chicken, fried 3 min.

Tips: Noodles 1 minute under pack time; they finish in the broth. Miso in off a hard boil, so it stays fragrant. Serve at once, wide bowl; a narrow bowl steams them soft."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
