"""Iced matcha latte in grams: writes the entry recipe (<=500 chars)."""
import os

RECIPE = (
    "Perfect Iced Matcha Latte\n"
    "4g ceremonial matcha, 50g water at 75C, 170g cold (4C) whole/oat milk, "
    "12g honey/agave (or sugar syrup), 140g ice.\n"
    "1) Sift matcha into a bowl, add the 75C water, whisk briskly in a W "
    "motion 25 seconds until frothy, no lumps.\n"
    "2) Fill a glass with ice; stir milk and sweetener, pour over ice.\n"
    "3) Pour matcha slowly over the ice so it layers green on white; "
    "stir before drinking.\n"
    "Tip: 75C max - hotter makes matcha bitter; 4g per 220g liquid "
    "stays vivid, not milky."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 500, len(RECIPE)
    out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
