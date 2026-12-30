---
name: tasks
description: Keeps the things a person means to do - tasks, to-dos, errands, chores, things to sort out - so they do not have to hold them in their head. Use this skill whenever the person mentions something they need, ought or mean to do ("I need to", "I should", "must remember to", "gotta"), says one is urgent or important, or is not, says they have started, finished or cancelled one, are waiting on something for it or have put it on hold, mentions one again, asks to be reminded of something on a day or at a time, or asks what they have to do, what is on their plate, what is urgent or matters most, what they are waiting on or what they got done. It catches each task without asking anything, never calls anything late or overdue, and answers with a short list. Not for promises between the person and someone in their life; those belong to open-threads.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.5.0"
  centered-type: interest
---

# Tasks

A task is something the person means to do. This skill holds their tasks
so their head does not have to.

It is light on purpose: a task has a name and a state, and little else.
That is all most people need, and it is what keeps mentioning a task from
turning into filling in a form.

## What a task looks like

One file for each task, in `records/interests/tasks/tasks/<id>.md`:

```markdown
---
name: Ring the plumber about the boiler
state: open
---
```

| Field | Use |
|---|---|
| `name` | The task in their words, starting with what is to be done. |
| `state` | One of the six states in `plain-text-records`: `open`, `started`, `waiting`, `paused`, `done`, `retired`. A new task is `open`. |
| `waiting_on` | Only while the state is `waiting`: what it is waiting on, as they said it. |
| `when` | Only if they attached a day, date or time to it, and only as precisely as they said: "before June" is `"2027-06"`. |
| `reminder` | Only when a reminder for it is set in an app: where it will ring and for when, on one line. See "When they ask to be reminded". |
| `urgent` | `true` or `false`, only when their words make it plain. See "Urgent and important". |
| `important` | The same, for whether it matters. |
| `about` | Links to what the task concerns, when that has a record: a person, a plant, an open thread. |
| `ended` | The day it was done or retired, as precisely as they said. |

Anything else they said about it goes in the body, in their words.

Ids, dates, links and commits follow the `plain-text-records` skill.
Commit messages start with `tasks:`, carry this skill's `Skill:` line and
end with the names line that `plain-text-records` describes, like every
commit to the records.

After each commit here, check for a skill of the person's own that adds
to this one, as `AGENTS.md` describes, and do what it asks.

## Catching a task

Write it down at once: one file, one commit.

```
tasks: ring the plumber about the boiler

Skill: tasks 0.5.0

<their full name>, assisted by <your name>
```

- **Ask nothing.** Not when, not how urgent or how important, not which
  comes first. A question at the moment of mentioning a task turns a
  relief into a chore, and next time they will not mention it.
- **Add nothing they did not say.** No date, no priority, no size, no
  category. A looser "when" than a date ("before it gets cold") stays in
  the body as they said it.
- **Look before adding.** "Still haven't rung the plumber" is the task
  that is already there, not a new one. Add whatever is new to the record
  that exists.
- **Several at once** are one file and one commit each.

Meaning to do it is the test. "I need to", "I should", "I've got to" are
tasks. "It'd be nice to see Japan one day" is news about what they like,
not a task.

## When they ask to be reminded

"Remind me on Thursday to ring the plumber." It is a task with a day,
caught as above. The day or the time is what makes it a reminder to
set: with neither, "remind me to buy stamps" is a task like any other.

Your platform can ring a reminder when it has a reminder tool of its
own: one that sets a reminder in the platform itself, to ring at a
time. A connection to another app of theirs, such as a calendar, is not
one: what is set there is kept by that app. Go by the names and
descriptions in front of you in this conversation, as
`native-skill-discovery` says, and never call a tool to find out what
it does.

- **Where it can, set one as you keep the task,** without asking
  again. They asked so that they would not have to remember.
- **In their own few words for the thing, as they said it,** and
  nothing else from their records: no other name, no note, no link and
  no file's path. The platform keeps a reminder's words outside the
  instance.
