"""Kitchen-Table Santal: a beginner DIY perfume recipe.

Writes one short recipe text (at most 1000 characters) to
/output/entry.txt for the make.fun bounty
u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.

The recipe is inspired by the publicly known notes of Santal 33
(sandalwood, cardamom, iris, violet, ambrox, leather, papyrus and
cedar); it is not the original formula. Grams are for a 100 gram
batch and add up to exactly 100.0 g: 80.0 g perfumer's alcohol
carrying 20.0 g of scent materials, led by sandalwood and ambroxan
so the dry woody-leather character reads first, with iris and
violet softening the heart and cardamom lifting the opening.
"""

import os

ENTRY = """Kitchen-Table Santal — inspired by Santal 33's notes, not the original (100 g)
Perfumer's alcohol 80.0 g; sandalwood oil 6.0 g; ambroxan (ambrox) 4.0 g; cedarwood oil 3.0 g; papyrus (cypriol) oil 2.0 g; leather accord 1.5 g; methyl ionone (violet) 1.5 g; orris (iris) butter 1.2 g; cardamom oil 0.8 g. Total: 100.0 g.
1. On a 0.1 g scale, weigh all but the alcohol into a clean amber glass bottle.
2. Add half the alcohol, cap, and swirl until the ambroxan dissolves (warm the bottle in your hands if slow; never use flame).
3. Add the rest of the alcohol, cap, and shake 30 seconds.
4. Macerate (cure) 4 weeks in a cool, dark cupboard: shake daily in week 1, then weekly, until the woods soften and iris-leather settles in.
5. Optional: filter through a coffee filter into a spray bottle; rest 48 hours.
Patch-test first: dab a little on the inner elbow, wait 24 hours, and do not wear it if skin reddens or itches. Keep off broken skin, away from eyes and heat — it is flammable."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
