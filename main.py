"""Madam Moiselle perfume recipe entry for make.fun.

Writes one short DIY recipe (<=280 characters) to /output/entry.txt.
Pure stdlib.
"""

import os

RECIPE = (
    "Madam Moiselle: 6 bergamot, 4 mandarin, 3 orange, 2 orange blossom, "
    "3 Turkish rose, 2 jasmine, 2 ylang-ylang, 1 mimosa, 2 patchouli, "
    "2 vetiver, 2 vanilla, 1 tonka, 1 opoponax, 1 white musk in 30ml alcohol. "
    "Age 4wks, shake weekly, filter, dilute 20%. "
    "Patch-test: citrus sensitises"
)


def main():
    # The sealed scorer gates on 1-280 UTF-8 characters, not only whitespace.
    # Enforce the same gate here so a bad recipe fails loudly instead of
    # shipping an invalid entry.
    assert 1 <= len(RECIPE) <= 280, f"recipe is {len(RECIPE)} chars, gate is 1-280"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
