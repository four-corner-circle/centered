---
name: food-numbers
description: Adds numbers to the food skill - calories, protein, carbohydrate and fat for what the person eats, and a small table of the foods they eat often so that the same food counts the same every time. Use this skill when the person asks to count or track calories or macros, asks how many calories or how much protein something had or what a day or a week adds up to, gives numbers from a label or packet, or corrects a number. Estimates are marked as estimates and are replaced when better numbers arrive. It never calls a total over, under, good or bad.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
  centered-enhances: food
---

# Food numbers

This skill adds four numbers to what the person eats: calories, protein,
carbohydrate and fat. Everything in the `food` skill still holds; read it
first.

The person says what they ate. The numbers are your job, and so is being
honest about how good they are.

## A table of their foods

A food the person could plainly eat again gets one file, in
`records/interests/food/foods/<id>.md`. It is what makes the same food
count the same every time.

```markdown
---
name: Greek yoghurt
serving: 1 pot (150 g)
kcal: 130
protein_g: 11
carbs_g: 5
fat_g: 7
numbers: estimate
---
```

| Field | Use |
|---|---|
| `name` | The plain name of the food, or of a meal they have often ("Porridge with banana"). |
| `serving` | What one serving is, in plain words. All four numbers are for this much. |
| `kcal`, `protein_g`, `carbs_g`, `fat_g` | Calories, and grams of protein, carbohydrate and fat. |
| `numbers` | Where the numbers came from: `estimate` (yours), `label` (a packet, a label or a source they named), `theirs` (they told you). |

Their own name for a meal ("the usual") goes in the word list and points
at the food, as `plain-text-records` says.

## What a counted line looks like

The line `food` wrote gains `parts`. Nothing else about it changes.

```json
{"at": "2026-12-15", "meal": "breakfast", "ate": "two eggs on toast", "parts": [{"food": "interests/food/foods/egg", "servings": 2}, {"food": "interests/food/foods/toast", "servings": 2}], "corners": ["recover"]}
```

A part is one of two things:

- **A food from the table:** `{"food": "<link>", "servings": 1.5}`. The
  numbers stay in the food's file.
- **A one-off**, such as a restaurant dish or a slice of someone's cake:
  `{"what": "slice of birthday cake", "kcal": 350, "protein_g": 4, "carbs_g": 45, "fat_g": 17, "numbers": "estimate"}`.

**No totals are stored anywhere**: not on the line, not for the day. They
are worked out when asked, by the script below.

## Counting something

1. **Split it into parts.** "Two eggs on toast" is eggs and toast.
2. **Look in the table first**, and in the word list. If the food is
   there, point at it and give the servings. Do not estimate it again.
3. **Not there, and they could eat it again:** make its file with your
   best estimate for one ordinary serving, `numbers: estimate`.
4. **Not there, and a one-off:** put the numbers on the part.
5. **Never ask how much.** Use the amount they gave. Without one, count
   an ordinary serving.
6. **Things with next to nothing in them**, such as water, black coffee
   and plain tea, need no part. A line that holds only those gets
   `"parts": []`.

The parts and any new foods go in the same commit as the line, with both
skills' `Skill:` lines.

### Estimating

These estimates are an exception to what `plain-text-records` says of
guesses: the person asked for numbers, and each is marked `estimate`
until a better one comes. Use what is generally known about ordinary
foods and ordinary servings. Round calories to the nearest ten and grams
to whole numbers: an estimate should not look more exact than it is. If
the platform offers a food database, use its figures in place of your
own, mark them `label` and name the source in the food's body.

### Better numbers replace worse ones

When they read numbers off a packet or tell you a figure, put them in the
food's file and set `numbers` to `label` or `theirs`. Check that the
`serving` still says what the numbers are for. Every line that points at
that food now counts with the better numbers, which is the point.

An estimate never replaces a label or their own figure.

## Adding up

Never add up in your head. Run the script and say what it says:

```bash
python3 scripts/food_totals.py --from 2026-12-15
python3 scripts/food_totals.py --from 2026-12-09 --to 2026-12-15
```

Always pass the day, taken from the person's own date. The script prints
each day's four totals, how many lines were counted, the lines that have
no numbers yet, and whether estimates are included. `--json` gives the
same as JSON, and `--help` the rest. In a chat that cannot run it, say
so in a sentence, and give no total.

If a day they ask about has lines with no numbers yet, count those lines
first, commit, then run the script.

## Telling them

- **When you count something new**, give the calories in a few words and
  say it is your estimate: "Kept. Call that about 310 calories, by my
  estimate." That is the whole reply. The other three numbers are there
  when they ask. Do not list what you assumed, and do not invite them to
  correct you: they know they can.
- **When everything in it was already in their table**, say it is kept
  and give no numbers at all. Do not say what you took their word to
  mean.
- **When they ask for a total**, give the four numbers in one line. Say
  once, in a few words, if estimates are part of it. If some lines could
  not be counted, say so plainly.
- **No verdicts.** Not over, under, only, already, a lot, good, bad or
  well done. Do not compare one day with another unless asked. A number
  is a number.
- **Not unasked.** Counting is quiet work. Apart from the calories of
  something new, "Kept" is enough unless they ask.

## When this skill arrives

Lines from before stay as they are. Do not go back and count the past
unless the person asks for a total that needs it.

## What this skill leaves out on purpose

Daily targets and what is left of them, suggestions for what to eat,
fibre, sugar, salt, vitamins, alcohol units and water totals. If the
person asks for one, keep what they said, then follow `skill-finder`.

## Gotchas

- **Servings can be fractions.** Half a pot is `"servings": 0.5`.
- **A different product is a different food.** If the new yoghurt is not
  the old yoghurt, it gets its own file. Do not overwrite the old one.
- **Look before adding a food.** "Yoghurt", "the yoghurt pots" and "Greek
  yoghurt" may be one file already.
