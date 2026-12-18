---
name: yarn-crafts
description: "An interest template that keeps each of the person's yarn crafts as an interest of its own, knitting, crochet, weaving or spinning: the projects they are making, the patterns and the yarn they have, and what happens, a cast-on, a finished piece, a gift given. Use whenever they mention knitting, crochet, a pattern, yarn, a stitch, casting on or binding off, or ask what they are making, what yarn they have, or who a piece is for."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: interest
---

# Knitting, crochet and other yarn crafts

This is an interest template. Each craft the person has is an interest
of its own, with its own folder, `records/interests/<craft>/`, named
with a plain word for it in their words: `knitting`, `crochet`. Each is
kept the way `plain-text-records` describes, and the same way as the
others. A second craft needs nothing set up: the first time they mention
it, start its folder.

## What it is to them

`about.md`, one page in each craft's folder. When the folder is started
it holds only `template: yarn-crafts`, so that whoever reads the records
next knows this skill keeps it. The rest is the craft in the person's
words, and how deep they go with it (`depth`: a light one, a deep one,
or what they call it), written only when they say it and changed only
when they say something new. Nothing is made up to fill it.

Before starting a folder, check that the craft is not one they have
already, under another word. Something new is kept in the craft it most
plainly fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<craft>/projects/<id>.md`: a project, or a skein or
batch of yarn in their stash. Something the log needs to link to that is
not theirs gets a page with only its name, and is not counted among what
they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `kind` | `project` or `yarn`. |
| `pattern` | For a project: the pattern, in their words or as a link they give. |
| `state` | For a project: `open` until it is cast on, then `started`, `paused` or `done`. |
| `for` | For a project: a link to the person it is for, by `people`, when it is a gift. |
| `yarn` | For a project: links to the yarn it uses. |
| `got` | For yarn: when it came to them, and `until` when it was used up or given away. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<craft>/log/YYYY-MM.jsonl`, in the folder of the craft
it happened in.

```json
{"at": "2026-12-10", "what": "cast on the green scarf", "about": ["interests/knitting/projects/green-scarf"]}
{"at": "2026-12-16", "what": "bound off the scarf and gave it to Tomás", "about": ["interests/knitting/projects/green-scarf"], "with": ["personhood/people/tomas-hale"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A field that is not in the table above is kept on a line
only when they said it.

Yarn shared between crafts is kept once, in the craft they first mention
it with, and linked from the other. A gift is not mentioned to anyone,
or in anything shared, before it is given. A project paused for a year
is `paused` and is not brought up. Row counts and gauge are kept in the
body only when they say them.

## What it leaves out

This skill starts small on purpose. It leaves out row counters and
pattern charts, and sewing and other crafts. A further small skill can
add a pattern library for someone with many. No streaks, scores,
targets, totals or comparisons are kept or offered unless the person
asks for one.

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

- "What am I making?": the projects that are `started`, in every craft or the one they name.
- "What yarn do I have?": the pages of kind `yarn` with no `until`.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in a sentence, and invent nothing.
Answer in a sentence or a short list, in their words.

Commit under the craft's folder name, such as `knitting:`, with this
skill's `Skill:` line.
