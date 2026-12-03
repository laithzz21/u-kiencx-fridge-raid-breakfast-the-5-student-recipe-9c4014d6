#!/usr/bin/env python3
"""Write the fridge-raid breakfast recipe entry to the output path."""
import os
from pathlib import Path

ENTRY = """Fridge-Raid Protein Stack (10 minutes, ~38g protein)

Ingredients (1 serving):
- 3 eggs
- 40g oats
- 150g Greek yogurt
- 1 slice bread, torn into pieces
- 100g frozen mixed vegetables
- Splash of oil and milk, salt, pepper, chilli flakes

Method:
1. Whisk eggs with milk, salt and pepper. Stir in oats and rest 2 minutes to thicken.
2. Heat oil in a non-stick pan over medium heat. Fry frozen veg for 3 minutes until hot and lightly golden at the edges.
3. Pour in the egg-oat mix, scatter bread over the top and press it down gently.
4. Cook 3-4 minutes until set underneath, then flip in sections (or fold like an omelette) and cook 1 minute more.
5. Slide onto a plate, spoon yogurt over the top and finish with chilli flakes.

One pan, one hob, no special shopping. Crisp bread, soft savoury egg, sweet veg and cool creamy yogurt: a proper hot, budget breakfast from almost nothing. Protein: about 38g per serving."""


def validate(text):
    assert text == text.strip(), "surrounding whitespace"
    assert len(text) <= 1000, f"too long: {len(text)} chars"
    assert all(ord(c) >= 32 or c == "\n" for c in text), "control characters"
    for needle in ("Ingredients", "Method", "protein", "eggs", "oats", "yogurt"):
        assert needle.lower() in text.lower(), f"missing {needle}"
    # Numbered steps 1-5 must all be present, in order.
    positions = [text.index(f"\n{n}. ") for n in range(1, 6)]
    assert positions == sorted(positions), "steps out of order"
    # Ingredient amounts and the one-pan / time promises must be explicit.
    for needle in ("3 eggs", "40g", "150g", "100g", "10 minutes", "38g"):
        assert needle in text, f"missing amount/detail: {needle}"
    words = text.split()
    assert 80 <= len(words) <= 220, f"unexpected word count: {len(words)}"


def main():
    validate(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT")
    if out:
        path = Path(out)
    elif Path("/output").is_dir():
        path = Path("/output/entry.txt")
    else:
        path = Path("./output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(payload)
    # Read back and assert a byte-for-byte match with what was intended.
    assert path.read_bytes() == payload, "read-back mismatch"


if __name__ == "__main__":
    main()
