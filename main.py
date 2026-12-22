"""Kitchen Perfumery: a small inspired-by J'adore perfume recipe.

Running this file writes the finished recipe text to entry.txt in the
output folder chosen by the MAKEFUN_OUTPUT_DIR environment variable,
or to /output when that variable is not set.
"""

RECIPE = (
    "Kitchen Perfumery: Inspired by J'adore (10 ml, about 20% oils)\n"
    "An original inspired-by blend, not the proprietary formula.\n"
    "Carrier: 8 g perfumer's alcohol.\n"
    "Top: pear 2 drops, melon 1, magnolia 2, peach 2, mandarin 2, "
    "bergamot 2.\n"
    "Heart: jasmine 6 drops, lily-of-the-valley 4, tuberose 3, freesia 3, "
    "rose 3, orchid 2, plum 2, violet 2.\n"
    "Base: musk 4 drops, vanilla 3, cedar 2, blackberry 1.\n"
    "Add the base oils to the alcohol first and swirl gently. Stir in "
    "the heart oils next, then finish with the bright top oils. Cap "
    "the bottle and rest it 2 weeks in a dark place, shaking daily.\n"
    "It opens fresh and fruity, blooms into a bright golden floral, "
    "and settles into soft musk-vanilla. Patch test: dab a little "
    "inside your elbow, wait 24 hours, and stop if irritation occurs.\n"
)


def write_recipe():
    """Save the recipe text as UTF-8 entry.txt in the output folder."""
    import os

    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    return target


if __name__ == "__main__":
    write_recipe()

