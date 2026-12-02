"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt:
one slice of bread, four ordinary pantry ingredients, fast steps.
Pure stdlib, deterministic, no network, no input files.
"""

from pathlib import Path

RECIPE = """Midnight Honey-Soy Brown Butter Toast

1 thick slice white bread; 1 tbsp salted butter; 1 tsp honey; 1/2 tsp soy sauce; 1 tsp toasted sesame seeds.

Toast the bread until deep golden and crisp at the edges. Melt the butter in a small pan until it foams and smells nutty, about 30 seconds. Take it off the heat and stir in the honey and soy sauce until glossy and amber. Brush it all over the hot toast so the glaze sinks into the crumb, scatter over the sesame seeds, and eat at once - salty-sweet, buttery, crackling outside and soft and molten inside.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of gate 1-600"
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
