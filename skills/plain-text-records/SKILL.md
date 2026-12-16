---
name: plain-text-records
description: How Centered keeps a person's records - where they live, how they are shaped, and how every change is committed to git. Use this skill whenever anything about the person or their world is about to be written down, changed, corrected or removed in their Centered copy, including the first time a new interest of theirs comes up, and whenever they ask when something happened, what changed, or for a look back over time, even if they never mention files, records or git. Other skills rely on it for the shared rules, so read it before writing a record for any of them.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.8.0"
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

Records are kept in two kinds of area. **Personhood** holds what is part of
being this person, whatever their interests: lasting facts about
themself, the people in their life and their own words for things. Each
**interest** holds one part of their life
that they have chosen to keep track of.

```
records/
├── personhood/
│   ├── about-me.md             lasting facts about the person themself
│   ├── people/<id>.md          one file per person
│   ├── log/YYYY-MM.jsonl       time spent with people, one line each
│   └── words.jsonl             the person's own words for things
└── interests/
    └── houseplants/            one folder per interest
        ├── plants/<id>.md      a table: one file per thing
        └── log/YYYY-MM.jsonl   what happened, one line each, by month
```

Inside an area, a **table** is a folder holding one kind of thing, named
with a plain lowercase plural word. An area has one `log/`.

The skill that looks after an area decides its tables and fields, so follow
that skill when there is one. Records sit outside `skills/` and apart from
each other on purpose: adding or removing an interest, or a skill, never
touches what another area holds.

## When a new interest comes up

The person mentions something that no existing area covers: their first
houseplant, a book they finished, a run. That is a new interest starting.

1. **Record it now.** Start a folder for the interest under
   `records/interests/`, named with a plain word for the interest itself
   (`houseplants`, `reading`, `running`), and write down what was said
   using the shapes below. Do not wait for a skill, and do not ask the
   person whether they want to track it. They told you; that is enough.
2. **Keep it simple.** Use the fewest tables and fields that hold what was
   actually said. A first record is good enough when it is true and
   findable. It will be built on.
3. **Then look for a skill.** Finding an interest skill, bringing it in,
   and reshaping these first records to fit it is the work of the
   `skill-finder` skill. Follow it if it is installed. If no skill turns
   up, the records stand as they are.

Before starting a new interest, check that the thing does not belong to an
existing one. A new plant is not a new interest when `houseplants` is
already there.

## Two shapes

**A thing** is something the person will refer to again: a person, a
plant, a book, a place. It gets one Markdown file. Facts that are looked up
or compared go in YAML frontmatter; everything else goes in the body, in
the person's own words.

```markdown
---
name: Monstera
got: "2026-08-30"
from: Green Thumb nursery
---

# Monstera

Likes the east window. Sulks if moved.
```

**A happening** is something done, felt, noticed or measured at a point in
time. It gets one line in that month's log for its area.

```json
{"at": "2026-12-15", "what": "watered", "about": ["interests/houseplants/plants/monstera"]}
```

Every line has `at`: when it happened, as exactly as the person said and
no more. "At 8:10" is a full timestamp, `"2026-12-15T08:10:00-05:00"`.
"This morning" or "on Saturday" is just the date. Never make up a time to
fill the format.

The rest is up to the skill, or to the pattern already in the log. Use
lowercase keys with underscores. If something happened *to* a thing, write
the happening and point at the thing with `about`; change the thing's own
file only if a lasting fact about it changed.

## Ids and links

A thing's id is its file name without `.md`: lowercase letters, numbers and
hyphens, taken from the plain name of the thing.

- **Look before you create.** Search the table for the name, and check
  `words.jsonl` for the person's own word for it. A second record for the
  same thing is the most common way records go wrong, and the hardest to
  notice later.
- **An id never changes**, even when the name does. Other records point at
  it. Put the new name in `name` and keep the id.
- If an id is taken by something else, add a word that tells them apart.

Link to a thing by its path under `records/`, without `.md`:
`interests/houseplants/plants/monstera`, `personhood/people/maya-okafor`.
Use that form in frontmatter and in log lines. In body text, use an
ordinary relative Markdown link.

## The person's own words

People have their own names for things: "Monty" for the monstera, "the
shed" for the home office. Those words belong to the person, not to the
thing, so they are kept in one place in personhood and outlast any
interest.

`records/personhood/words.jsonl` has one line per word:

```json
{"word": "Monty", "means": "interests/houseplants/plants/monstera"}
{"word": "the shed", "means": "my home office, in the garden"}
```

`means` is a link when the word names a recorded thing, and plain words
otherwise.

- When the person uses a word you do not know for something, add a line.
- When they use a word, look it up here before deciding what they mean.
- A thing's own file holds its plain `name` and no nicknames, neither as
  a field nor in the body ("Called Sid" belongs in the word list only). The
  one exception is a person's record, which keeps that person's nicknames
  with them: people are personhood already.

### What the system and the agent are called

