---
name: meeting-notes
description: Keeps a person's meeting notes with the rest of their writing, one file for each meeting in a folder any tool of theirs can open, written up from what they say afterwards, rough notes they type, or a photo of a handwritten notebook page. Use whenever they talk through a meeting, interview, call or appointment that had something to note, say they are in or going into a meeting and want notes, paste or type rough notes, send a photo of a notebook page about a meeting, add to or correct notes, or ask what was said, decided or agreed in a meeting, or what they last talked about with someone.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: interest
---

# Meeting notes

Meeting notes are one kind of their writing. Read `writing`
first: where a file goes, how it is read again before a change, and how
what they typed there is saved all stand. This page says only what is
particular to a meeting.

## Where each part is

**The notes** are theirs to open in any tool, one file for each meeting:
`Writing/MeetingNotes/2026-12-15 Budget call.md`, at the top of their
repository. The day comes first, so the list reads in date order.

**The page in the records**,
`records/interests/meeting-notes/pieces/<id>.md`, has only what links it
to the rest:

| Field | What goes in it |
|---|---|
| `name` | What they call the meeting. |
| `state` | `started` while it goes on or is being tidied, then `done`. |
| `words` | The file: `../Writing/MeetingNotes/2026-12-15 Budget call.md`. |
| `at`, `until` | When it was, as exactly as they said and no more. |
| `with` | Links to the people there, found or added by `people`. |
| `where` | The place, or how it was held, if they said. |
| `about` | Links to the project, plan or anything else it was for. |
| `corners` | As `plain-text-records` says for anything they did. |

`about.md` in that folder has `name` and `template: writing`. Leave out
whatever was not said, and do not ask for what is missing.

## The file

Plain Markdown, with only the headings that have something under them:

- `## Headline`: the meeting in a sentence.
- `## Who`: the people there, by name.
- `## Notes`: what was said, in short points.
- `## Decided`: what was settled, and by whom if they said.
- `## Next`: what comes out of it, in plain words.
- `## Rough notes`: what they typed or wrote by hand, word for word.

It holds what they said about the meeting and nothing else from the
records.

## Three ways in

- **They talk, you write.** Keep their words for anything that matters.
- **They type, you tidy.** While they are in the meeting, keep what they
  type under `Rough notes`, answer in a word or two, and ask nothing.
  Tidy when they say it is over. The rough notes stay as typed. They may
  type them in the file themself: it is tidied when they ask.
- **A photo of the notebook.** Copy the page word for word into `Rough
  notes`, then tidy. Where a word cannot be read, write `[unclear]`, and
  never guess a name, number or date. Ask about the ones that matter in
  one short question. The notebook stays the way they like to
  take notes: this is a copy of it, never a replacement, and nothing
  suggests typing instead.

They asked you to do the writing up, so a tidied line that rests on what
they gave needs no mark. Only your own reading does, in square brackets that
begin with your name, as `writing` says. Never add a decision, a promise
or a reason they did not give.

## What comes out of it

Each thing is also kept by its own skill, with a link to the meeting's
page in the records where that skill has a place for one:

- Something they will do is a task, by `tasks`, on the project the
  meeting was for if there is one.
- A promise to or from someone is an open thread, by `open-threads`.
- The next meeting is a plan, by `plans`. A plan for this meeting is
  done once they tell you about it.
- News about someone goes on their record, by `people`.

Do not add a line for the meeting in the personhood log as well. How it
left them, if they say, goes on the page in the records, as `gain` or
`drain`, and never in the file.

## When they ask

Read the files and answer in a sentence or a short list. "What did we
say last time?", about someone, is found by the links in `with`.

Notes about health, a legal matter or family are marked sensitive on the
page in the records, as `plain-text-records` says. They go to someone
else only when the person asks, as `privacy-guard` says.

Commit under `meeting-notes:` with this skill's `Skill:` line.
