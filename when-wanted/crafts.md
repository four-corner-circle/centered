---
name: crafts
description: "An interest template that keeps each of the person's crafts as an interest of its own, knitting, crochet, sewing, woodworking, pottery, painting or whatever they make: the projects, the materials and tools they have, and what happens, a start, a finished piece, a gift given. Use whenever they mention making something by hand, a project, a pattern or plan, materials or tools for a craft, or ask what they are making, what they have to make it with, or who a piece is for."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: interest
---

# Crafts

This is an interest template. The person may keep what they make as one
interest or as several, each an interest of its own with its own folder
in `records/interests/`, named in their words: `knitting`,
`woodworking`. With no word of their own for it, the folder is `crafts`.
Every folder is kept the way `plain-text-records` describes, and all of
them the same way. Another one needs nothing set up: the first time they
mention it, start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only `template: crafts`, in its frontmatter, so that whoever reads the
records next knows this skill keeps it. The rest is that interest in the
person's words, and how deep they go with it (`depth`), only ever in
their own words. Both are written only when they say them, and changed
only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<folder>/projects/<id>.md`: a project, or a material
or tool they have for it. Something the log needs to link to that is not
theirs gets a page with only its name, and is not counted among what
they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `kind` | `project`, `material` (yarn, timber, clay) or `tool`. |
| `pattern` | For a project: the pattern, plan or design, in their words or as a link they give. |
| `state` | For a project: `open` until it is begun, then `started`, `waiting`, `paused` or `done`, and `retired` for one they say they are not going back to. |
| `for` | For a project: a link to the person it is for, by `people`, when it is a gift. |
| `uses` | For a project: links to the materials and tools it uses. |
| `got` | For a material or tool: when it came to them, or `true` when they have it and gave no day, and `until` when it was used up, given away or let go. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in.

```json
{"at": "2026-12-10", "what": "cast on the green scarf", "about": ["interests/knitting/projects/green-scarf"], "corners": ["craft"]}
{"at": "2026-12-16", "what": "glued up the box and gave it to Tomás", "about": ["interests/woodworking/projects/oak-box"], "with": ["personhood/people/tomas-hale"], "corners": ["build"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A line also has the keys that `plain-text-records` gives
it, such as `corners`. Any other field that is not in the table above is
kept only when they said it.

A material or tool used in more than one craft is kept once, in the
craft they first mention it with, and linked from the others. A gift is
not mentioned to anyone, or in anything shared, before it is given. A
project paused for a year is `paused` and is not brought up.
Measurements, counts and settings are kept in the body only when they
say them. What they make is never judged, and never valued unless they
ask. Safety with a tool or a material is said once, briefly, only when
they ask how to do something risky, never as a lecture.

## What it leaves out

This skill starts small on purpose. It leaves out pattern charts,
cutting lists, counters and calculations. A small skill of their own can
add what one craft needs, such as a pattern library for knitting or a
firing log for pottery. No streaks, scores, targets, totals or
comparisons are kept or offered unless the person asks for one. For what
is left out, keep what they said, then follow `skill-finder`.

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

- "What am I making?": the projects that are `started` or `waiting`, in every craft or the one they name.
- "What have I got to make it with?": the materials and tools with `got` and no `until`.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

Commit under the folder's name, such as `knitting:`, with this skill's
`Skill:` line.
