# An interest skill: the template

A new interest skill starts here, whether it is the person's own or one
Centered publishes: stamp collecting or competition robotics, the parts
are the same. Copy the shape below, rename what is in angle brackets,
and add only what is particular to this interest: the fields a stamp
has, or the fields a robot has. Leave out any part the interest does not
need yet; add it when it does.

Interests made this way have the same parts, so the same questions get
the same answers in all of them ("what's new in it?", "who do I know
through it?", "what's coming up?"), and records move easily between a
skill of the person's own and a published one of the same shape.

````markdown
---
name: <interest>-user
description: Keeps the person's <interest>, <the things in it>, and what happens with them, <a find, a practice, a trade>. Use whenever they mention <the things or what they do with them>, or ask what is new in it, who they know through it, or what is coming up.
metadata:
  version: "0.1.0"
  centered-type: user
---

# <Interest>

Everything is kept in `records/interests/<interest>/`, the way
`plain-text-records` describes.

## What it is to them

`about.md`, one page: the interest in the person's words, and how deep
they go with it (`depth`), only ever in their own words.
Written only when they say what it is to them, in their words, and
changed only when they say something new about it. Nothing is made up
to fill it.

## The things in it

One page each in `<things>/<id>.md`: a stamp, an album, a robot, a build.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `got`, `until` | When it came into the interest, and when it left, if it did. |
| <a field of its own> | <Only what this interest needs, as the person says it.> |

The body holds the rest, only as they said it. With nothing more said,
it holds nothing more.

## What happens in it

One line each in `log/YYYY-MM.jsonl`: a find, a trade, a practice, a
competition.

```json
{"at": "2026-12-15", "what": "<what happened>", "about": ["interests/<interest>/<things>/<id>"], "with": ["personhood/people/<id>"], "where": "<a link to a place, or the place in their words>"}
```

`at` is when it happened, as exactly as they said and no more.

## The people and places in it

A dealer, a club, a teammate, a venue: each is kept once, where it
belongs, and linked from here. A person by `people` (`with`), a club or
a shop by `organizations`, a place by `locations` when it is installed.
Nothing about them is copied into this interest. Who the person knows
through it is read from those links.

## Its dates

What is coming up (a fair, a match, a meeting) is a plan, kept by
`plans` with `about` linking to the interest, so it shows with
everything else on their day and on the timeline. What happened is
already dated by `at`.

## Private, and only theirs

Two separate things:

- **Private**: what they want kept quiet is marked as `plain-text-records`
  says for any sensitive record, on the page or the line it is about. A
  whole interest can be marked on `about.md`.
- **Only theirs**: whether this skill stays in their instance or may one day
  be offered to Centered, which only the person says. A skill of their
  own is never offered unless they ask.

## When they ask

- "What's new in it?": the latest lines in the log.
- "Who do I know through it?": the people linked from its lines and pages.
- "What's coming up?": the plans about it.

Answer in a sentence or a short list, in their words.

Commit under `<interest>:` with this skill's `Skill:` line.
````

A published interest made this way has the same parts, with its plain
name (no `-user`), `centered-type: interest`, and the license line every
published skill carries.

A published interest for things a person has or does, such as
collecting, crafts or trains, is written as an **interest template**:
one skill for one or any number of the person's interests of one kind,
each in a folder of its own named in their words, each folder's
`about.md` holding `template: <the skill>`, with the skill's own name
for the folder when they have no word of their own. `collecting` is the
example: stamps and coins are two interests to the person, kept the same
way. A small skill of the person's own for one of them (`stamps-user`)
is named for that folder and comes first there; the other folders stay
with the template. Some published interests, such as food, tasks and
plans, keep one folder of their own instead.
