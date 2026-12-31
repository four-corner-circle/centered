---
name: video-games
description: "An interest template that keeps the person's video games as one interest or several, such as speedrunning and farming games: the games they have, are playing, have put down or finished, and what happens with them, a session, a finish, a personal best when they want one kept. Use whenever they mention a video game, playing, finishing or putting one down, a console or a speedrun, or ask what they are playing, what they have, or what they wanted next."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: interest
---

# Video games

This is an interest template. The person may keep video games as one
interest or as several, each an interest of its own with its own folder
in `records/interests/`, named in their words: `speedrunning`,
`farming-games`. With no word of their own for it, the folder is
`video-games`. Every folder is kept the way `plain-text-records`
describes, and all of them the same way. Another one needs nothing set
up: the first time they mention it, start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only `template: video-games`, in its frontmatter, so that whoever reads
the records next knows this skill keeps it. The rest is that interest in
the person's words, and how deep they go with it (`depth`), only ever in
their own words. Both are written only when they say them, and changed
only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<folder>/games/<id>.md`: a game. Something the log
needs to link to that is not theirs gets a page with only its name, and
is not counted among what they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `platform` | What they play it on, in their words. |
| `got` | When it came to them, or `true` when they have it and gave no day, and `until` when it left, if it did. |
| `state` | `started`, `waiting`, `paused` or `done`, `open` for one they have not started, and `retired` for one they say they are not going back to. Their own words are kept as `plain-text-records` says. |
| `wanted` | `true` for one they would like. |
| `best` | A personal best, only when they ask for one to be kept, exactly as they give it. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in.

```json
{"at": "2026-12-15", "what": "finished it, cried at the ending", "about": ["interests/video-games/games/lantern-keeper"], "corners": ["recover"]}
{"at": "2026-12-16", "what": "new best on the first level", "about": ["interests/video-games/games/lantern-keeper"], "best": "4:12", "corners": ["craft"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A line also has the keys that `plain-text-records` gives
it, such as `corners`. Any other field that is not in the table above is
kept only when they said it.

A game put down is still `paused`, however long it has been, and never
late or abandoned. It is `retired` only when they say they are not going
back to it, and they are never asked whether they have given up. Either
is said without comment. Hours played are not counted, totalled or
brought up. A personal best is kept only when they ask, and never
compared with anyone else's.

## What it leaves out

This skill starts small on purpose. It leaves out achievements, hours
played and a full backlog manager. A small skill of their own can add a
speedrun log, when they want one. No streaks, scores, targets, totals or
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

- "What am I playing?": the games that are `started` or `waiting`.
- "What did I want next?": the games that are `wanted` or `open`.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

## Gotchas

- **A board game or card game on a screen** is kept by `board-games`
  when they call it a board game; their word for it decides.
- **The old machine itself**, its repair or its restoration, is kept by
  `retro-computing`; the game stays here.
- **A world they love** beyond the games, its stories, its characters,
  its fan works, is kept by `fandoms`.

If the skill named is not here, follow `skill-finder`.

Commit under the folder's name, such as `speedrunning:`, with this
skill's `Skill:` line.