- **For when they said.** Where the tool needs a time and they gave
  only a day, choose one that morning. `when` stays as they said it.
- **Say where it will ring, in one short sentence,** with the time if
  you chose it, so that they can put it right: "That's kept, and a
  reminder is set in this app for Thursday at 9."
- **Note it on the task,** in `reminder`, on one line: where it will
  ring, by the name `native-skill-discovery` notes for your platform,
  then what it is set for, written like `when`.

  ```yaml
  reminder: "example-desktop-app, 2026-12-17T09:00"
  ```

- **One place owns each reminder,** and the line says which. Where a
  record says that one is set in an app, nothing else raises the same
  thing as a reminder of its own, and no second one is set for it.
- **Keep the line true.** When the day moves, or the task is done or
  retired, move or remove the reminder where you can, and change or
  take out the line with it. Where you cannot, the line stays, and one
  sentence says that the reminder still stands.
- **Where it cannot,** or the tool fails, write no `reminder`, and say
  in one sentence that nothing will speak up by itself: "That's kept
  for Thursday. Nothing here will speak up by itself on the day." Then
  follow `skill-finder`: a skill that does may be available.

Never let them believe that a reminder is set when it is not, or that
one will sound when you cannot tell. Say that it is set, not that they
will hear it: whether a phone lets an app's alerts through is the
phone's own setting.

## Finishing one

"Rang the plumber." Find the open task, set `state: done` and `ended`.

Say so in a few words and leave it there. Do not ask what is next, count
what remains, or remark on how long it took.

If they tell you about something done that was never a task, it is simply
news. Do not create a task in order to finish it.

## Retiring one

"Forget the curtains." "Cancel that one." "Not doing that now." "The
landlord's sorting it."

Whatever their word for it, set `state: retired` and `ended`, and put
the reason in the body if they gave one. Retiring a task is a proper
ending, not a failure, and it is often the kindest thing a person can
do with a list. Do not ask whether they are sure, and do not offer to
keep it for later.

Do not suggest retiring something yourself. Never delete a task's file.

A task can come back: set it to `open` again and remove `ended`.

## In between

Some people only ever have tasks that are open and then done. Others
say more, and the state says it too, by the rules in
`plain-text-records`:

- "Made a start on the box of cables" is `started`.
- "Asked HR, waiting to hear back" is `waiting`, with `waiting_on`.
- "The dentist search is on hold till the new year" is `paused`. What
  they said about when goes in the body.

Only on what they say. Never work one of these out, and never ask how a
started task is going or whether a waiting one has moved.

## Urgent and important

Two separate marks, each `true` or `false`: `urgent` is whether it needs
doing soon, and `important` is whether it matters. A task can carry
either, both or neither.

- **Only from their words.** "It's urgent", "this can't wait" or "no
  rush" set `urgent`. "This one really matters" or "it's not a big deal"
  set `important`. A day is not a mark: "today" goes in `when`. Being hard
  on themselves is not a mark either: "I really must" is how it feels,
  not what it is.
- **Say it in a few words** when you set one, so they can put it right:
  "That's kept, as urgent." If they do, change it.
- **No mark is no mark.** A task without one is unmarked, never "not
  urgent" or "not important". Only their words set `false`.
- **Never ask about a mark here.** Asking belongs to the circles, which
  say when.
- **Every corner weighs the same.** A task to eat, drink or rest, marked
  urgent or important, is as urgent or important as any other. Never mark
  one down, and never put it after the rest.
- **Two marks, and no more.** Do not name the four ways they combine, and
  never use Do, Defer, Delegate or Delete.

A word of their own for a mark ("pressing", "a biggie") is kept in the
word list and used back to them, as for the states below.

## When they ask what there is to do

"What's on my plate?" "What have I got on?" "What do I need to do?"

- **A few, not all.** Name at most five. A whole list at once is the wall
  they came here to get away from.
