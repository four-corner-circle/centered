---
name: board-games
description: "An interest template that keeps the person's board games, card games and tabletop games as one interest or several, such as card games and war games: the games they have or want, and what happens with them, a game night, a first play, a game lent or traded. Use whenever they mention a board game, card game or tabletop game, a game night, who won, or lending one out, or ask what they have, what they played lately, who has one of theirs, or what is coming up."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: interest
---

# Board games

This is an interest template. The person may keep board games as one
interest or as several, each an interest of its own with its own folder
in `records/interests/`, named in their words: `card-games`,
`war-games`. With no word of their own for it, the folder is
`board-games`. Every folder is kept the way `plain-text-records`
describes, and all of them the same way. Another one needs nothing set
up: the first time they mention it, start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only `template: board-games`, in its frontmatter, so that whoever reads
the records next knows this skill keeps it. The rest is that interest in
the person's words, and how deep they go with it (`depth`), only ever in
their own words. Both are written only when they say them, and changed
only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## The games

One page each in `<folder>/games/<id>.md`. A game they played that is
not theirs gets a page with only its name, so the log can link to it,
and is not counted among what they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `got`, `until` | When it came into the collection, or `true` when they have it and gave no day, and when it left, if it did. |
| `wanted` | `true` for a game they would like and do not have yet. |
| `players` | How many it suits, as they say it: "2 to 4", "best with 3". |
| `lent_to` | A link to the person who has it now, while it is lent out. |

The body holds the rest, only as they said it: what they like about it,
house rules, what is missing from the box. With nothing more said, it
holds nothing more.

## What happens with them

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in: a game night, a first play, a game
lent, back, given or traded.

```json
{"at": "2026-12-15", "what": "game night, won for the first time", "about": ["interests/board-games/games/harbour-lights"], "with": ["personhood/people/sam-pereira"], "where": "at Sam's", "corners": ["recover"]}
```

`at` is when it happened, as exactly as they said and no more. Who won
is kept only when they say it, in their words. No scores are worked out
or compared, and no tally of wins is kept or offered, unless they ask
for one.

When a game is lent, set `lent_to` on its page, keep a line, and follow
`open-threads` for getting it back. When it comes back, take `lent_to`
off, keep a line and close the thread. "Who has my copy of…?" is read
from `lent_to`.

## What it leaves out

This skill starts small on purpose. It leaves out the printed rules of a
game, who made it, and score sheets. For one of these, keep what they
said and follow `skill-finder`.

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
- **Only theirs**: whether a skill of their own for this is ever offered
  to Centered, which only the person says.

## When it grows

An interest can grow from something mentioned now and then into a
special interest they go deep on. Follow their lead, and never push it
either way.

- **One or several is theirs.** Asked whether they have to keep it all
  together, the answer is no, in a sentence: any part can be an interest
  of its own, now or whenever they like. Nothing is set up first.
- **Splitting.** When they say one is really two ("my card games are
  really their own thing"), start a folder for each, move the pages and
  log lines that belong there, and fix every link to them, in one
  commit. Copy a page to its new folder first: then
  `../plain-text-records/scripts/change_id.py merge OLD NEW` points its
  links there, and you delete the old page. What they gave no side for
  stays where it is. Nothing else is renamed.
- **Joining** is the same, the other way, when they say two are one.
- **Going deeper.** When the way they talk about one folder needs what
  this skill leaves out, a small skill of their own can be made for that
  folder, as `skill-maker` describes. The other folders stay with this
  skill.
- **Size is never a problem.** A thousand games in one folder is fine.
  A count is said only when they ask for one.

## When they ask

Asked about one, answer from its folder; asked about the whole of it,
from all of its folders.

- "What have I got?": the games with `got` and no `until`.
- "What did we play lately?": the latest lines in the log.
- "Who has my copy of…?": `lent_to` on its page.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

## Gotchas

- **A role-playing game**, its campaigns and characters, is kept by
  `tabletop-rpgs`.
- **A board game on a screen** is kept here when they call it a board
  game; a video game is kept by `video-games`.
- **Cards kept to have**, a collection rather than a deck they play,
  can be kept by `collecting`; their word for it decides.
- **A roll of the dice**, or the flip of a coin, is made by `dice`.

If the skill named is not here, follow `skill-finder`.

Commit under the folder's name, such as `card-games:`, with this
skill's `Skill:` line.
