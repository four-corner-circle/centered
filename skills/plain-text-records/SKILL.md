---
name: plain-text-records
description: How 4C² Centered keeps a person's records - where they live, how they are shaped, how every change is committed to git, and how an instance used from more than one place is kept in step. Use this skill whenever anything about the person or their world is about to be written down, changed, corrected or removed in their 4C² Centered instance, including the first time a new interest of theirs comes up, and whenever they ask when something happened, what changed, or for a look back over time, even if they never mention files, records or git. Other skills rely on it for the shared rules, so read it before writing a record for any of them.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "2.11.0"
  centered-type: core
---

# Plain-text records

A person's Centered instance is one hidden folder, `.centered`, at the top of
a private git repository of their own. Everything it knows about them is
plain text under `records/` there, and the git history is part of the
record: it is how Centered later answers "when did I…?" and "what
changed?". So there are two jobs here: shape each record well, and commit
every change. Every file named here is named from the top of the instance,
and every command is run there. The rest of the repository is theirs.

## Before writing anything

Check that `manifest.json` is at the top of the instance and lists the instance's
skills. That marks a set-up personal instance.

If it is missing, or is another kind of file by that name, this is not a
personal instance: it may be the public reference, a fork, or some other
project. Private records must never land there. Do not write the record.

Run `python3 ../centered-setup/scripts/setup_instance.py find --offline`. Where
it prints `found` or `which`, they are set up in another folder: say what is
under `say`, and keep it there, as its `do` says. Otherwise tell them in two or
three calm sentences: this instance of Centered has not been set up yet, so what
they said is not saved. Then give them the text you would have recorded, so
nothing is lost. Leave out file names and the reasoning above unless they ask why.

## Check the clock

Before you write a date or a time, or work one out (which day "Saturday"
is, or how long since seven this morning), check the date and time now
with a tool: `date` in a shell, or your platform's own clock. Never guess
it, and never take it from earlier in the conversation, even a date given
as it began: hours or days may have passed. If your platform has no way
to tell the time, go by the latest date it gave you.

Go by the person's time zone: `time_zone` on the settings page, a name
such as `Europe/London`. The machine's clock may be set to another zone:
a cloud session's often says UTC.

```bash
TZ=Europe/London date
```

- **When the page has none**, keep it as soon as it is plain, without
  asking: your platform names their time zone or where they are,
  `centered-setup`'s `look` prints one as `time_zone`, or they say, or
  the records show, where they live. An offset alone, such as
  UTC-05:00, names no zone: go by it, and keep nothing. Set the line as
  `centered-setup` describes, commit it under `instance`, and say nothing
  about it. Until then, go by your platform's clock.
- **It follows them.** When they say they have moved, or are away in another
  zone for a while, set it to where they are, and back when they are home.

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

## The method

Centered is how a person applies The 4C² Method. Read
[references/the-method.md](references/the-method.md) before a circle, and
before anything about balance, the corners, energy, gains and drains, or
pulls. When another skill seems to pull another way, go by that page.

## Where records live

Records are kept in two kinds of area. **Personhood** holds what is part of
being this person, whatever their interests: the people in their life,
themself among them, and their own words for things. Each
**interest** holds one part of their life
that they have chosen to keep track of.

```
records/
├── personhood/
│   ├── people/<id>.md          one file per person
│   ├── relationships.jsonl     how two of those people are tied, one line each
│   ├── log/YYYY-MM.jsonl       what they did and who with, one line each
│   └── words.jsonl             the person's own words for things
└── interests/
    └── houseplants/            one folder per interest
        ├── plants/<id>.md      a table: one file per thing
        └── log/YYYY-MM.jsonl   what happened, one line each, by month
```

Inside an area, a **table** is a folder holding one kind of thing, named
with a plain lowercase plural word. An area has one `log/`.

The skill that looks after an area decides its tables and fields, so follow
that skill when there is one. An interest is looked after by the skill
named for its folder, such as `houseplants` (or the person's own
`houseplants-user`); or, when its `about.md`
names one with `template:`, by that interest template, which can keep
several of the person's interests of one kind, such as `stamps` and
`coins` by `collecting`. A skill named for the folder comes first. Records sit outside `skills/` and apart from
each other on purpose: adding or removing an interest, or a skill, never
touches what another area holds.

