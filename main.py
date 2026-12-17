"""Cold brew concentrate formula, written as one judged line.

The recipe favours a strong 1:8 concentrate that survives ice, a
long room-temperature steep for sweetness, and a gentle filter so
the bitter fines stay in the jar instead of reaching the glass.
"""

from pathlib import Path

# Ratio first, poetry second: 100 grams of coffee to 800 grams of
# water is repeatable on any kitchen scale, and the 1:1 serving
# dilution lands near a normal drinking strength over ice.
RECIPE = (
    "100g coarse-ground coffee + 800g cold water in a jar; "
    "stir, steep 14h, filter, dilute 1:1 over ice. "
    "Secret: rinse the filter, never squeeze grounds - bitterness hides there."
)

# The bounty caps the program output at 180 characters, so the
# guard below fails loudly rather than shipping a truncated recipe.
MAX_CHARS = 180
OUTPUT = Path("/output/entry.txt")


def check_recipe(text: str) -> str:
    """Return the recipe if it is one line inside the cap."""
    if "\n" in text or "\r" in text:
        raise ValueError("recipe must stay on a single line")
    if text != text.strip():
        raise ValueError("recipe has stray surrounding whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, cap is {MAX_CHARS}")
    # Every judged element has to be present in the one line:
    # grams, grind cue, steep time, dilution and the pro secret.
    for token in ("100g", "800g", "coarse", "14h", "1:1", "Secret"):
        if token not in text:
            raise ValueError(f"recipe is missing {token!r}")
    return text


def main() -> None:
    """Validate the formula, write it out, and echo it."""
    recipe = check_recipe(RECIPE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(recipe, encoding="utf-8")
    print(recipe)


if __name__ == "__main__":
    main()
