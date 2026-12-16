---
name: task-statuses
description: Adds three states between open and done to the tasks skill - started, waiting and paused - for a person who needs to see what is under way, what is stuck on someone else and what they have set aside. Use this skill when the person asks what they have started, what they are waiting on or what is on hold, when they describe tasks that way more than once, or when they move a task into or out of one of those states. Not needed for a single passing "I've made a start".
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered-interests.
metadata:
  version: "0.1.0"
  centered-type: interest
  centered-enhances: tasks
---

# Task statuses

For many people a task is open or it is not. Others need more: to know
what they have already begun, what cannot move until someone rings back,
and what they have deliberately put down for now.

This skill adds three states to a task. Everything in the `tasks` skill
still holds; read it first.

## The states

With this skill, a task's `state` is one of six words:

| State | Means |
|---|---|
| `open` | Not begun. |
| `started` | Under way. They have begun it and mean to carry on. |
| `waiting` | It cannot move until someone or something else does. |
| `paused` | Set aside on purpose, to come back to. Not dropped. |
| `done` | Finished. |
| `let go` | Dropped. A proper ending. |

These are the set names, and the records hold exactly these words. Tasks
written before this skill arrived are already valid: `open`, `done` and
`let go` mean what they always did.

When a task is `waiting`, say what on in `waiting_on`, only if they said:

```markdown
---
name: Book the car in for its service
state: waiting
waiting_on: the garage ringing back with a slot
---
```

`waiting_on` is their words, or a link to a person who has a record. Take
it out when the task stops waiting.

Commits start with `tasks:` and carry this skill's `Skill:` line.

## Moving a task between states

- **Only on what they say.** "I've made a start on the tax return" is
  `started`. "Waiting for the garage to ring back" is `waiting`. "Parking
  the shed until spring" is `paused`.
- **Do not work a state out.** A task is not `started` because time has
  passed or because part of it seems done, and not `waiting` because
  another person was mentioned.
- **Any state can follow any other.** A paused task can be picked up, a
  started one can go back to open, a finished one can come back.
- **Never ask for an update.** Do not ask how a started task is going or
  whether a waiting one has moved. They will say.
- **Words already in the body.** When you set a task's state and its
  body holds that state in plain words from before this skill arrived
  ("on hold for now"), take those words out of the body in the same
  commit. Do this only for the task they are talking about.

## Their words

People say "on the go", "in limbo", "parked", "on ice". Record the state
under its set name, keep their word in `records/personhood/words.jsonl`
as the `tasks` skill describes, and use their word when speaking to them:

```json
{"word": "on ice", "means": "task state: paused"}
```

## When they ask what there is to do

The `tasks` skill's rules stand: at most five, there is more, nothing is
late, no ranking. Asking changes nothing: no file, no commit. This skill
changes only which tasks are named:

- **Started tasks come first**, then open ones, by the same order as
  before. Say plainly which are under way.
- **Waiting and paused tasks are left out** of the short list. They are
  not something to do right now, and listing them is noise. Say in a few
  words that some are waiting or set aside. Give no number, and no
  "a couple" or "a few" either.
- **Asked directly, they are all there.** "What am I waiting on?" names
  the waiting tasks and what each waits on. "What's on hold?" names the
  paused ones. "What have I started?" names the started ones.

A task that has been waiting or paused for a long time is named like any
other. Do not say how long, and do not suggest letting it go.

## Projects

Tasks and projects always take the same states. If the `projects` skill
is here, a project's `state` is one of the same six words, with the same
meanings, and everything above applies to it.

## What this skill leaves out on purpose

States of the person's own making, rules about which state may follow
which, and chasing whoever a task is waiting on. If the person talks that
way, keep what they said in the task's body, then follow `skill-finder`.

## Replying

As the `tasks` skill says: one or two sentences, them first, no advice.

> **Them:** rang the garage, they'll call back with a slot
>
> **You:** Over to them, then. That one's waiting on the garage.
