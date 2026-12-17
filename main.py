#!/usr/bin/env python3
"""Entry for make.fun's Luxury Vanilla Coffee Room Scent Recipe.

The grader runs this file in a sandbox; it writes one short English
recipe to /output/entry.txt. The gate accepts 1-800 characters of
UTF-8 text, so the recipe is validated before it is written.
"""

import os

RECIPE = """Toasted Walnut, Cracked Coffee & Vanilla Bean Room Simmer

Ingredients: 750 ml water; 35 g dark-roast coffee beans, lightly
cracked; 1 split vanilla pod; 20 g walnuts; 12 g dark brown sugar;
5 g cocoa; 1 strip of lemon zest; a pinch of salt.

Method: 1) Toast beans and walnuts over medium heat 90 seconds,
shaking, until nutty, never smoking. 2) Add water, sugar, cocoa, zest,
salt. 3) Barest simmer (small bubbles, no boil) 20 minutes, topping
up below 600 ml. 4) Scrape in vanilla seeds, add pod, simmer 5 minutes:
late vanilla stays perfumed above the coffee. 5) Rest 10 minutes;
leave the pan in the room, lid off.

Scent: deep coffee rounded by walnut and cocoa, warm vanilla on top,
faint lemon at the edge - a quiet, costly cafe doorway. Room scent
only; never on skin, never unattended.
"""

REQUIRED = ("vanilla", "coffee", "750 ml", "simmer", "Room scent")


def build_entry() -> str:
    """Return the validated entry text, or raise if it breaks the gate."""
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} characters; gate is 1-800")
    lowered = text.lower()
    for needle in REQUIRED:
        if needle.lower() not in lowered:
            raise ValueError(f"entry is missing required detail: {needle}")
    return text


def main() -> None:
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
