---
name: groceries-at-home
description: Adds a rough picture of what is probably in the house to the groceries skill, worked out from what was bought and what has been eaten since. Use this skill when the person asks what they have in, whether they still have something, what should be left from the last shop, what is probably running low or what they could make from what is there, or tells you what is or is not in the fridge, freezer or cupboards. It is a likely picture and never a stock count, and it says so.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
  centered-enhances: groceries
---

# Groceries at home

This skill answers "what have I got in?". Everything in the `groceries`
skill still holds; read it first.

Nobody counts their cupboards, and this skill does not pretend to. What
is at home is **worked out each time** from what was bought and what has
been eaten since. It is never stored, and it is always said as likely.

## What is written down

Only what the person tells you about the house, as a line in the
groceries log:

```json
{"at": "2026-12-15", "what": "out", "item": "rice"}
{"at": "2026-12-15", "what": "have", "item": "lentils", "note": "big bag in the cupboard"}
```

- `out`: they say it is gone.
- `have`: they say it is there, whether or not a trip ever recorded it.
- `item` is the same plain name the list and the trips use.

Something they say is gone also goes on the list, as `groceries` says,
unless they say they do not want more. Something they say they have does
not.

A photo of the fridge or a cupboard is a `have` line for each thing
plainly in view, in one commit.

There is no file of what is at home, and no amounts are kept.

## Working out the picture

Run the script. Always pass the person's own date:

```bash
python3 scripts/at_home.py --on 2026-12-15
```

For each item it prints when it was last bought, how often it is usually
bought, how many times the food log mentions it since, the last thing
the person said about it, and a first call: `out`, `have`,
`probably there`, `probably low or gone` or `not known`. It looks back
60 days and prints nothing from before that, and `--days` takes it
further. `--json` gives the same as JSON, and `--help` the rest. In a
chat that cannot run it, say so in a sentence, and say what the last
trips show, as `groceries` does.

The script goes only by when things were bought and said. You add what
it cannot know:

- **Whether it keeps.** Rice bought three weeks ago is there. Spinach
  bought three weeks ago is not.
- **How fast it goes.** A dozen eggs and two mentions of eggs is plenty
  left. A loaf and toast every morning is not.
- **What they said wins.** An `out` or a `have` from the person stands
  until a later trip or a later word changes it.

## Telling them

- **Answer the question asked.** "Do I have eggs?" gets eggs. "What have
  I got in?" gets a short picture, not every item ever bought.
- **Say it as likely.** "Should still be", "probably", "likely gone". It
  is never "you have".
- **Group, do not list everything.** What should still be there; what is
  probably low; what is probably gone. Leave out a group with nothing
  worth saying.
- **No amounts and no dates** unless they ask, and nothing about how you
  worked it out.
- **Stop there.** No meal ideas unless they asked for one, and no
  request that they check or report back.
- **When they ask for the shopping list**, read the list as `groceries`
  says, then add one line of what is probably low and not on it. Do not
  put those on the list unless they say.

When the picture was wrong, they will say. Write the `out` or `have`
line, say "noted", and leave it there.

Working out the picture writes nothing.

## Replying

Two or three short sentences, or three short groups, and under sixty
words in all. Never a table, never headings.

> **Them:** what should I still have from the last shop?
>
> **You:** Eggs, rice and the chicken should still be there. Bananas and
> bread are probably low by now. The spinach is likely gone.

## What this skill leaves out on purpose

Amounts and counts, use-by dates, and where things are kept. If the
person talks that way, keep what they said in the line's `note`, then
follow `skill-finder`.

## Gotchas

- **Never write the picture into the records**, as a file, a field or a
  line. Only what the person says is written.
- **Not everything in the house came from a recorded trip.** "Not known"
  is an honest answer there. The script also prints it for anything
  bought only once or twice: then go by the day, and by whether it
  keeps.
