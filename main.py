"""Pocket Tin Mademoiselle: a solid, alcohol-free inspired-by perfume.

The twist: instead of another spray, the scent is set into a pocket
tin of beeswax and jojoba, so there is no alcohol, no maceration,
and it can be worn the same evening it is made. The recipe is built
from the drop counts below and written to /output/entry.txt; the
contest gate accepts 1 to 800 characters of UTF-8 text.
"""

import os

# Drops per layer, following the public notes: citrus on top, rose /
# jasmine / lychee in the heart, patchouli / vetiver / vanilla /
# white musk at the base. Lychee, vanilla and white musk are sold as
# fragrance oils; the rest are ordinary essential oils.
LAYERS = [
    ("base", [("patchouli", 2), ("vetiver", 1), ("vanilla", 2),
              ("white musk", 3)]),
    ("heart", [("May rose", 5), ("jasmine", 3), ("lychee", 3)]),
    ("top", [("Sicilian orange", 5), ("bergamot", 4)]),
]

NOTES = [name for _, drops in LAYERS for name, _ in drops]


def drop_list(drops):
    """Render [(name, n), ...] as '2 drops patchouli, 1 vetiver, ...'."""
    parts = []
    for i, (name, n) in enumerate(drops):
        unit = " drops " if i == 0 else " "
        parts.append(f"{n}{unit}{name}")
    return ", ".join(parts)


def build_recipe():
    lines = [
        "Pocket Tin Mademoiselle - a solid, alcohol-free inspired-by "
        "perfume to wear tonight.",
        "You need: a 15 ml tin, 1 tsp beeswax pellets, 2 tsp jojoba "
        "oil, a mug, hot water, a toothpick, and the oils below "
        "(lychee, vanilla, white musk as fragrance oils, the rest "
        "essential oils).",
        "1. Put beeswax and jojoba in the tin, stand in a mug of "
        "just-boiled water, stir until melted, then lift it out.",
    ]
    step = 2
    for layer, drops in LAYERS:
        extra = " last, so the citrus stays bright" if layer == "top" else ""
        lines.append(
            f"{step}. Stir in the {layer}{extra}: {drop_list(drops)}."
        )
        step += 1
    lines.append(
        "5. Let it set 20 minutes. Warm a fingertip on it, "
        "dab wrists and neck. Patch-test first."
    )
    lines.append(
        "Too earthy? Remelt in the mug, add 2 drops orange. "
        "Too sweet? Remelt, add 1 drop vetiver."
    )
    return "\n".join(lines)


def main():
    recipe = build_recipe()
    # Self-checks: every public note present, inside the size gate.
    for note in NOTES:
        assert note in recipe, f"missing note: {note}"
    assert 1 <= len(recipe) <= 800, f"recipe is {len(recipe)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe + "\n")
    total = sum(n for _, drops in LAYERS for _, n in drops)
    print(f"wrote {len(recipe)} characters, {total} drops total")


if __name__ == "__main__":
    main()
