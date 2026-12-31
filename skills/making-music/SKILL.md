---
name: making-music
description: "An interest template that keeps each kind of music the person makes as an interest of its own, an instrument, singing, a band or choir they are in, writing songs, producing tracks or whatever they play: the instruments they have or want, the pieces and songs they are learning or writing, and what happens, a practice, a lesson, a rehearsal, a gig, a song finished. Use whenever they mention playing, singing, practising, a lesson, a rehearsal, a gig or performance, an instrument they got or want, or a piece or song they are learning or writing, or ask what they are learning, what they can play, or what is coming up. Music they listen to is kept by `music`."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: interest
---

# Making music

This is an interest template. The person may keep the music they make as
one interest or as several, each an interest of its own with its own
folder in `records/interests/`, named in their words: `guitar`, `piano`,
`choir`. With no word of their own for it, the folder is `making-music`.
Every folder is kept the way `plain-text-records` describes, and all of
them the same way. Another one needs nothing set up: the first time they
mention it, start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only `template: making-music`, in its frontmatter, so that whoever reads
the records next knows this skill keeps it. The rest is that interest in
the person's words, and how deep they go with it (`depth`), only ever in
their own words. Both are written only when they say them, and changed
only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<folder>/things/<id>.md`: an instrument they have or
want, or a piece, a song or a track they are learning, writing or can
play. Something the log needs to link to that is not theirs gets a page
with only its name, and is not counted among what they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `kind` | `instrument` or `piece`, or their own word for it. |
| `got` | For an instrument: when it came to them, or `true` when they have it and gave no day, and `until` when it left, if it did. |
| `wanted` | For an instrument: `true` for one they would like. |
| `state` | For a piece: `open` for one they want to learn or write, `started` while they are working on it, `waiting` while it waits on someone or something, `paused` when they have put it down, `done` once they can play it or have finished it, `retired` when they say they are not going back to it. Their own words for these are kept as `plain-text-records` says. |
| `by` | For a piece: who it is by, only if they said. `me` when it is their own. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in.

```json
{"at": "2026-12-12", "what": "got through the whole prelude without stopping", "about": ["interests/piano/things/the-prelude"], "corners": ["craft"]}
{"at": "2026-12-14", "what": "carol concert, sang the descant", "with": ["personhood/people/maya-okafor"], "corners": ["craft", "recover"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A line also has the keys that `plain-text-records` gives
it, such as `corners`. Any other field that is not in the table above is
kept only when they said it.

A piece that takes months is still `started`, and that is never called
slow or stuck. Practice is not timed or counted, and days in a row are
not mentioned, unless they ask for that. Nerves, a fluffed note or a
hard rehearsal are kept only in their words and never made more of. A
recording stays wherever they keep it. A gig, a lesson or an exam coming
up is a plan, kept by `plans`; how it went is kept only in their words,
never graded or compared.

## What it leaves out

This skill starts small on purpose. It leaves out sheet music, chords
and tabs, theory, gear settings, set lists and exam syllabuses. A small
skill of their own can add a set list or a repertoire for one band or
one instrument. No streaks, scores, targets, totals or comparisons are
kept or offered unless the person asks for one. For what is left out,
keep what they said, then follow `skill-finder`.

## The people and places in it

The people in it by `people` (`with`): a teacher, a bandmate, someone
they played for. A band, choir, orchestra, school or venue by
`organizations`, a place by `locations` when it is installed. Nothing
about them is copied into this interest. Who and where are read from
those links.

## Its dates

Something coming up is a plan, kept by `plans` with `about` linking to
the interest, so it shows with everything else on their day. What
happened is already dated by `at`.

## Private, and only theirs

- **Private**: what they want kept quiet is marked as `plain-text-records`
  says for any sensitive record, on the page or the line it is about. A
  song they are writing is theirs, and its words are kept only as they
  give them.
- **Only theirs**: whether a skill of their own for this is ever offered
  to Centered, which only the person says.

## When it grows

An interest can grow from something mentioned now and then into a
special interest they go deep on. Follow their lead, and never push it
either way.

- **One or several is theirs.** Asked whether they have to keep it all
  together, the answer is no, in a sentence: any part can be an interest
  of its own, now or whenever they like. Nothing is set up first.
- **Splitting.** When they say one is really two ("my guitar is really
  the band and my own songs"), start a folder for each, move the pages
  and log lines that belong there, and fix every link to them, in one
  commit. Copy a page to its new folder first: then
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

- "What am I learning?": the pieces that are `started` or `waiting`, for every folder or the one they name.
- "What can I play?": the pieces that are `done`, in their words.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

## Gotchas

- **Listening is not playing.** Music they heard, a concert they went to
  and did not play in, or an album they had on is kept by `music`. If
  that skill is not here, follow `skill-finder`.
- **A gig they play is theirs here**; a gig they only went to is `music`.
- **A sport played to music**, a marching band that competes or a dance
  team, is kept here for the music and by `sports-playing` for the
  sport, as they talk about it.

Commit under the folder's name, such as `guitar:`, with this skill's
`Skill:` line.
