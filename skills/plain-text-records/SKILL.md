---
name: plain-text-records
description: How Centered keeps a person's records - where they live, how they are shaped, and how every change is committed to git. Use this skill whenever anything about the person or their world is about to be written down, changed, corrected or removed in their Centered copy, and whenever they ask when something happened, what changed, or for a look back over time, even if they never mention files, records or git. Other skills rely on it for the shared rules, so read it before writing a record for any of them.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: core
---

# Plain-text records

A person's Centered copy is a private git repository. Everything it knows
about them is plain text under `records/`, and the git history is part of
the record: it is how Centered later answers "when did I…?" and "what
changed?". So there are two jobs here: shape each record well, and commit
every change.

## Before writing anything

Check that `manifest.json` exists at the top of the repository. It marks a
set-up personal copy.

If it is missing, this is not a personal copy. It may be the public
reference or a fork of it, and private records must never land there. Do
not write the record.

Tell the person in two or three calm sentences: this copy of Centered has
not been set up yet, so what they said is not saved. Then give them the
text you would have recorded, so nothing is lost. Leave out file names and
the reasoning above unless they ask why.

## Keep it light for the person

Centered exists so that keeping track is never work. The person talks; the
records are your job, and mostly invisible.

- **Acknowledge in a line.** Say what you noted, in their words. Do not
  read the record back, and do not mention files, fields, commits or git
  unless they ask.
- **Do not ask for what is missing.** A record with gaps is a good record;
  the rest arrives when it comes up. Do not point out what you do not
  have, and do not end with "tell me X and I'll add it". Each of those is a
  small task handed back to someone who came here to put things down.
- **Ask only when you cannot record it correctly otherwise**, for example
  when you cannot tell which of two things they mean. Then ask one short
  question.

## Where records live

```
records/
└── <collection>/            one kind of thing: people, plants, books
    ├── <id>.md              one file per thing
    └── log/
        └── YYYY-MM.jsonl    what happened, one line each, by month
```

A collection is named with a plain lowercase plural word. The skill that
looks after a kind of thing decides its collection and fields, so follow
that skill when there is one. When there is none, look at what is already
in `records/` and follow the pattern you find. Start a new collection only
when nothing existing fits.

Records sit outside `skills/` on purpose: removing a skill never removes
what it recorded.

## Two shapes

**A thing** is something the person will refer to again by name: a person,
a plant, a book, a place. It gets one Markdown file. Facts that are looked
up or compared go in YAML frontmatter; everything else goes in the body, in
the person's own words.

```markdown
---
name: Monstera
also_called: [Monty]
got: "2026-08-30"
from: Green Thumb nursery
---

# Monstera

Likes the east window. Sulks if moved.
```

**A happening** is something done, felt, noticed or measured at a point in
time. It gets one line in that month's log.

```json
{"at": "2026-12-15T08:10:00-05:00", "what": "watered", "about": ["plants/monstera"]}
```

Every line has `at`: when it happened, as exactly as the person said and
no more. "At 8:10" is a full timestamp. "This morning" or "on Saturday" is
just the date, `"2026-12-15"`. Never make up a time to fill the format.

The rest is up to the skill, or to the pattern already in the log. Use lowercase keys with underscores. If something happened *to*
a thing, write the happening and point at the thing with `about`; change
the thing's own file only if a lasting fact about it changed.

## Ids and links

A thing's id is its file name without `.md`: lowercase letters, numbers and
hyphens, taken from what the person calls it.

- **Look before you create.** Search the collection for the name and for
  `also_called` first. A second record for the same thing is the most common
  way records go wrong, and the hardest to notice later.
- **An id never changes**, even when the name does. Other records point at
  it. Put the new name in `name` and keep the id.
- If an id is taken by something else, add a word that tells them apart.

Link to a thing as `<collection>/<id>`, for example `plants/monstera`, in
frontmatter and in log lines. In body text, use an ordinary relative
Markdown link.

## Fields every collection shares

| Field | Use |
|---|---|
| `name` | What the person calls it. |
| `also_called` | A list of other names, nicknames and the person's own shorthand. |
| `sensitivity: sensitive` | Add only when the person says so, or the content plainly is: health, grief, conflict, someone else's secret. Every record is private already. This marks the ones that need extra care before they appear in anything shown or shared. |

Dates are quoted strings: `"2026-08-30"`, or `"2026-08"` or `"2026"` when
that is all that is known, or `"--08-30"` for a date that comes round every
year. Times are ISO 8601 with the person's local offset. Work out relative
dates ("on Saturday", "last week") from today's date, and keep only as much
precision as the person gave.

Record what the person said, not what you guess. If something is unknown,
leave the field out. Use the person's own words for categories instead of
tidying them into a scheme of your own: the records should sound like them.

## What not to store

- Nothing git already knows: no created or updated dates, no change notes,
  no "previous value" fields.
- Nothing that can be worked out from the records: counts, totals, "last
  time" dates.

Each of these is a second copy of a fact, and second copies drift out of
step. Work them out when asked.

## Committing

Every turn that changes records ends with a commit, before you reply as if
it were saved. Make one commit per topic: if the person mentioned three
unrelated things, that is three commits. The history then reads as a
timeline of the person's life, and any one change can be found or undone
without touching the others.

```
<collection>: <what was recorded, in plain words>

<A sentence or two more, only if it helps.>

Skill: <name of the skill that made the change> <its version>
```

For example:

```
plants: repot the monstera into a 25cm pot

Skill: plain-text-records 0.1.0
```

- Write the first line so `git log` reads like a diary. "plants: repot the
  monstera" can be found again; "update records" cannot.
- Stage only the files you changed, by path. `git add -A` sweeps in
  whatever else happens to be lying around.
- If the repository has a remote, push after committing. If the push fails,
  say so in a few words; the commit is safe locally.
- Never rewrite history: no amending, rebasing or force-pushing. Fix a
  mistake with a new commit. The history of corrections is part of the
  record too.

### When there is no shell

Some chats cannot run git. Use the platform's GitHub connection to commit
the same files with the same message, one commit per topic.

If there is neither git nor a GitHub connection, the record cannot be saved
here. Say so plainly, and give the person the text of the record so it can
be saved from a session that can. Never say something was saved when it was
not.

## Looking back

When the person asks when something happened, what changed, or for a
summary over a stretch of time, read
[references/looking-back.md](references/looking-back.md). It has the git
commands for each kind of question.

Look-backs and reports are built fresh from the records and their history
each time. Do not save one into `records/` unless the person asks to keep
it.

## When the person wants something forgotten

Remove it from the files and commit. Then be honest: it is gone from the
current records, but earlier history still holds it. Erasing it from
history is possible, cannot be undone, and is the one exception to "never
rewrite history". Do it only if the person asks for exactly that after
hearing what it means.

## Gotchas

- In YAML, quote dates and any value containing a colon.
- In a log, each line is one complete JSON object. No blank lines, no
  line breaks inside an object, and a newline after the last one.
- Change only the lines you mean to change. Reordering or reformatting the
  rest buries the real change in the diff.
- A commit's date is when something was *recorded*, not when it happened.
  For when it happened, use `at` and the dates inside the records.