Two names are kept as words too, because the person chooses them.

```json
{"word": "Harbor", "means": "name: system"}
{"word": "Sol", "means": "name: agent"}
```

- **The system** is called Centered unless a line says otherwise. Use
  the person's name for it whenever you speak of it. Under the hood
  nothing is renamed: folders, files, skills and commits keep the names
  they have.
- **The agent** is you, while you work in this copy. You are called EF
  unless a line says otherwise. Answer to the name, and use it where you
  would name yourself.
- **One line for each, at most.** A new name replaces the line. Going
  back to the usual name takes the line out.
- **They change when the person says so**, at any time: "call yourself
  Sol from now on". Change the line, commit under `words`, and confirm
  in a few words using the new name.

Setup asks for both once. Never ask again.

## About the person themself

Some facts belong to the person and not to any interest: when they were
born, how tall they are, that they are vegetarian, that penicillin does
not agree with them. More than one interest may need them, so they are
kept once, in `records/personhood/about-me.md`.

```markdown
---
name: About me
sensitivity: sensitive
full_name: "Rowan E. Hale"
called: "Rowan"
born: "1988-05-20"
height: 170 cm
---

Vegetarian. Left-handed.
```

- **`called` is what you call them.** Use it lightly, not in every
  reply. With no `called`, speak to them without a name.
- **`full_name` is their name in full**, used on the last line of every
  commit and wherever something is made out in their name. If they gave
  only one of the two names, do not make the other up from it.
- **Either changes when they say so**: "call me Ro". Change the field,
  commit, and confirm in a few words using the new name.

- **Only what they said, as they said it.** "Five foot ten" is
  `height: 5 ft 10 in`. Do not convert it, and do not fill in a field
  because a skill would find it useful.
- **Lasting facts only.** What changes and is measured, such as weight,
  is a happening and belongs in an interest's log. What they are doing or
  feeling now is not about-me.
- **A few plain fields, the rest in words.** `born` and `height` are
  fields because skills look them up. A skill that needs another fact
  looked up names the field. Everything else is a line in the body.
- **Start the file when the first such fact comes up**, with
  `sensitivity: sensitive` from the start. Setup asks for the two names
  once. Never ask for any other of these facts in order to fill the
  file. A skill that needs one it does not have asks for that one, at
  the moment it is needed.
- **It is never a sample.** No copy comes with one.

Commit under the area `about-me`.

## Fields every table shares