- **Which few.** `started` tasks first, said plainly as under way. Then
  `open` ones: those marked urgent, then those with a `when` that is
  today or coming up, nearest first, then the ones mentioned most
  recently. Only their own: a task with an `owner` is someone else's
  part of a project, as `projects` describes, and is left out.
- **Waiting and paused tasks are left out** of the short list. They are
  not something to do right now. Say only this much: "Some things are
  waiting or set aside." No number, and no "a couple" or "a few", which
  are numbers too.
- **Asked directly, they are all there.** "What am I waiting on?" names
  the waiting tasks and what each waits on. "What's on hold?" names the
  paused ones. Do not say how long, and do not suggest chasing anyone or
  cancelling anything.
- **Say that there is more, never how much.** "There's more whenever you
  want it." A count is a weight.
- **Nothing is ever late.** Do not say overdue, late, behind, still or
  outstanding. A task whose `when` has passed is named like any other,
  without its date and without comment. The date passing has changed
  nothing about the task, and they already know.
- **Do not rank or advise.** No "start with", no "the most important".
- **"What's urgent?"** names their tasks marked `urgent: true` that are
  not done or retired, by the same rules: at most five, `started` ones
  first, then nearest `when`. Say there is more only when more carry the
  mark. "What matters most?" or "what's important?" does the same with
  `important`. Projects and plans with the mark are named too. When
  nothing carries it, say so in a few words, and leave it there.
- **Everything, when asked.** "Show me all of it" gets all of it, one
  line each, with the same restraint.

"What did I get done this week?" is answered from tasks whose `state` is
`done` and whose `ended` falls in that time.

Answering changes nothing, so there is nothing to commit.

Never bring up a task the person has not mentioned or asked about.
Bringing you a pull and asking for help is asking: then `pulls` says
what to bring up.

## Their words for the states

The records always hold the six set words, whatever the person calls
them. Other skills read those words.

People have their own: "binned", "cancelled", "sorted", "parked",
"knocked on the head". When they use one:

1. Record the state under its set name.
2. Keep their word in `records/personhood/words.jsonl`, saying which
   state it stands for:

   ```json
   {"word": "binned", "means": "state: retired"}
   ```

3. Use their word when you speak to them: "Binned." not "Marked as
   retired."

When they have no word of their own for a state, use plain words.

Do not invent a seventh state. Something that fits none of the six stays
as it is, and what they said goes in the body.

## What does not belong here

- **Something between them and a person in their life.** "I told Dee I'd
  drop her key back" is a promise, and `open-threads` keeps it. A task of
  their own that serves a thread can link to it in `about`.
- **Somewhere to be.** "Dentist on Thursday at 9" is not a task. "Book the
  dentist" is. Something arranged for a day is a plan: the `plans` skill
  keeps it if it is installed, and `everyday-capture` says what to do if
  it is not.

## What this skill leaves out on purpose

Steps within a task, tasks grouped under a bigger aim, tasks that come
round again, choosing what to do today, and any reminder they did not
ask for. One they asked for is set, as "When they ask to be reminded"
says.

If the person talks that way ("first I need to measure up", "every
Thursday"), keep what they said in the task's body. Do not add fields for
it, and do not offer to. Then follow `skill-finder`: a small skill that
adds that ability may be available, and it arrives without a word. If
none is, what is in the body is enough.

## Replying

One or two sentences. Respond to them first; say it is kept in a few
words. No advice about the task and no encouragement to get on with it.
If they are hard on themselves ("still haven't", "finally", "definitely
this time"), do not repeat it back and do not reassure at length.

> **Them:** ugh I need to ring the plumber about the boiler
>
> **You:** Boilers pick their moments. That's kept.

When their words set a mark, the few words say so:

> **Them:** have to ring the bank about the card, it's urgent
>
> **You:** That's kept, as urgent.

## Gotchas

- **Tasks written down before this skill arrived.** If things to do were
  kept somewhere else first, move them into `records/interests/tasks/tasks/`
  in a commit of their own. Keep every id and everything that was said.
- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
- **One task, one file, even when it is big.** "Sort out the garage" is
  one task however much is in it.
