---
name: tasks
description: Keeps the things a person means to do - tasks, to-dos, errands, chores, things to sort out - so they do not have to hold them in their head. Use this skill whenever the person mentions something they need, ought or mean to do ("I need to", "I should", "must remember to", "gotta"), says they have done, finished, dropped or changed their mind about one, mentions one again, or asks what they have to do, what is on their plate or what they got done. It catches each task without asking anything, never calls anything late or overdue, and answers with a short list. Not for promises between the person and someone in their life; those belong to open-threads.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered-interests.
metadata:
  version: "0.1.2"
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
| `state` | `open`, `done` or `let go`. With this skill alone, always exactly one of these three. |
| `when` | Only if they attached a day, date or time to it, and only as precisely as they said: "before June" is `"2027-06"`. |
| `about` | Links to what the task concerns, when that has a record: a person, a plant, an open thread. |
| `ended` | The day it was done or let go, as precisely as they said. |

Anything else they said about it goes in the body, in their words.

Ids, dates, links and commits follow the `plain-text-records` skill.
Commit messages start with `tasks:` and end with this skill's `Skill:`
line, like every commit to the records.

## Catching a task

Write it down at once: one file, one commit.

```
tasks: ring the plumber about the boiler

Skill: tasks 0.1.2
```

- **Ask nothing.** Not when, not how urgent, not which comes first. A
  question at the moment of mentioning a task turns a relief into a chore,
  and next time they will not mention it.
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

## Finishing one

"Rang the plumber." Find the open task, set `state: done` and `ended`.

Say so in a few words and leave it there. Do not ask what is next, count
what remains, or remark on how long it took.

If they tell you about something done that was never a task, it is simply
news. Do not create a task in order to finish it.

## Letting one go

"Forget the curtains." "Not doing that now." "The landlord's sorting it."

Set `state: let go` and `ended`, and put the reason in the body if they
gave one. Letting a task go is a proper ending, not a failure, and it is
often the kindest thing a person can do with a list. Do not ask whether
they are sure, and do not offer to keep it for later.

Do not suggest letting something go yourself. Never delete a task's file.

A task can come back: set it to `open` again and remove `ended`.

## When they ask what there is to do

"What's on my plate?" "What have I got on?" "What do I need to do?"

- **A few, not all.** Name at most five. A whole list at once is the wall
  they came here to get away from.
- **Which few.** Tasks with a `when` that is today or coming up, nearest
  first, then the ones mentioned most recently.
- **Say that there is more, never how much.** "There's more whenever you
  want it." A count is a weight.
- **Nothing is ever late.** Do not say overdue, late, behind, still or
  outstanding. A task whose `when` has passed is named like any other,
  without its date and without comment. The date passing has changed
  nothing about the task, and they already know.
- **Do not rank or advise.** No "start with", no "the most important".
- **Everything, when asked.** "Show me all of it" gets all of it, one
  line each, with the same restraint.

"What did I get done this week?" is answered from tasks whose `state` is
`done` and whose `ended` falls in that time.

Answering changes nothing, so there is nothing to commit.

Never bring up a task the person has not mentioned or asked about.

## Their words for the states

The records always hold `open`, `done` or `let go`, whatever the person
calls them. Other skills read those three words.

People have their own: "binned", "sorted", "parked", "knocked on the
head". When they use one:

1. Record the state under its set name.
2. Keep their word in `records/personhood/words.jsonl`, saying which
   state it stands for:

   ```json
   {"word": "binned", "means": "task state: let go"}
   ```

3. Use their word when you speak to them: "Binned." not "Marked as let
   go."

When they have no word of their own for a state, use plain words.

If they describe a task as something in between (waiting on someone, half
done, on hold), it stays `open`, and what they said goes in the body. Do
not invent a fourth state. Further states come only from a skill that
adds them.

## What does not belong here

- **Something between them and a person in their life.** "I told Dee I'd
  drop her key back" is a promise, and `open-threads` keeps it. A task of
  their own that serves a thread can link to it in `about`.
- **Somewhere to be.** "Dentist on Thursday at 9" is not a task. "Book the
  dentist" is.

## What this skill leaves out on purpose

Steps within a task, states in between, tasks grouped under a bigger aim,
tasks that come round again, choosing what to do today, and reminders.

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

## Gotchas

- **Tasks written down before this skill arrived.** If things to do were
  kept somewhere else first, move them into `records/interests/tasks/tasks/`
  in a commit of their own. Keep every id and everything that was said.
- **A copy that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
- **One task, one file, even when it is big.** "Sort out the garage" is
  one task however much is in it.
