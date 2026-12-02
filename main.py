"""Miso-Honey Midnight Toast — entry for The Midnight Toast Recipe Contest.

Writes the recipe text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), the single artifact the judge reads.
"""

import os

TEXT = """MISO-HONEY MIDNIGHT TOAST
One thick slice of white bread.
Ingredients: 1 tbsp soft butter, 2 tsp white miso, 1 tsp honey, a pinch of chilli flakes.
1. Mash the butter and miso into one amber paste; it smells like roasted nuts.
2. Toast the bread dark golden, until the edges crackle.
3. Spread the paste edge to edge while the toast is still steaming, so it melts into every pore.
4. Drizzle the honey in a slow zigzag and shower with chilli flakes.
Eat it standing at the counter: salty, sweet and warm, with a slow chilli hum at the end."""


def main():
    # Kit gate: entry.txt must be UTF-8 text of 1 to 600 characters,
    # not only white space. Fail loudly here rather than shipping a
    # text the sealed scorer would reject.
    assert 1 <= len(TEXT) <= 600, f"entry is {len(TEXT)} chars, outside 1-600"
    assert TEXT.strip(), "entry is only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
