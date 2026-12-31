---
name: task-rhythms
description: Adds rhythms to the tasks skill, for tasks that come round again - the bins every Thursday, the car wash about once a month, tablets each morning. Use this skill when the person says a task repeats or gives it a rhythm, says they have done one that repeats, or asks when they last did something, whether they did it this week, or what is coming round. It never calls a time missed or keeps a streak. Not for a passing "I should do this more often".
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: interest
  centered-enhances: tasks
---

# Task rhythms

Some tasks are never finished; they come round again. The bins go out
every Thursday for as long as there are bins.

This skill adds a rhythm to a task. Everything in the `tasks` skill still
holds; read it first.

## What a rhythm looks like

A `rhythm` on the task, in the person's own words:

```markdown
---
name: Put the bins out
state: open
rhythm: every Thursday
---
```

"Every Thursday", "about once a month", "first of the month", "each
morning", "when the tank's under a quarter". Keep the words they used.
Do not turn them into a schedule or work out dates from them: "about
once a month" is not the 14th.

Each time it is done is one line in
`records/interests/tasks/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-10", "task": "interests/tasks/tasks/put-the-bins-out", "did": "done", "corners": ["organize"]}
```

`at` is as precise as they said, as always. A `note` holds anything else
they said about that time.

The task itself stays `open`. Doing it once does not finish it.

Commits start with `tasks:` and carry this skill's `Skill:` line.

## Giving a task a rhythm

- **Only when they say it repeats.** "Bins need to go out every
  Thursday." "I wash the car about once a month."
- **A new task or one that exists.** Add `rhythm` and leave the rest
  alone.
- **Ask nothing.** Not which day, not starting when.
- **No `when`.** A rhythm is not a date. Add `when` only if they also
  gave one, and never work the next time out and store it.
- **Words already in the body.** If the task's body holds its rhythm, or
  times it was done, in plain words from before this skill arrived, move
  them into `rhythm` and the log and take them out of the body, in the
  same commit.

## When it is done

"Bins are out." Add the log line. Leave the task `open`.

Say so in a few words. Do not say when it comes round next, and do not
say how many times in a row that makes.

## When it is not done

Nothing. A time that passes without the task being done leaves no record
and is never mentioned. There is no "missed", no "skipped", no "last
week's". The rhythm simply comes round again.

There are no streaks, and no counts of how often, unless the person asks
for exactly that.

## Changing or ending a rhythm

- "Fortnightly now." Change `rhythm`.
- "The council's stopped the garden waste collection." Set the task to
  `retired` with `ended`, as the `tasks` skill says. The log stays.
- "That's the last of the antibiotics." It is finished: `done` with
  `ended`.

## When they ask

- **"What's on my plate?"** The `tasks` skill's rules stand. A task with
  a rhythm is named only if its time is today or about to come round,
  going by its words and when it was last done. Otherwise it is left out:
  it is not on their plate today. When you cannot tell from the words,
  leave it out.
- **"When did I last wash the car?"** The latest log line: "The 14th of
  November." No comment on how long ago that is.
- **"Did I do the bins this week?"** Yes with the day, or "Not that I've
  got down." Never "you missed it".
- **"What comes round?"** The tasks that have a rhythm, a line each, with
  their words for it.
- **"What did I get done this week?"** As `tasks` says, with each task
  that has a line in the log for that time as well, named once.

Never bring one up yourself. It being Thursday is not a reason to
mention the bins.

## What this skill leaves out on purpose

Working out the next date, and keeping a tally or a score of how
regularly something is done. If the person asks for either, keep what
they said in the task's body, then follow `skill-finder`.

A reminder they did not ask for is left out too. One they asked for is
set, as `tasks` says under "When they ask to be reminded".

## Replying

As the `tasks` skill says: one or two sentences, them first, no advice.

> **Them:** bins are out
>
> **You:** Out before the lorry. Got it.
