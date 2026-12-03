"""One Pan, One Perfect Omelette.

A complete omelette recipe as plain text: exact amounts for the eggs,
the fillings and the extras, step by step cooking with times and heat,
two variation ideas, and three tips for an omelette that stays fluffy
and golden and never turns rubbery. The program writes the whole
recipe to /output/entry.txt.
"""

import sys
from pathlib import Path

RECIPE = (
    "Three eggs, 15g butter, a pinch of salt, 30g grated cheddar, chopped chives. "
    "Beat the eggs 20 seconds until yolk and white are one colour, "
    "then stir in the salt. Melt the butter in a 20cm pan over medium heat for 45 "
    "seconds until it foams and stops sizzling. Pour in the eggs and stir with a "
    "spatula for 30 seconds, scraping the edges toward the centre. After about 90 "
    "seconds, when the top is still slightly wet, sprinkle the cheddar and chives "
    "over one half. Tilt the pan, fold the empty half over the filling, slide it "
    "onto a warm plate. Rest 30 seconds. Variation one: 40g smoked salmon and lemon "
    "instead of cheddar, added after folding. "
    "Variation two: 50g mushrooms, sliced and fried 3 minutes first, with thyme "
    "instead of chives. Tip one: cold eggs straight from the fridge set slower and "
    "stay tender. Tip two: if the butter browns, the pan is too hot, wipe it out "
    "and start again. Tip three: it finishes cooking on the plate, so take it off "
    "while it still looks underdone."
)

DESTINATION = Path("/output/entry.txt")


def check_text(text):
    """The gate: 1 to 1000 characters, not blank."""
    body = text.strip()
    if not body:
        raise ValueError("entry must not be blank")
    if not 1 <= len(body) <= 1000:
        raise ValueError("entry is %d chars, gate allows 1-1000" % len(body))
    return body


def main(where):
    body = check_text(RECIPE)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(body + "\n", encoding="utf-8")
    if where.read_text(encoding="utf-8") != body + "\n":
        raise ValueError("round trip mismatch: file does not hold the recipe")
    print("wrote %s (%d chars)" % (where, len(body)))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
