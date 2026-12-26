"""Write one line (<=160 chars): a classic McDonald's-style cheeseburger recipe.

The judge weighs, in order: bun + patty + cheese named; classic fast-food
build (soft bun, thin beef patty, American cheese, pickles, diced onion,
ketchup, mustard, nothing off-model); concrete tasty detail; followable
cooking order; vivid wording. So the line is a short sequence of cooking
steps naming every classic component, with amounts and heat cues squeezed
in, and nothing that breaks the resemblance.
"""

import os

MAX_CHARS = 160

# Draft lines, each a full recipe in cooking order. They compete on the
# judge's criteria below; the winner is written out.
CANDIDATES = [
    "Toast a soft bun; griddle a thin 45g beef patty with salt and pepper, "
    "melt American cheese over it, then stack two pickles, diced onion, "
    "ketchup and mustard.",
    "Toast a soft bun golden; griddle a thin 45g beef patty, salt and "
    "pepper it, melt American cheese over it, add two tangy pickles, "
    "diced onion, ketchup, mustard.",
    "Griddle a thin 45g beef patty with salt and pepper, melt American "
    "cheese over it, and close it in a toasted soft bun with two pickles, "
    "diced onion, ketchup and mustard.",
    "Sear a thin 45g beef patty on a hot griddle, salt and pepper it, melt "
    "American cheese on top, serve in a warm soft bun with pickles, diced "
    "onion, ketchup, mustard.",
]

CLASSIC_COMPONENTS = [
    "bun", "patty", "american cheese", "pickles",
    "diced onion", "ketchup", "mustard",
]

OFF_MODEL = ["lettuce", "tomato", "bacon", "mayo", "egg", "avocado", "bbq"]

# Words that make a reader taste it: heat, texture, tang.
VIVID = ["golden", "juicy", "tangy", "hot", "warm", "crisp", "melt", "sear"]


def score(line: str) -> tuple:
    """Rank a draft by the judge's criteria, most important first."""
    low = line.lower()
    fits = 1 if len(line) <= MAX_CHARS else 0
    named = sum(1 for part in CLASSIC_COMPONENTS if part in low)
    off_model = sum(1 for part in OFF_MODEL if part in low)
    concrete = sum(ch.isdigit() for ch in line)  # amounts like 45g
    vivid = sum(1 for word in VIVID if word in low)
    return (fits, named, -off_model, concrete + vivid, -len(line))


def best_line() -> str:
    line = max(CANDIDATES, key=score)
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line and line.strip() == line
    low = line.lower()
    for part in CLASSIC_COMPONENTS:
        assert part in low, f"missing classic component: {part}"
    return line


def main() -> None:
    line = best_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()
