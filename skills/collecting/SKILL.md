---
name: collecting
description: "An interest template that keeps each of the person's collections as an interest of its own: stamps, coins, cards, minerals, vintage tech or whatever they collect, each thing in it, what they are still after, and what happens, a find, a swap, a sale. Use whenever they mention collecting, adding to or trading from a collection, a find at a market or fair, or ask what they have, where something came from, or what they are still after."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: interest
---

# Collecting

This is an interest template. Each collection the person has is an
interest of its own, with its own folder,
`records/interests/<collection>/`, named with a plain word for it in
their words: `stamps`, `coins`. Each is kept the way
`plain-text-records` describes, and the same way as the others. A second
collection needs nothing set up: the first time they mention it, start
its folder.

## What it is to them

`about.md`, one page in each collection's folder. When the folder is
started it holds only `template: collecting`, so that whoever reads the
records next knows this skill keeps it. The rest is the collection in
the person's words, and how deep they go with it (`depth`: a light one,
a deep one, or what they call it), written only when they say it and
changed only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that the collection is not one they have
already, under another word. Something new is kept in the collection it
most plainly fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<collection>/items/<id>.md`: one thing in the
collection, or a set kept as one. Something the log needs to link to
that is not theirs gets a page with only its name, and is not counted
among what they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `got` | When it came to them, and `until` when it left, if it did. |
| `from` | Where it came from, in their words, or a link to a person, a shop or a place. |
| `wanted` | `true` for something they are still after. |
| `paid` | Only when they say what they paid, exactly as they say it. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<collection>/log/YYYY-MM.jsonl`, in the folder of the
collection it happened in.

```json
{"at": "2026-12-13", "what": "found the last stamp for the jubilee set at the fair", "about": ["interests/stamps/items/jubilee-set"], "where": "the winter collectors' fair"}
{"at": "2026-12-15", "what": "swapped two doubles with Dee", "about": ["interests/coins/items/old-penny"], "with": ["personhood/people/deirdre-walsh"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A field that is not in the table above is kept on a line
only when they said it.

What something is worth is never estimated, looked up or brought up
unless they ask, and what they paid is kept only as they said it.
Grading, albums and catalogue numbers are for a small skill of the
person's own, made for one collection when it needs them, as
`docs/interests.md` describes.

## What it leaves out

This skill starts small on purpose. It leaves out valuations, catalogue
numbers and grading. A further small skill can add them for one
collection when someone wants them. No streaks, scores, targets, totals
or comparisons are kept or offered unless the person asks for one.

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
- **Only theirs**: whether this skill stays in their copy or may one day
  be offered to Centered, which only the person says.

## When they ask

- "What's in my coin collection?": the items in that collection with `got` and no `until`.
- "What am I still after?": the items that are `wanted`, in every collection or the one they name.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in a sentence, and invent nothing.
Answer in a sentence or a short list, in their words.

Commit under the collection's folder name, such as `stamps:`, with this
skill's `Skill:` line.
