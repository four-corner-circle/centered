---
name: timeline
description: 4C² Centered's calendar view - the person's life in time, past, present and future - brought together from everything dated that 4C² Centered keeps - where they were, what they did and ate, who they saw, plans, tasks, birthdays, follow-ups. It keeps nothing of its own. Use whenever the person asks what they did or said about a day ("what did I say about the 11th?"), how much time went on something ("how many hours did I put into the spare room last month?"), what is coming up, or what a day looked or looks like; when they ask to fill in a day; whenever they say how long they spent on something; and when they ask to see all this on a calendar of theirs.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.7.1"
  centered-type: interest
---

# Timeline

The timeline is Centered's calendar view: the past, present and future
of the person's life, where everything dated in Centered comes together.

It is completely derived. It keeps no records of its own: each thing it
shows has one home, in the skill that keeps it, and the timeline reads it
from there. Nothing is copied onto it, so nothing has to be kept in step,
and when a record changes, the timeline has changed with it.

Close enough is good enough. No shame, no guilt, no perfect records.

## Where it reads from

Anything in the records with a day or a time is on the timeline. Mostly:

| What | Where it lives |
|---|---|
| Where they were, and the trips between | `locations` |
| Time with people | the personhood log (`shared-moments`) |
| Anything else they did, in their words | the day log, in the personhood log (`everyday-capture`) |
| What they ate and drank | `food` |
| Health, workouts, readings | the logs of the skills that keep them |
| Appointments and arrangements | `plans` |
| Things to do, and things that come round again | `tasks`, `task-rhythms`, `projects` |
| Birthdays and other dates that matter | `people` |
| Follow-ups | `open-threads` |
| Games ahead | `sports-seasons` |

A skill added later that keeps dated lines is on the timeline too, with
no change here.

What Centered keeps for itself stays off it: what was said as a nudge
and when they were worn out, in `personhood/nudges.jsonl`, and what it
offered to make for them, in `personhood/skill-ideas.jsonl`.

To gather a day, or a run of days, use the script. It reads every
record and writes nothing:

```bash
python3 scripts/timeline.py day 2026-12-12 [--to 2026-12-14]
```

Pass the day in, worked out on the person's time. It prints each day's
lines and records in time order, and the birthdays and other dates of
people they know that fall on it: `yearly` for one that comes round, and
`once` for a day in someone's life that does not. A line written later
about an earlier day carries that day in `day`, as `plain-text-records`
says, and is found on that day.

A plan or a named moment that runs over several days is there on its
first day and, unless it was called off or had already ended, on its
last, and on each day between with `goes_on`, such as "day 3 of 7". A
step of a task with a `when` of its own is there as `step`. In a run of
days, one with nothing on it is left out. What is known only by its month
or its year is on no day: it is there once, marked `loose`, under that
month or year.

## A day

Lay it out in time order, in the person's time format, short:

- **Spans** are lines with a start and an end: a stay, a trip, an hour
  on a project. Join pieces that are the same thing; let honest
  overlaps (lunch while working) stand. Round to about a quarter of an
  hour; the records keep the times as they came.
- **Moments** are lines with a time and no end: a meal at 12:04, a
  reading.
- **The day's dated things**: plans, tasks whose day it is, birthdays,
  a day in the life of someone they know, follow-ups, games.
- **A guess**, a line marked `best_guess`, is said as one: "tea with
  Maya at half four, a guess".

Days ahead have no spans, only what is planned or due. A loose date
("sometime in March") is mentioned once, not on every day.

To set a day out in steps, use `spans`. It goes through the day a
quarter of an hour at a time, from when it started for them, joins the
steps that hold the same things into spans, and shows the gaps between
them:

```bash
python3 scripts/timeline.py spans 2026-12-12 [--from 07:15] [--until 21:00]
```

Pass `--from` the time their day started, when the records or the
conversation say it, and for today `--until` the time it is now. Left
out, the steps run from the first thing recorded that day to the last.
A moment, or a plan that has not happened, fills no time: it comes with
the span or gap it falls in. Lines about the day with no time on it come
apart, under `no_time`.

## Asking about a day

Any question about a day is a timeline question: "What did I say about
the 11th?", "Where was I last Tuesday?", "What's on Friday?". Gather the
day and answer from what is there, in their words, in a sentence or a
short list. If nothing was kept for that day, say so in a line, with no
fuss.

"What's coming up?" is answered as `plans` says: a few at most, the plans
and the days in people's lives first, and then a task that has a day.

## Through the day

The timeline writes nothing of its own. What the person says goes to
its home, right then, as `everyday-capture` places it: "just got home"
to `locations`, a meal to `food`, an afternoon with Dee to
`shared-moments`. Where two sources disagree on times, a location export
wins for where they were and when. Say nothing about the timeline in the
reply.

## Time spent, and what it was for

"How many hours did I put into the spare room last month?" For that,
time is kept with what it was for.

- **Time** is a line's `at` and `until`, or `hours` when the person gave
  only an amount ("worked on it for two hours"), as `plain-text-records`
  says.
- **What it was for** is `about`: links to the project, task or plan.
  Time on a task counts toward its project, by the task's `project`.
- **Where the line goes**: time on a project or a task with nobody
  else is a line in the `projects` log, as `projects` says; time with
  someone is a moment in the personhood log, with `about`; a meeting
  arranged for it is a plan, with `about`. Once it has happened, its
  moment links the plan, and the project too only when the plan has no
  end time, so that the time counts once.

When the person says what they spent time on, save it right away where
it belongs, and ask nothing when the link is plain. When it isn't, ask
once, as a choice of the likely projects.

To answer, add it up with the script, which counts a plan only once it
is `done`:

```bash
python3 scripts/timeline.py spent interests/projects/projects/redo-the-spare-room --from 2026-11-01 --to 2026-11-30
```

Answer in a sentence, close enough ("about 14 hours over 6 days"), and
say briefly what it rests on when that helps ("from 5 sessions and a
meeting"). When some of it rests on lines marked `best_guess`, say so:
"about six and a half hours, an hour of it a best guess". What is under
`not_counted` with its `hours` is known only by a month or a year, and
only a part of that was asked for: say it beside the total, "and three
more some time in December". Show the lines only if asked.

What wasn't recorded simply isn't counted, and isn't pointed out: a line
with no time is left out of the total without a word. Never say it fell
short, never ask for it or why it wasn't kept, and never turn the total
into a judgment.

## Gaps

A gap is time no record covers, and it stays one. Never point a gap out
and never ask about one, unless the person asks to fill in a day, or has
called a circle, whose own skill says what to ask. Then set the day out
with `spans`, fill what you can from the records and what they said in
this conversation, save each piece where it belongs, in their words
("I was up at quarter past seven" is up, not woke), and ask about one or
two gaps at most, as a choice where you can. A gap they can't recall
stays a gap.

## On a calendar of theirs

The timeline is shown on a calendar outside the instance only once the
person has asked for it, and never before. That calendar sends what is
on it to a calendar service, so read
[references/the-calendar.md](references/the-calendar.md) when they ask
for it, and whenever it is already on.

Ids, dates, links and commits follow the `plain-text-records` skill. The
timeline commits nothing of its own: each piece is committed by the
skill that keeps it.
