"""Midnight Toast Recipe Contest entry.

Writes one toast recipe to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = """Midnight Hot-Honey Crunch Toast

Toast one thick slice of sourdough until deep golden and the edges crackle. While it is still hot, spread 1 tbsp crunchy peanut butter over it so it melts into the crumb. Drizzle 1 tsp honey in slow ribbons, scatter 1/2 tsp chilli flakes, and finish with a pinch of flaky sea salt. Sweet, salty, gently fiery \u2014 the honey pools into the warm peanut butter and every bite crackles. Ready in 2 minutes, no pan, no fuss."""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


PANTRY_INGREDIENTS = (
    "peanut butter",
    "honey",
    "chilli flakes",
    "flaky sea salt",
)


def validate_entry(text):
    """Guard: the recipe text must be intact before anything is written."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if not 1 <= len(text) <= 600:
        raise ValueError("entry text must be 1-600 characters, got %d" % len(text))
    pantry_found = [item for item in PANTRY_INGREDIENTS if item in text]
    if len(pantry_found) != 4:
        raise ValueError("expected 4 pantry ingredients, found %d" % len(pantry_found))
    if "sourdough" not in text:
        raise ValueError("expected 1 slice of sourdough bread in the recipe")
    if not text.startswith("Midnight Hot-Honey Crunch Toast"):
        raise ValueError("entry title mismatch")


def main():
    validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
