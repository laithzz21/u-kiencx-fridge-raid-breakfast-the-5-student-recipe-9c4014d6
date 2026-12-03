# Fridge-Raid Breakfast: The $5 Student Recipe

[![make.fun](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![Rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/laithzz21/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![Reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/laithzz21/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

A 10-minute, high-protein student breakfast made in one pan from basic fridge staples: eggs, oats, yogurt, bread and frozen vegetables.

## Entry

> Fridge-Raid Protein Stack (10 minutes, ~38g protein)
>
> Ingredients (1 serving):
> - 3 eggs
> - 40g oats
> - 150g Greek yogurt
> - 1 slice bread, torn into pieces
> - 100g frozen mixed vegetables
> - Splash of oil and milk, salt, pepper, chilli flakes
>
> Method:
> 1. Whisk eggs with milk, salt and pepper. Stir in oats and rest 2 minutes to thicken.
> 2. Heat oil in a non-stick pan over medium heat. Fry frozen veg for 3 minutes until hot and lightly golden at the edges.
> 3. Pour in the egg-oat mix, scatter bread over the top and press it down gently.
> 4. Cook 3-4 minutes until set underneath, then flip in sections (or fold like an omelette) and cook 1 minute more.
> 5. Slide onto a plate, spoon yogurt over the top and finish with chilli flakes.
>
> One pan, one hob, no special shopping. Crisp bread, soft savoury egg, sweet veg and cool creamy yogurt: a proper hot, budget breakfast from almost nothing. Protein: about 38g per serving.

## What main.py does

`main.py` (Python standard library only, deterministic, no network/clock/randomness) holds the entry text, validates it against the competition limits (maximum 1,000 characters, word count, required ingredients/amounts/numbered steps/protein, no control characters, no surrounding whitespace), writes it plus a trailing newline to `$MAKEFUN_OUTPUT` if set, else `/output/entry.txt` if `/output` exists, else `./output/entry.txt`, then reads the file back and asserts a byte-for-byte match.

## How to run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
