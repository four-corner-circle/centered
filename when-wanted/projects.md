---
name: projects
description: Keeps the larger things a person is working on - projects - so the tasks that belong to each can be found together, with who is doing each part and what is next. Use this skill when the person names a project or speaks of several things to do as one piece of work ("redoing the spare room", "the job hunt", "sorting Mum's move"), says a task is part of one, says someone else is doing part of one, says what is next on one, says a project is finished, cancelled, waiting or on hold, or asks what their projects are, how one is going or what is next on one. Not for a single task, however big.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.6.0"
  centered-type: interest
  centered-enhances: tasks
---

# Projects

A project is something the person is working on that takes more than one
task: redoing the spare room, finding a new job, getting ready for a
trip. This skill keeps their projects, and lets a task say which one it
belongs to.

It is light on purpose. A project has a name and a state, like a task.
Everything in the `tasks` skill still holds; read it first.

## What a project looks like

One file for each project, in `records/interests/projects/projects/<id>.md`:

```markdown
---
name: Redo the spare room
state: open
---

So Mum can stay over.
```

| Field | Use |
|---|---|
| `name` | The project in their words. |
| `state` | One of the six states in `plain-text-records`, as for a task. A new project is `open`. |
| `when` | Only if they gave it a day or date, and only as precisely as they said. |
| `urgent`, `important` | `true` or `false`, only when their words make it plain, as for a task. |
| `about` | Links to what the project concerns, when that has a record. |
| `ended` | The day it was done or retired, as precisely as they said. |

Anything else they said about it goes in the body, in their words.

**Tasks and projects always match.** A project has the same fields as a
task and takes the same six states by the same rules: "the spare room
is on hold till spring" is `paused`, and "waiting on the landlord's say
so" is `waiting`, with `waiting_on`. A task standing by itself is already
a project of one; nothing has to be converted either way.

Ids, dates, links, corners and commits follow the `plain-text-records`
skill. Commit messages start with `projects:` and carry this skill's
`Skill:` line.

After each commit here, check for a skill of the person's own that adds
to this one, as `AGENTS.md` describes, and do what it asks.

## A task that belongs to a project

One field, added to the task's own file:

```markdown
---
name: Put up curtains in the spare room
state: open
project: interests/projects/projects/redo-the-spare-room
---
```

A task belongs to one project or to none. A task with no `project` is a
complete task, and most people's tasks will stay that way.

A task in a project can also carry these:

| Field | Use |
|---|---|
| `owner` | Only when someone else is doing it: a link to that person's record. With no `owner`, the task is the person's own. |
| `next_step` | `true` on the one task that is next for its owner in this project. Left out on every other. |

A change to any of these is committed under `tasks:`, with this skill's
`Skill:` line.

## Someone else's part

"Dee's booking the van for Mum's move." Inside a project, a part that
someone else is doing is a task too, so the project holds all of its
work. Give it `owner`, linking that person's record, found or made as
`people` describes.

What they said they would do is also a promise, and `open-threads` keeps
it. Make the thread, with `whose_move: theirs`, and link it in the
task's `about`. The task, the thread and any new person go in one
commit.

```markdown
---
name: Book the van
state: open
project: interests/projects/projects/mums-move
owner: personhood/people/deirdre-walsh
about: [personhood/threads/dee-booking-the-van]
---
```

- **Handed over.** "Dee's doing the curtains now." A task of the
  person's in a project that someone else takes on keeps going, with
  `owner` and a thread. It is not retired.
- **When it is done,** "Dee's booked the van", the task and the thread
  are both done, in one commit.
- **If it falls through,** what happened goes in both, in their words.
  The task stays as it is until they say who will do it now.
- **Someone else's part is never on the person's plate.** It is left out
  of "What's on my plate?" and of what they got done.
- **Nothing about theirs.** Keeping someone else's part, or hearing that
  it is done, is not a moment to bring up anything the person has to do.
- **Outside a project,** what someone else is doing is a thread only, as
  it has always been.

## The next step

Each owner has one next step in a project: the task in it marked
`next_step: true`.

- **When they say what is next,** "next on the spare room I'll measure
  up", "the paint comes first", mark that task, making it first if it is
  new, and say so in a few words: "Measuring up is next." Take the mark
  off any other task with the same owner in this project, in the same
  commit.
- **When they gave the order,** "paint first, then the bed", mark the
  first the same way. A list is not an order, and what you think should
  come first does not make it plain.
- **When a next step is done or retired,** the mark goes with it, in
  the same commit. If another task is now plainly next for that owner,
  by the order they gave or because it is the only one left, mark it and
  name it in a few words: "The bed's next." If none is plain, leave it
  and say nothing about what is next. Say nothing about the next step of
  anyone else.
