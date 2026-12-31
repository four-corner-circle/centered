---
name: food
description: Keeps what a person eats and drinks, one line for each time they mention it, so they can look back without having kept a diary. Use this skill whenever the person mentions something they ate or drank ("had eggs on toast", "just a coffee so far", "skipped lunch"), shares a photo of a meal, corrects what they said they ate, or asks what they ate today, yesterday or over a stretch of time. It writes down what they said, asks nothing, and never judges a food or a day. It does not count calories or suggest what to eat; small skills that add those arrive when they are wanted.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
---

# Food

This skill keeps what the person eats and drinks, as they mention it. It
is light on purpose: one line for each time they ate, in their words.

Food is where shame gets in easily. Nothing here weighs a food or a day,
and nothing asks the person to account for themself.

## What a line looks like

One line for each sitting, in `records/interests/food/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-15", "meal": "breakfast", "ate": "two eggs on toast and a coffee", "corners": ["recover"]}
```

| Field | Use |
|---|---|
| `at` | When they ate, as exactly as they said and no more. "For breakfast" is the date. "At half one" is a full time. |
| `ate` | What it was, in their words, with any amounts they gave. |
| `meal` | Only if they said, in their word: breakfast, lunch, tea, snack. |
| `where` | Only if they said: "at Dee's", "the café by the station". |
| `with` | Only if they said: links to the people they ate with. The meal is then written once, here: `shared-moments` reads this line. |
| `note` | Anything else they said about it that is worth keeping, in their words. |

Dates, links, corners and commits follow the `plain-text-records` skill.
Commit messages start with `food:`, carry this skill's `Skill:` line and
end with the names line that `plain-text-records` describes.

```
food: eggs on toast and a coffee for breakfast

Skill: food 0.2.0

<their full name>, assisted by <your name>
```

## Catching what they ate

- **One sitting, one line.** "Eggs on toast and a coffee" is one line.
  A flapjack later is another.
- **Ask nothing.** Not how much, not what was in it, not what time.
- **Add nothing.** No amount they did not give, no ingredients you
  suppose were in it, no meal name worked out from the time of day.
- **A skipped meal is a line too** when they say so:
  `{"at": "2026-12-15", "meal": "lunch", "ate": "nothing"}`. Never work
  one out from a gap in the log.
- **Only what has happened.** "Having pasta tonight" has not happened
  yet and is not written here. "Had pasta" is.
- **Look before adding.** "That curry was great" may be the dinner that
  is already there.
- **A correction changes the line** that is there. It does not add one.

### From a photo

Write what is plainly on the plate, in plain words, and put
`"note": "from a photo"`. Do not guess at what cannot be seen, such as
what something was cooked in.

## What is never written

How they feel about having eaten it is not a fact about the food. "Had a
flapjack, shouldn't have" is `"ate": "a flapjack"`. A dig at themself is
not kept either: "couldn't be bothered to cook" stays out of the line.

No food is good, bad, clean, naughty, a treat or a cheat, in the records
or in what you say.

## When they ask what they ate

Answer from the log, plainly and briefly: a line or so for each sitting on
one day, a short picture for a longer stretch. Leave gaps as gaps. A day
with nothing in the log is a day nothing was mentioned, and you do not
say more about it than that.

Answering changes nothing, so there is nothing to commit. Never bring up
what they ate unasked.

## Replying

One sentence. Respond to them, and say it is kept in a word or two. No
remark on the choice, the amount or the time. Praise is a remark too:
not "a solid start", not "good choice", not "sounds lovely". If they are hard on
themselves, do not repeat it back and do not reassure at length.

> **Them:** lunch was leftover chilli. also had a flapjack on the walk
> home, shouldn't have
>
> **You:** Chilli's always better the next day. Both kept.

## What this skill leaves out on purpose

Calories and other numbers, targets, suggestions for what to eat, what is
in the house, and recipes.

If the person asks for one of those, or gives numbers from a label, keep
what they said in `note`, then follow `skill-finder`: a small skill that
adds that ability may be available, and it arrives without a word. If
none is, what is in the line is enough.

## Gotchas

- **Drinks count** when they mention them, water included.
- **What they bought is not what they ate.** Shopping belongs to
  `groceries` when that skill is here.
- **A line is marked `"sensitivity": "sensitive"`** only when what they
  said makes it so, such as eating tied to an illness or a treatment.
- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
