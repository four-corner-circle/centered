---
name: fandoms
description: "An interest template that keeps each of the person's fandoms as an interest of its own: the stories, worlds and series they love, the characters and lore they care about, fan works they read or make, and what happens, a convention, a theory, a new chapter of their own. Use whenever they mention a fandom, a world or series they are into, a favourite character, fan fiction or fan art, cosplay, or a convention, or ask what they were working on or what is coming up."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: interest
---

# Fandoms

This is an interest template. The person may keep their fandoms as one
interest or as several, each an interest of its own with its own folder
in `records/interests/`, named in their words: `lantern-saga`,
`starship-crews`. With no word of their own for it, the folder is
`fandoms`. Every folder is kept the way `plain-text-records` describes,
and all of them the same way. Another one needs nothing set up: the
first time they mention it, start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only `template: fandoms`, in its frontmatter, so that whoever reads the
records next knows this skill keeps it. The rest is that interest in the
person's words, and how deep they go with it (`depth`), only ever in
their own words. Both are written only when they say them, and changed
only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<folder>/pages/<id>.md`: a character, a place, a
theory, or a fan work they made or love. Something the log needs to link
to that is not theirs gets a page with only its name, and is not counted
among what they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `kind` | `character`, `place`, `lore` or `work`, or their own word. |
| `mine` | For a work: `true` when they made it. |
| `state` | For a work of theirs: `open` until it is begun, then `started`, `waiting`, `paused` or `done`, and `retired` for one they say they are not going back to. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in.

```json
{"at": "2026-12-12", "what": "posted chapter 4 of my fic", "about": ["interests/lantern-saga/pages/my-fic"], "corners": ["craft"]}
{"at": "2026-12-14", "what": "finished the cosplay cloak with Maya's help", "with": ["personhood/people/maya-okafor"], "corners": ["craft", "recover"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A line also has the keys that `plain-text-records` gives
it, such as `corners`. Any other field that is not in the table above is
kept only when they said it.

`about.md` may also hold `since`, when they came to it, and
`favourites`, in their words, once they say them. Lore, theories and
headcanons are theirs, kept in their words, and never corrected. A fan
work's own text stays wherever they keep it. Watching a series is kept
by `television` and a film by `movies`; this keeps the love of the world
itself. A convention is a plan, kept by `plans`. Nothing about any
fandom, its creators or its other fans is judged.

## What it leaves out

This skill starts small on purpose. It leaves out reading lists and
wikis. A small skill of their own can add a tracker for a long fan work
of theirs. No streaks, scores, targets, totals or comparisons are kept
or offered unless the person asks for one. For what is left out, keep
what they said, then follow `skill-finder`.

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

- "What was I writing?": the latest lines about works that are `mine`,
  but for one that is `retired`.
- "Who's my favourite in it?": `favourites` on its `about.md`, only as they said.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

Commit under the folder's name, such as `lantern-saga:`, with this
skill's `Skill:` line.