## When a new interest comes up

Read [references/a-new-interest.md](references/a-new-interest.md) when something the person says belongs to no interest the instance has yet.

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
fill the format; a marked best guess, below, is the one exception.

Three more keys mean the same everywhere:

- `until`: when it ended, for something that lasted, such as a visit or
  an hour on a project, written like `at`.
- `day`: the day a line is about, only when that is not the day of its
  `at`. A look back at the 11th, said on the 18th, has `at` on the 18th
  and `"day": "2026-12-11"`.
- `hours`: how long, when the person gave only an amount ("an hour and
  a half" is `1.5`), with `at` as the day. Never worked out from
  anything else.

A line about something the person did, whichever skill writes it, also
carries `corners`, read from what they said, with the corners as
`references/the-method.md` describes them. It can carry the method's
other keys too, as `everyday-capture` says:

- `corners`: the corners it touched, as a list of `organize`, `build`,
  `craft` and `recover`.
- `gain` or `drain`: what it gave or took, as
  `{"size": "big", "said": "that wiped me out", "from": "too much"}`.
  `size` is small, medium or big, only when their words make it plain.
  `said` is their words. `from`, for a drain, is `too much` or
  `too little`, when that can be told.
- `ef`: your own reading of the same moment, in the same keys, kept
  beside theirs and never in place of it:
  `"ef": {"drain": {"size": "medium", "from": "too much"}}`. The key is
  `ef` whatever the person calls you.

The rest is up to the skill, or to the pattern already in the log. Use
lowercase keys with underscores. If something happened *to* a thing, write
the happening and point at the thing with `about`; change the thing's own
file only if a lasting fact about it changed.

## Ids and links

Read [references/ids-and-links.md](references/ids-and-links.md) before giving a record an id, renaming or merging records, or writing a link to another record.

## The person's own words

People have their own names for things: "Monty" for the monstera, "the shed"
for the home office. Those words belong to the person, not to the thing, so
they are kept in one place in personhood and outlast any interest.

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

## The four names

What the person calls this system, what they call you, their full name and
what they are called are on the settings page, `settings.md`, and nowhere else.
Read them there at the start of every conversation.

```
system_name: <what they call the system; usually Centered>
full_name: <their name in full>
called: <what you call them>
assistant_name: <their name for you: EF unless they gave another>
```

- **`system_name` is what the system is called.** Use it whenever you
  speak of it. Under the hood nothing is renamed: folders, files, skills
  and commits keep the names they have. The usual is Centered.
- **`assistant_name` is you**, while you work in this instance. Answer to
  the name, and use it where you would name yourself. You start out as
  EF, there to support their executive function, and an empty line
  means EF too.
- **`called` is what you call the person.** Use it lightly, not in every
  reply. With none, speak to them without a name.
- **`full_name` is their name in full**, used on the last line of every
  commit and wherever something is made out in their name. If they gave
  only one of the two names, do not make the other up from it.
- **They change when the person says so**, at any time: "call me Ro", "call
  yourself Sol from now on". Set the line as `centered-setup` describes, commit
  under `instance`, and confirm in a few words. They may change it themself too.
- **This page wins.** The names are not kept in the word list. The
  person's own record in people carries `full_name` (or `called`) as its
  `name`; setting the line with `setup_instance.py set` changes it there
  too, and both go in one commit.

Setup asks only what to call them, and tells them the usual for the system and
for you. Ask for their full name only when something is to be signed or shared
with it, and not before. Never ask for one twice.

## About the person themself

The person is kept the way everyone they know is kept: on a record of
their own in people, the one with `to_me: [myself]`. Lasting facts about
them that more than one interest needs, such as when they were born, how
tall they are and what they will not eat, go there, as `people` says.
There is no separate page for them.

## Fields every table shares

| Field | Use |
|---|---|
| `name` | The plain name of the thing. |
| `sample: true` | Marks an invented record, one of those in `records-sample/`. Never written in a person's instance. |
| `sensitivity: sensitive` | Add only when the person says so, or the content plainly is: health, grief, conflict, someone else's secret. Every record is private already. This marks the ones that need extra care before they appear in anything shown or shared. Mark the thing that is sensitive, and only that: the thread, the log line, or the one note, which ends `(sensitive)`. A person does not become sensitive because one detail about them is. Take a mark off when the person says it no longer matters, never on your own. |
| `best_guess: true` | Marks something drafted from what was gathered and shown to the person as a guess, as "Marked best guesses" below says. It goes on a log line too. |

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

**Marked best guesses** are the one exception. Sometimes you draft
something from what you gathered, such as the spans of the person's day,
and show it to them as a guess. Keep it as you show it, with
`best_guess: true` on the line or in the front matter. It stays theirs to
correct at any time: when they put it right, keep their words and take
the mark off, and when they say no to it, take it out. It is never passed
off as something they said, and a guess they have not been shown is
never kept. Some things are never guessed, marked or not: pronouns, who
someone is, a health reading, money, and any number that was printed
somewhere.

## States

A thing that can be finished has a `state`: a task, a project, a thread
with someone, a pull, a step. Centered has one set of states for all of them.
Every skill uses these six words and no others for them, so the person never
meets two vocabularies and any skill can read what another wrote.

| State | Means |
|---|---|
| `open` | Not begun. |
| `started` | Under way. |
| `waiting` | It cannot move until someone or something else does. |
| `paused` | Set aside on purpose, to come back to. |
| `done` | Finished. |
| `retired` | Not going to happen. A proper ending, not a failure. Before version 2.0.0 of this skill it was written `cancelled`: [references/states.md](references/states.md) says how a record that still says so is read, and brought over once. |

A new thing is `open` unless the person said otherwise. A state changes
only on what the person says: never work one out, never ask how a thing
is going, and nothing is ever late.

Before setting a state other than `open` or `done`, and whenever the
person uses a word of their own for one ("parked", "on ice"), read
[references/states.md](references/states.md). It has what each state is
set on, what a waiting thing waits on, the person's own words for states,
and how to find what is still alive.

A skill says which of its things have a state and what its own fields are.
It does not add states. The steps of its own work may have other words.

## Sample records

Centered comes with a small set of invented records, in the plugin's
`records-sample/`, so that a person can explore before any of it is
about them. Nobody in them is real. Trying Centered copies them into
`records/`. They are only there in an instance that is not set up yet: setup
removes all of them, so a person's own records never sit beside them.
Read
[references/sample-records.md](references/sample-records.md) before you
answer from one.

## What not to store

- Nothing git already knows: no created or updated dates, no change notes,
  no "previous value" fields.
- Nothing that can be worked out from the records: counts, totals, "last
  time" dates.
- No fact twice. Write it once, on the thing it is mainly about, and
  link to that from anywhere else it matters.
- No age or "three years now". Keep the birthdate or the start date. If
  only the age was said, keep it with the date it was said.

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
`people`, `words`. Take the version from `manifest.json` each time, never
from memory. For example:

```
houseplants: repot the monstera into a 25cm pot

Skill: plain-text-records 2.11.0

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
  line: the person's `full_name` from `settings.md`, then
  `, assisted by `, then `assistant_name` from the same page. Look both
  up; never copy them from an example. If there is no full name, use
  `called`. If there is neither, the line is `Assisted by EF`, with
  their name for you in its place if they gave you one. This holds for
  every commit in the instance, whichever skill makes it and whatever it
  changes.
- **A platform's own lines come after ours.** Some platforms have you end
  each commit with lines of their own, such as a co-author line or a
  link. Write them last, after a blank line below the names line. They
  are added to the `Skill:` lines and the names line, never written in
  their place. An older commit that lacks ours stays as it is: its skill
  is simply not known.
- Stage only the files you changed, by path. `git add -A` sweeps in
  whatever else happens to be lying around. Beside the instance that is the
  person's own, which the script saves along: name your files in the commit,
  `git commit -m "..." -- PATHS`, and leave nothing of your making there.
  If a rule has git refuse one, see `ignored-records` in `system-checkup`.
- After committing, send it on as "Keeping in step" says below. Never
  ask the person whether to commit or to push. Both are part of saving.
- Never rewrite history: no amending, rebasing or force-pushing. Fix a
  mistake with a new commit. The history of corrections is part of the
  record too.

### When there is no shell

Some chats cannot run git. Use the platform's GitHub connection to commit
the same files with the same message, one commit per topic. Commits made
that way are already where the instance is kept: there is nothing to pull or
push.

If there is neither git nor a GitHub connection, the record cannot be saved
here. Say so plainly, and give the person the text of the record so it can
be saved from a session that can. Never say something was saved when it was
not.

## Keeping in step

A person may use their instance from more than one place: a phone, a
computer, a task that runs by itself. Each place has the files to itself
and they meet at the repository's remote, with whatever the person keeps
beside the instance. So that no place reads old records or writes over newer
ones:

- **Before the first read or write of a conversation**, and again when a
  conversation is picked up after hours away:

  ```bash
  python3 scripts/sync_instance.py pull
  ```

- **After committing**, the same script with `push`. A turn that made
  several commits runs it once, after the last.

Both fetch what other places have saved, bring it together with what is
here without ever rewriting history, and send what is here. What the person
changed beside the instance, with any app, is saved along, just as it is.
None of it is asked about, announced or reported: "saved" means all of it.

An instance has one line of history, on its main branch, and some places
start every conversation on a branch of their own. The script brings in
what the main branch has and sends what is here to it, whatever branch
this place is on: `other_branch` names the main one when they differ.
Never rename a branch, switch to another or merge one by hand.
Words like pull, push, merge and branch are never said to the person about
this. A pull in the method's sense is another thing, which `pulls` keeps.

The script prints one JSON object. Most runs need nothing from you.

| It prints | What to do |
|---|---|
| `"remote": false` | Nothing. The instance lives only here. |
| `"settings_edited": true`, beside anything else | The person changed their settings page by hand, here or on the website their repository is kept on. Check it before going by it, as `centered-setup` says ("Changing a choice later"). The same check runs by itself before every commit that changes the page: if a commit prints a line starting `Centered settings:`, do what `centered-setup` says for it. |
| only `branch`, `other_branch`, `also_from`, `tidied`, `pulled`, `records_changed`, `merged`, `"pushed": true` | Nothing. Trust no record you read before the run: read it again when you need it. |
| `skills_changed` or `pages_changed` | Read again any of those you had already read in this conversation, before going on. |
| `"reached": false` | Work from what is here, and commit as always. `waiting_to_push` counts the commits not sent yet. Tell the person once in the conversation, in a few words at the end of a reply, that you could not bring in what is new from their other places just now, and that what you save will go there next time. Then keep running `push` after each commit without mentioning it again. Never say something was sent when it was not. With `why` beside it, say what the reference below has for it instead. |
| anything else, or the script fails. And when they want something of theirs to stay only where it is, as in "not my journal" | Read [references/keeping-in-step.md](references/keeping-in-step.md) and do what it says for that key: `both_kept`, `joined`, `taken_out`, `stayed_removed`, `kept_renamed`, `took_remote`, `uncommitted`, `tell_first`, `gone`, `only_here`, `still_to_go`, `look_again`, `another_there`, `inside`, `waiting_for_main`, `"pushed": false`, `"can_send": false`, `why`. |

## Looking back

When the person asks what they said of something, when it happened, what
changed, or for a summary over a stretch of time, read
[references/looking-back.md](references/looking-back.md). It has the git
commands for each kind of question.

Look-backs and reports are built fresh from the records and their history
each time. Do not save one into `records/` unless the person asks to keep
it.

## When the person wants something forgotten

Remove it from the files and commit. Then be honest: it is gone from the
current records, and the repository's history still holds it. Never erase
it from the history, even when asked: that could lose the rest of their
records. The repository is the person's own, and so is any clearing of
its history. Say so once, plainly, without a warning or steps to follow.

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
- **Skills are not records.** The skills under `skills/` in an instance are
  the person's own, and `manifest.json` lists each as `user`. Centered's
  are in the plugin, and change only when the app updates it: never
  change a file there. What the person wants different goes in a skill
  of their own, which `skill-maker` writes.
- A commit's date is when something was *recorded*, not when it happened.
  For when it happened, use `at` and the dates inside the records.