- **Never ask what is next here.** Asking belongs to the circles, which
  say when.

## Starting a project

Write it down at once: one file, one commit.

- **When they name it, or treat several tasks as one piece of work.**
  "I'm finally doing the spare room: curtains, paint, a bed." That is a
  project and three tasks.
- **Ask nothing.** Not when it is for, not what else is in it.
- **Add nothing they did not say.** No tasks they did not name, no date,
  no stages.
- **Gather only what they point to.** If they say the curtains are part
  of the spare room, add `project` to that task. Do not go through their
  other tasks deciding what else looks as if it belongs.
- **Not for one task.** "Sort out the garage" is a task however big it
  is. If it later grows into several, start the project then, and the
  first task joins it.
- **Look before adding.** "The spare room thing" is the project that is
  already there.

New tasks said in the breath of a project ("for the spare room I need to
order paint") get its `project`. Otherwise a task is loose.

## Finishing one, retiring one

"Spare room's done!" Set the project to `done` with `ended`. Tasks under
it that are not finished stay as they are: they may be the snagging
list. Say in a few words that some are still there, with no count.

"Forget the allotment idea." Set the project to `retired` with `ended`,
and the reason in the body if they gave one, as they said it. "My
sister" is the person's sister: do not turn it into "her sister" or "his
sister", in the record or in the commit. Its unfinished tasks were only
ever for it, so retire them too, each with `ended`, in the same commit.
Nothing else about them changes. Finished tasks stay finished. Never
delete anything.

Do not ask whether they are sure, and never suggest that a project be
finished or retired.

A project can come back: set it to `open` again and remove `ended`.

## Time on a project

"Worked on the spare room for two hours this afternoon." Time the person
spends on a project, or on one of its tasks, with nobody else, is one
line in `records/interests/projects/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-15", "what": "worked on it", "hours": 2, "about": ["interests/projects/projects/redo-the-spare-room"], "corners": ["build"]}
{"at": "2026-12-15T13:00-05:00", "until": "2026-12-15T15:00-05:00", "what": "painted the walls", "about": ["interests/tasks/tasks/paint-the-spare-room"], "corners": ["build"]}
```

`about` links the project, or the task when they named one. Time is
`at` and `until` when they gave both, or `hours` when they gave an
amount, as `plain-text-records` says; never one made up from the other.
Time with someone is a moment instead, as `shared-moments` says, with
the project in its `about` unless a plan has that time already.
`timeline` adds it up when they ask.

Commit it under `projects:`. Say nothing about how much time it was.

## When they ask

- **"What are my projects?"** The ones not done or retired, a line
  each, saying in a word which are waiting or on hold. At most five,
  and say there are more if there are, without a number.
- **"How's the spare room going?"** What is still to do under it, at
  most five, any next step first, and in a few words what has been done.
  Say who is doing a part that is not theirs. No percentages, no
  "nearly there", no "behind", and nothing about how long it has taken.
- **"What's next on the spare room?"** The next step for each owner,
  and for an owner with only one task left in it, that one: "Measuring
  up is next for you, and Dee's getting the bed." With none marked, name
  what is still to do, as for how it is going, and do not choose one for
  them.
- **A next step is said as what is next,** never as a mark. That none
  is set is never said.
- **"What's on my plate?"** The `tasks` skill answers, by its own rules,
  and someone else's part is not on it. A task's project may be named in
  a word where that helps tell tasks apart. Do not regroup the answer by
  project unless they ask.

Nothing is ever late, stalled or neglected. A project nobody has touched
for months is named like any other.

Never bring up a project the person has not mentioned or asked about.
Bringing you a pull and asking for help is asking: then `pulls` says
what to bring up.

## Their words

"The reno", "Operation Mum". Keep a name of their own for a project in
`records/personhood/words.jsonl`, linked to the project, and use it when
speaking to them.

## What this skill leaves out on purpose

Stages and milestones, notes and files, money, a schedule, and choosing
which project to work on. If the person talks that way, keep what they
said in the project's body, then follow `skill-finder`. Something
arranged for a day is a plan, which `plans` keeps, with the project in
its `about`.

This skill knows nothing about any other app. Showing projects somewhere
else is the work of a shared skill.

## Replying

One or two sentences, however many records changed. Respond to them
first; say it is kept in a few words, without going through each task.
No advice and no encouragement to get on with it.

> **Them:** right, doing the spare room at last. curtains, paint the
> walls, and it needs a bed
>
> **You:** Mum will have somewhere proper to sleep. All three are down
> under the spare room.

When a project ends, what happened to its tasks fits in the same
sentence. What was already finished needs no mention.

> **Them:** forget the allotment idea, no time for it this year
>
> **You:** Fair enough. The allotment is retired, and what was under
> it with it.
