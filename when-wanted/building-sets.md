---
name: building-sets
description: "An interest template that keeps the person's building sets and models as one interest or several, such as brick sets and model kits: the brick sets, kits and builds they have, want or have in progress, and what happens with them, a build started or finished, a missing piece, a set taken apart. Use whenever they mention a building set, construction bricks, a model kit or a build, or ask what they have, what is half built or what is missing."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: interest
---

# Building sets

This is an interest template. The person may keep building sets as one
interest or as several, each an interest of its own with its own folder
in `records/interests/`, named in their words: `brick-sets`,
`model-kits`. With no word of their own for it, the folder is
`building-sets`. Every folder is kept the way `plain-text-records`
describes, and all of them the same way. Another one needs nothing set
up: the first time they mention it, start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only `template: building-sets`, in its frontmatter, so that whoever
reads the records next knows this skill keeps it. The rest is that
interest in the person's words, and how deep they go with it (`depth`),
only ever in their own words. Both are written only when they say them,
and changed only when they say something new. Nothing is made up to fill
it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<folder>/sets/<id>.md`: a set, a kit or a build of
their own. Something the log needs to link to that is not theirs gets a
page with only its name, and is not counted among what they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `got` | When it came to them, or `true` when they have it and gave no day, and `until` when it left, if it did. |
| `state` | Where the build is, in the set words: `open` (not started), `started`, `waiting` (for a piece, or for someone), `paused`, `done`, `retired` (they say they are not going back to it). Their own words for these are kept as `plain-text-records` says. |
| `wanted` | `true` for one they would like. |
| `missing` | What is missing, in their words, while something is. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in.

```json
{"at": "2026-12-12", "what": "started the lighthouse, bags one to three", "about": ["interests/building-sets/sets/lighthouse"], "corners": ["craft"]}
{"at": "2026-12-14", "what": "finished the lighthouse with Tomás", "about": ["interests/building-sets/sets/lighthouse"], "with": ["personhood/people/tomas-hale"], "corners": ["craft", "recover"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A line also has the keys that `plain-text-records` gives
it, such as `corners`. Any other field that is not in the table above is
kept only when they said it.

A build put down is still `paused`, however many months it is left,
never late or abandoned, and is not brought up unless they ask. It is
`retired` only when they say they are not going back to it, and they are
never asked whether they have given up. A build of their own design is a
set like any other, with what they made it from in the body.

## What it leaves out

This skill starts small on purpose. It leaves out part numbers, piece
counts and what a set is worth. A small skill of their own can add an
inventory of loose parts, when they build their own designs. No streaks,
scores, targets, totals or comparisons are kept or offered unless the
person asks for one. For what is left out, keep what they said, then
follow `skill-finder`.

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

- "What's half built?": the sets that are `started`, `waiting` or `paused`.
- "What am I missing pieces for?": the sets with `missing`.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

## Gotchas

- **A collection of sets.** When they call their sets a collection and
  keep them to have rather than to build (boxed, sealed, complete runs),
  that folder can be kept by `collecting` instead; their word for it
  decides. A set they build stays here.
- **A model railway** is kept by `trains`, even when its buildings come
  from a kit.

If the skill named is not here, follow `skill-finder`.

Commit under the folder's name, such as `brick-sets:`, with this skill's
`Skill:` line.
