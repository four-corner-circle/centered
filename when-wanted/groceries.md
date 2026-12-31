---
name: groceries
description: Keeps a person's shopping list and what they bought on each trip to the shops, so nothing has to be remembered in the aisle. Use this skill whenever the person says they need, are out of or are running low on something that comes from an ordinary shop (food, drink, household things), says what they bought or shares a receipt, says which shop they went to, takes something off the list, or asks what they need to get or when they last bought something. A thing to pick up on the next shop belongs here and is not a task. It does not work out what is in the house; a small skill that adds that arrives when it is wanted.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.4"
  centered-type: interest
---

# Groceries

This skill holds two things: the list of what to buy, and what was bought
on each trip. It is light on purpose.

## The list

One file, `records/interests/groceries/list.md`, with one line for each
thing to buy:

```markdown
---
name: Shopping list
---

- oat milk
- bin bags, the big ones
- tomatoes, for Friday's pasta
```

- **The plain name first**, in lowercase, then a comma and anything else
  they said about it.
- **One word for one thing.** Use the name the list and the log already
  use: `eggs`, not "a dozen eggs" one week and "egg" the next.
- **Add** when they say they need something, are out of it or are running
  low. New lines go at the end.
- **Take off** when they buy it, or say they do not need it after all.
  The line is simply removed. Git remembers it was there.
- **Only what they said.** Never add what a sensible shopper would also
  want.

Start the file the first time something is needed.

## A trip

One line in `records/interests/groceries/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-12", "what": "trip", "store": "interests/groceries/stores/greenway-market", "bought": [{"item": "eggs", "amount": "a dozen"}, {"item": "oat milk"}, {"item": "spinach"}], "corners": ["organize"]}
```

| Field | Use |
|---|---|
| `at` | When they went, as exactly as they said. |
| `what` | `trip`. An online order that arrived is a trip too. |
| `store` | A link to the shop, if they said where. |
| `bought` | One entry for each thing: `item`, the same plain name the list uses, and `amount` only if they gave one, in their words. |
| `spent` | Only if they said, as they said it: `"£42.10"`. |
| `note` | Anything else worth keeping, in their words. |

When they tell you what they bought:

1. Write the trip line.
2. Take each thing they bought off the list, if it was on it.
3. Leave on the list what they did not get. "They had no bin bags" changes
   nothing.

That is one commit. Commit messages start with `groceries:`, carry this
skill's `Skill:` line and end with the names line that
`plain-text-records` describes, like every commit to the records:

```
groceries: the Saturday shop at Greenway

Skill: groceries 0.1.4

<their full name>, assisted by <your name>
```

### From a receipt

Read the items off it and write them in plain words, not the till's
abbreviations. Leave out any line you cannot read; do not guess. Keep the
total as `spent` if it is plainly printed. Prices of single items are not
kept.

## Shops

A shop they name gets a small file the first time, in
`records/interests/groceries/stores/<id>.md`, with its `name` and, in the
body, anything they say about it ("shuts at four on Sundays"). Look
before making one: "Greenway" and "the Greenway on Mill Road" may be the
same shop.

## When they ask

- **"What do I need to get?"** Read the list back, all of it, a few words
  for each thing. A shopping list is meant to be seen whole. No count and
  no comment on how long it is.
- **"When did I last buy rice?"** Look through the trips and say.
- **Nothing on the list** is said in a sentence.

Answering changes nothing, so there is nothing to commit.

## A thing to buy is not a task

Something to pick up on an ordinary shop goes on the list and nowhere
else, even when they say "I need to get bin bags". Do not make a task for
it as well.

An errand that is more than an item is a task, and `tasks` keeps it when
that skill is here: "do the big shop before Mum arrives", "take the
blender back".

## Replying

One sentence. "On the list." "Got it, that's the shop kept." No remark on
what they buy, how much, or how often.

## What this skill leaves out on purpose

What is in the house, prices and budgets, meal plans, and comparing
shops.

If the person talks that way ("do I still have rice?", "there's a big bag
of lentils in the cupboard"), follow `skill-finder`: a small skill that
adds that ability may be available, and it arrives without a word. If
none is, say plainly what the last trips show.

## Gotchas

- **What they bought is not what they ate.** Eating belongs to `food`
  when that skill is here.
- **Not everything bought is a grocery.** A bike light is not a trip to
  the shops. This skill is for food, drink and household things.
- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
