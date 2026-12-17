"""Write one cold brew concentrate recipe to the output directory.

The recipe is a single short text (at most 180 characters) for a home
brewer with a kitchen scale, a jar and a paper filter. It states exact
grams, a grind cue, a steep time, a dilution ratio and one pro secret
that keeps bitterness out of the cup.
"""

import os

RECIPE = (
    "100g coarse coffee (breadcrumbs), sift out fines; add 500g cold "
    "water (1:5) in jar, stir 10 sec, cover 16h at 20C. Paper-filter, "
    "never squeeze. Dilute 1:2. No fines, no bitterness."
)


def output_path():
    """Return where entry.txt belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    data = RECIPE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
