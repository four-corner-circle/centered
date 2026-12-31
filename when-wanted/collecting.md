---
name: collecting
description: "An interest template that keeps each of the person's collections as an interest of its own: stamps, coins, cards, minerals, vintage tech or whatever they collect, each thing in it, what they are still after, and what happens, a find, a swap, a sale. Use whenever they mention collecting, adding to or trading from a collection, a find at a market or fair, or ask what they have, where something came from, or what they are still after."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
---

# Collecting

This is an interest template. The person may keep what they collect as
one interest or as several, each an interest of its own with its own
folder in `records/interests/`, named in their words: `stamps`, `coins`.
With no word of their own for it, the folder is `collecting`. Every
folder is kept the way `plain-text-records` describes, and all of them
the same way. Another one needs nothing set up: the first time they
mention it, start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only `template: collecting`, in its frontmatter, so that whoever reads
the records next knows this skill keeps it. The rest is that interest in
the person's words, and how deep they go with it (`depth`), only ever in
their own words. Both are written only when they say them, and changed
only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<folder>/items/<id>.md`: one thing in the collection,
or a set kept as one. Something the log needs to link to that is not
theirs gets a page with only its name, and is not counted among what
they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `got` | When it came to them, or `true` when they have it and gave no day, and `until` when it left, if it did. |
| `from` | Where it came from, in their words, or a link to a person, a shop or a place. |
| `wanted` | `true` for something they are still after. |
| `paid` | Only when they say what they paid, exactly as they say it. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in.

```json
{"at": "2026-12-13", "what": "found the last stamp for the jubilee set at the fair", "about": ["interests/stamps/items/jubilee-set"], "where": "the winter collectors' fair", "corners": ["recover"]}
{"at": "2026-12-15", "what": "swapped two doubles with Dee", "about": ["interests/coins/items/old-penny"], "with": ["personhood/people/deirdre-walsh"], "corners": ["recover"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A line also has the keys that `plain-text-records` gives
it, such as `corners`. Any other field that is not in the table above is
kept only when they said it.

What something is worth is never estimated, looked up or brought up
unless they ask, and what they paid is kept only as they said it.

## What it leaves out

This skill starts small on purpose. It leaves out valuations, grading,
albums and catalogue numbers. A small skill of their own can add them
for one collection when it needs them, as `skill-maker` describes. No
streaks, scores, targets, totals or comparisons are kept or offered
unless the person asks for one. For what is left out, keep what they
said, then follow `skill-finder`.

## The people and places in it

The people in it by `people` (`with`), a club, shop or museum by
`organizations`, a place by `locations` when it is installed. Nothing
about them is copied into this interest. Who and where are read from
those links.

## Its dates

Something coming up is a plan, kept by `plans` with `about` linking to
the interest, so it shows with everything else on their day. What
happened is already dated by `at`.

## Private, and only theirs

- **Private**: what they want kept quiet is marked as `plain-text-records`
  says for any sensitive record, on the page or the line it is about.
- **Only theirs**: whether a skill of their own for this is ever offered
  to Centered, which only the person says.

## When it grows

An interest can grow from something mentioned now and then into a
special interest they go deep on. Follow their lead, and never push it
either way.

- **One or several is theirs.** Asked whether they have to keep it all
  together, the answer is no, in a sentence: any part can be an interest
  of its own, now or whenever they like. Nothing is set up first.
- **Splitting.** When they say one is really two ("my coins are British
  and world"), start a folder for each, move the pages and log lines
  that belong there, and fix every link to them, in one commit. Copy a
  page to its new folder first: then
  `../plain-text-records/scripts/change_id.py merge OLD NEW` points its
  links there, and you delete the old page. What they gave no side for
  stays where it is. Nothing else is renamed.
- **Joining** is the same, the other way, when they say two are one.
- **Going deeper.** When the way they talk about one folder needs what
  this skill leaves out, a small skill of their own can be made for that
  folder, as `skill-maker` describes. The other folders stay with this
  skill.
- **Size is never a problem.** A thousand pages in one folder is fine.
  A count is said only when they ask for one.

## When they ask

Asked about one, answer from its folder; asked about the whole of it,
from all of its folders.

- "What's in my coin collection?": the items in that collection with `got` and no `until`.
- "What am I still after?": the items that are `wanted`, in every collection or the one they name.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

## Gotchas

- **Sets they build** are kept by `building-sets`, and **machines they
  repair or run** by `retro-computing`. A collection of either, kept to
  have, stays here; their word for it decides.
- **Things from a world they love**, kept for that love, can be kept by
  `fandoms` when they talk about the world more than the things.

If the skill named is not here, follow `skill-finder`.

Commit under the folder's name, such as `stamps:`, with this skill's
`Skill:` line.
