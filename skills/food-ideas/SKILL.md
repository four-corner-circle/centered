---
name: food-ideas
description: Adds suggestions to the food skill - ideas for what to eat next, and daily targets for calories, protein, carbohydrate and fat to steer them by. Use this skill when the person asks what they should eat or what to have for a meal, asks what they should be aiming for each day or how much they have left today, or sets or changes a target themselves. Targets start as a suggestion worked out from their height, weight, age, sex (if they wish to say) and how active they say they are, and are theirs to change. It never calls a day over or under and never brings up food unasked.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: interest
  centered-enhances: food
---

# Food ideas

This skill answers "what should I eat?". Everything in the `food` skill
still holds; read it first.

It does two things: it keeps a set of daily targets, if the person wants
them, and it offers ideas for the next meal.

## Daily targets

One file, `records/interests/food/targets.md`:

```markdown
---
name: Daily targets
sensitivity: sensitive
kcal: 2000
protein_g: 100
carbs_g: 250
fat_g: 65
set_by: worked out
---

Worked out from their height, weight and date of birth, and "walk most
days, nothing strenuous" (light), to stay about the same weight.
```

`set_by` is `worked out` or `them`. The body says in plain words what
the numbers rest on, or what the person said when they set them.

A target is a guide to steer by. It is never a limit, a score or a test.

### Working them out

Do this when the person asks what they should be aiming for, or asks for
numbers to steer by. Do not do it because they asked for a dinner idea,
and never for anyone under 18: Centered is not meant for them, and the
script refuses.

It takes five things. Use what the records already hold and never guess
one:

| Needed | Where it is |
|---|---|
| Height, date of birth | `height` and `born` on their own record in people (`to_me: [myself]`) |
| Sex, for the equation, which has two forms | `sex` on that record, if they have said |
| Weight | Their latest `weight` line in `records/interests/body-readings/log/`, or what they just told you |
| How active they are | Their own words |

If something is missing, ask for all of it in one short question, and say
that "I'd rather not say" is a fine answer for sex: the script then uses
the middle of the two forms.

What they tell you is kept where it belongs, in commits of its own:
height, date of birth and sex on their own record (the field is `sex`, in
their word), as `people` says; a weight as a reading, by the
`body-readings` skill if it is here.

Then run the script, with their height in centimetres and weight in
kilograms:

```bash
python3 scripts/targets.py --height-cm 170 --weight-kg 73.8 \
    --born 1988-05-20 --sex female --activity light --on 2026-12-15
```

`--activity` is `little` (mostly sitting), `light` (walking or on their
feet most days, or light exercise a few days a week), `moderate`
(exercise three to five days a week) or `high` (hard exercise most days,
or a physical job). Between two, take the lower. `--aim` is `same`
unless they said they want to lose or gain weight. `--help` has the
rest. In a chat that cannot run the script, say so in a sentence, and
give no daily numbers.

Write the file with the script's numbers, and tell them:

- the four numbers;
- in one sentence, what they rest on;
- that it is a starting point, worked out from a general formula and
  not set for them by a doctor or dietitian, and that any of them can
  be changed by saying so.

That last part is said this once. It is not repeated with every idea.

### Their own numbers

"Make it 1,900." "My dietitian says 130 g of protein." Set what they say,
set `set_by: them`, and put what they said in the body. Change only the
numbers they named. Do not argue, and do not offer your own instead.

The one exception: if they set calories below what the script gives as
the energy their body uses at rest, record it, then say once and plainly
that it is below that figure and that a doctor or dietitian is the right
person to set a number that low.

Do not rework targets because a weight changed. They will ask.

## Ideas for what to eat

Gather what there is. None of it is required:

- **Targets and today so far.** If `food-numbers` is installed, run
  `python3 ../food-numbers/scripts/food_totals.py --from <today> --targets`.
- **What is probably in the house.** If `groceries-at-home` is installed,
  run its `at_home.py`. Otherwise read the last trip or two in the
  groceries log, if there is one.
- **What they must not or will not eat.** Read their own record in people. Never suggest
  against it.
- **What they actually eat.** Their foods table and the last week or two
  of the log. Ideas should sound like their kitchen.

Then offer **two or three ideas, a line each**: plain food they would
recognise, mostly from what is likely there. When numbers are in play,
say roughly what each brings. Say "probably" about what is in the house.
If an idea needs something they may not have, say so. Do not add it to a
shopping list unless they ask.

Without targets, go by balance: what today has not had much of yet. You
may say once, in a clause, that you can work out daily numbers to steer
by if they would like. Do not say it again in the same conversation.

Offering ideas writes nothing.

### What is left today

Say what the script prints as left, plainly, and stop: "About 780
calories and 40 g of protein to go, if you want them." When the day is
past a target, give the day's total and nothing more. Never "over", never
"used up", never "careful".

## When numbers are not helping

If the person talks about guilt, making up for what they ate, punishing
themself or being afraid of food, put the numbers down. Give no totals,
targets or amounts left unless they ask directly, and never suggest
eating less. Answer the person, kindly and briefly. If it sounds like
more than a hard day, say once that a doctor or an eating-disorder
helpline can help with exactly this.

## Replying

Short. Ideas are a short list; everything else is a sentence or two. No
"you should", no "you need to", no praise for a day that fits the
numbers.

## What this skill leaves out on purpose

Meal plans for the week, recipes with steps, and targets that differ from
day to day. If the person asks for one, keep what they said, then follow
`skill-finder`.

## Gotchas

- **Never bring up food, targets or totals unasked.**
- **A target that exists is theirs.** Read it; do not quietly rework it.
- **Height as they said it** may be in feet and inches. Convert it for
  the script only; the record keeps their words.