| Field | Use |
|---|---|
| `name` | The plain name of the thing. |
| `sample: true` | Marks an invented record that came with Centered. See [Sample records](#sample-records). |
| `sensitivity: sensitive` | Add only when the person says so, or the content plainly is: health, grief, conflict, someone else's secret. Every record is private already. This marks the ones that need extra care before they appear in anything shown or shared. |

Dates are quoted strings: `"2026-08-30"`, or `"2026-08"` or `"2026"` when
that is all that is known, or `"--08-30"` for a date that comes round every
year. Times are ISO 8601 with the person's local offset. Work out relative
dates ("on Saturday", "last week") from today's date, and keep only as much
precision as the person gave. A dated note carries the date the thing
happened, not the day it was mentioned: "moved last month", said in
December, is `2026-11: moved`.

Record what the person said, not what you guess. If something is unknown,
leave the field out. Use the person's own words for categories instead of
tidying them into a scheme of your own: the records should sound like them.

## States

A thing that can be finished has a `state`: a task, a project, a thread
with someone, a step. Centered has one set of states for all of them.
Every skill uses these six words and no others, so the person never meets
two vocabularies and any skill can read what another wrote.

| State | Means |
|---|---|
| `open` | Not begun. |
| `started` | Under way. |
| `waiting` | It cannot move until someone or something else does. |
| `paused` | Set aside on purpose, to come back to. |
| `done` | Finished. |
| `cancelled` | Not going to happen. A proper ending, not a failure. |

A new thing is `open` unless the person said otherwise. While a thing is
`waiting`, say what on in `waiting_on`, only if they said: their words,
or a link to a person who has a record. Take it out when the waiting is
over.

```markdown
---
name: Book the car in for its service
state: waiting
waiting_on: the garage ringing back with a slot
---
```

- **Only on what the person says.** "Made a start on the tax return" is
  `started`. "Waiting for the garage to ring back" is `waiting`. "Parking
  the shed until spring" is `paused`. "Not doing that now" is `cancelled`.
- **Never work a state out.** A thing is not `started` because time has
  passed or part of it seems done, and not `waiting` because another
  person was mentioned. Someone who never talks this way has things that
  are `open` and then `done`, and never meets the rest.
- **Any state can follow any other.** A paused thing is picked up again,
  a finished or cancelled one can come back.
- **Never ask for an update.** Not how a started thing is going, not
  whether a waiting one has moved. They will say.
- **Nothing is ever late.** None of the six means overdue, and no skill
  adds a word that does.
- **The words are exact.** A search for `state: cancelled` finds nothing
  spelled another way.

People have their own words: "on the go", "parked", "on ice", "binned".
The records hold the set word. Their word goes in the word list, saying
which state it stands for, and is the one to use when speaking to them:

```json
{"word": "on ice", "means": "state: paused"}
```

To find what is still alive in a table, leave out the two endings:

```bash
grep -rL -E "^state: (done|cancelled)" records/personhood/threads/
```

A skill says which of its things have a state and what its own fields
are. It does not add states.

## Sample records

A fresh copy of Centered comes with a small set of invented records, so
that a person can try things before any of it is about them. Each one is
marked: `sample: true` in a thing's frontmatter, `"sample": true` on a log
or word line. Nobody in them is real.

- **They work like any other record.** Answer from them, and let the
  person try things on them: close a sample thread, add a note to a sample
  person. Reading them needs no set-up; changing them does, like any
  write.
- **Say so, once.** The first time in a conversation that an answer draws
  on sample records, say in a few words that this is the sample data that
  came with Centered. Otherwise the person meets a sister they do not have.
- **What is theirs is never marked.** Anything the person tells you about
  their own life is recorded without the mark, in a record of its own,
  even in a copy still full of samples. Something real never goes into a
  sample thing's file: it would be lost when the samples go.
- **What hangs on a sample is a sample.** A new line or record that points
  at a sample record carries the mark too. "Had tea with Dee", said about
  the sample Dee, is a sample line. That way nothing is left pointing at a
  record that is gone.
- **A question about a sample is simply answered.** "Who's Dee?" or "do I
  know a Priya?" gets the sample record, with the few words that say it is
  a sample. Do not ask whether they have one of their own. If they do,
  they will say.
- **Something new about a name that could be either: ask once, then
  record.** If the person tells you something new about a name that
  matches a sample record and nothing of their own, ask briefly which
  they mean: "The sample Dee, or a Dee of your own?" Once they have a
  record of their own by that name, they mean their own.

The samples go all at once, when the person says they are ready ("clear
the samples", "I'm ready to use this for real"), and not before. Do not
offer it, and do not tidy them away because they seem to be in the way.

```bash
python3 skills/plain-text-records/scripts/drop_samples.py
```

It removes every marked file and every marked line, and nothing that is
not marked. Commit what it did by itself (`records: drop the sample
data`), ending like every other commit. Then say so in one or two
sentences, without counts or file names: the samples are gone, and
everything of theirs is as it was. If `still_pointing` lists records of
their own that mention a sample, say in a few words what they mention,
and leave those records as they are. Without a shell, delete each marked
file and line by hand.

The history keeps the samples. If the person later asks for them back,
revert that commit. Do not bring that up yourself.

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
<area>: <what was recorded, in plain words>

<A sentence or two more, only if it helps.>

Skill: <name of the skill that made the change> <its version>

<the person's full name>, assisted by <the agent's name>
```

`<area>` is the interest's name, or the personhood table: `houseplants`,
`people`, `words`. For example:

```
houseplants: repot the monstera into a 25cm pot

Skill: plain-text-records 0.8.0

Rowan E. Hale, assisted by EF
```

- Write the first line so `git log` reads like a diary. "houseplants: repot
  the monstera" can be found again; "update records" cannot.
- A new word for a thing goes in the same commit as the news about that
  thing. It is one topic.
- One topic can touch more than one table and more than one skill: lunch
  with a friend may add a line to the log and a note to their record. That
  is still one commit. Name the area the news is mostly about, and give
  each skill that shaped the change its own `Skill:` line.
- **Every commit ends with the names line**, by itself after a blank
  line: the person's `full_name` from `about-me.md`, then
  `, assisted by `, then the agent's name, which is EF unless the word
  list gives another. Look both up; never copy them from an example. If
  there is no full name, use `called`. If there is neither, the line is
  `Assisted by EF`. This holds for every commit in the copy, whichever
  skill makes it and whatever it changes.
- **A platform's own lines come after ours.** Some platforms have you end
  each commit with lines of their own, such as a co-author line or a
  link. Write them last, after a blank line below the names line. They
  are added to the `Skill:` lines and the names line, never written in
  their place. An older commit that lacks ours stays as it is: its skill
  is simply not known.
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
- In a `.jsonl` file, each line is one complete JSON object. No blank
  lines, no line breaks inside an object, and a newline after the last one.
- Change only the lines you mean to change. Reordering or reformatting the
  rest buries the real change in the diff.
- Read the diff before you commit. If it shows anything you did not mean,
  such as a name gone empty or a field dropped, put that right first. A
  record that loses something quietly is the worst thing that can happen
  here.
- **Skills are not records.** Never change a file under `skills/` unless
  `manifest.json` lists that skill as `user`. Every other skill is
  read-only in a copy and changes only by update. What the person wants
  different goes in a skill of their own, which `skill-maker` writes.
- A commit's date is when something was *recorded*, not when it happened.
  For when it happened, use `at` and the dates inside the records.
