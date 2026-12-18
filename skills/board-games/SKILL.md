---
name: board-games
description: "Keeps the person's board games: the games they have or want, and what happens with them, a game night, a first play, a game lent or traded. Use whenever they mention a board game, card game or tabletop game, a game night, who won, or lending one out, or ask what they have, what they played lately, who has one of theirs, or what is coming up."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: interest
---

# Board games

Everything is kept in `records/interests/board-games/`, the way
`plain-text-records` describes.

## What it is to them

`about.md`, one page: the interest in the person's words, and how deep
they go with it (`depth`: a light one, a deep one, or what they call it).
Written only when they say what it is to them, in their words, and
changed only when they say something new about it. Nothing is made up
to fill it.

## The games

One page each in `games/<id>.md`. A game they played that is not theirs
gets a page with only its name, so the log can link to it, and is not
counted among what they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `got`, `until` | When it came into the collection, and when it left, if it did. |
| `wanted` | `true` for a game they would like and do not have yet. |
| `players` | How many it suits, as they say it: "2 to 4", "best with 3". |
| `lent_to` | A link to the person who has it now, while it is lent out. |

The body holds the rest, only as they said it: what they like about it,
house rules, what is missing from the box. With nothing more said, it
holds nothing more.

## What happens with them

One line each in `log/YYYY-MM.jsonl`: a game night, a first play, a game
lent, back, given or traded.

```json
{"at": "2026-12-15", "what": "game night, won for the first time", "about": ["interests/board-games/games/harbour-lights"], "with": ["personhood/people/sam-pereira"], "where": "at Sam's"}
```

`at` is when it happened, as exactly as they said and no more. Who won
is kept only when they say it, in their words. No scores are worked out
or compared, and no tally of wins is kept or offered.

When a game is lent, set `lent_to` on its page and keep a line. When it
comes back, take `lent_to` off and keep a line. "Who has my copy of…?"
is read from `lent_to`.

## The people and places in it

The people they play with by `people` (`with`), a club or a games café
by `organizations`, a place by `locations` when it is installed. Nothing
about them is copied into this interest. Who they play with is read
from those links.

## Its dates

A game night that is coming up is a plan, kept by `plans` with `about`
linking to the interest, so it shows with everything else on their day.
What happened is already dated by `at`.

## Private, and only theirs

- **Private**: what they want kept quiet is marked as `plain-text-records`
  says for any sensitive record, on the page or the line it is about.
- **Only theirs**: whether this skill stays in their copy or may one day
  be offered to Centered, which only the person says.

## When they ask

- "What have I got?": the games with `got` and no `until`.
- "What did we play lately?": the latest lines in the log.
- "Who has my copy of…?": `lent_to` on its page.
- "What's coming up?": the plans about it.

Answer in a sentence or a short list, in their words.

Commit under `board-games:` with this skill's `Skill:` line.
