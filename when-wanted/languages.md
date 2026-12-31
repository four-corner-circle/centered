---
name: languages
description: "An interest template that keeps the person's languages as one interest or several, such as portuguese and my conlang: the ones they are learning, speak or are inventing, and what happens with them, a practice, a word they love, a conversation, a rule of a language of their own. Use whenever they mention learning or practising a language, a word or phrase they picked up, a conversation in another language, or a constructed language they are making, or ask what they have learned or how a language of theirs works."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
---

# Languages

This is an interest template. The person may keep languages as one
interest or as several, each an interest of its own with its own folder
in `records/interests/`, named in their words: `portuguese`,
`my-conlang`. With no word of their own for it, the folder is
`languages`. Every folder is kept the way `plain-text-records`
describes, and all of them the same way. Another one needs nothing set
up: the first time they mention it, start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only `template: languages`, in its frontmatter, so that whoever reads
the records next knows this skill keeps it. The rest is that interest in
the person's words, and how deep they go with it (`depth`), only ever in
their own words. Both are written only when they say them, and changed
only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page each in `<folder>/languages/<id>.md`: a language, natural or
invented. Something the log needs to link to that is not theirs gets a
page with only its name, and is not counted among what they have.

| Field | What goes in it |
|---|---|
| `name` | What the person calls it. |
| `invented` | `true` for a language they are making. |
| `level` | How they describe where they are with it, in their words. Never a score or a test grade unless they give one. |

Leave out any field they gave nothing for. The body holds the rest, only
as they said it. With nothing more said, it holds nothing more. Nothing
is looked up and added: no facts, numbers, prices or history the person
did not give.

## What happens

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in.

```json
{"at": "2026-12-14", "what": "ordered coffee in Portuguese without switching to English", "about": ["interests/languages/languages/portuguese"], "corners": ["craft"]}
{"at": "2026-12-15", "what": "new word: saudade, and what it means to me", "about": ["interests/languages/languages/portuguese"], "word": "saudade", "corners": ["craft"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A line also has the keys that `plain-text-records` gives
it, such as `corners`. Any other field that is not in the table above is
kept only when they said it.

Words and phrases they want kept go on the log as lines of their own
(`word`), with what it means to them. For a language they are inventing,
its sounds, grammar and words live on its page and in pages beside it,
as they build them. Practice is not counted in days in a row unless they
ask for that, and a week away is never mentioned.

## What it leaves out

This skill starts small on purpose. It leaves out drills, flashcards and
spaced repetition, which apps and the assistant's own tools do well. A
small skill of their own can add a dictionary for an invented language.
No streaks, scores, targets, totals or comparisons are kept or offered
unless the person asks for one. For what is left out, keep what they
said, then follow `skill-finder`.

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

- "What words have I learned?": the lines with `word`.
- "How does my language do plurals?": its page, and nothing invented to fill a gap.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

Commit under the folder's name, such as `portuguese:`, with this skill's
`Skill:` line.
