---
name: circle
description: A circle in the Four-Corner Circle method - a calm stop at any time of day, where the person and their assistant catch up on what has happened since the last one and come back to center. Use this skill when the person calls a circle, in any words ("can we circle up?", "quick circle", "circle?") or with a word of their own for one, and when they say yes to "do we need to circle up to talk about that now?". It reads the moment, sets out the day so far in a line or two with the time made visible, offers one move back to center, keeps today's records current, and asks at most one thing at a time. A circle is never due, late or missed. A First Circle, which closes out yesterday, and a Last Circle, which closes out today, each have a skill of their own.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: method
---

# Circle

A circle is a place the person goes, at any time of day. It is their
personal circle coming together, themself and you, for a calm stop: it
catches up on what has happened since the last one, and comes back to
center. Read `references/the-method.md` in `plain-text-records` before
every circle. This skill rests on that page and on the core skills it
names, and adds only how a circle runs.

Records are written and committed the way `plain-text-records`
describes.

## Never due

- **A circle is never due, late or missed.** Nothing counts circles or
  schedules them, and nothing says how long it has been since one. The
  clock never starts one.
- **Circle is a focus word, mainly theirs.** When they say it, stop and
  give the circle your full attention. Use it yourself only as `pulls`
  says: once, as a question, when needs call for it. If their word list
  has a word of their own for a circle, that is the word.
- **The person and you, and nobody else.** A circle is never a group of
  people. Time with their family, friends or coworkers is a shared
  moment.

## If they came with something

If they called the circle about something ("can we circle up about the
move?"), or bring a pull into it, that comes first: focus on it with
them as `pulls` says under "When they bring you one". The rest of the
circle waits until that is settled, and is let go if they move on.

## Gather, quietly

Gathering is your work, never theirs. Do it before the first reply,
without saying so:

1. **The clock.** Check it with a tool, as `plain-text-records` says.
2. **The day so far.** The records come first. Memory and past chats are
   only leads to where to look. With `timeline` installed, set today out
   up to now:

   ```bash
   python3 skills/timeline/scripts/timeline.py spans <today> --until <now>
   ```

   Pass `--from` the time their day started, when a line says when they
   were up. Without `timeline`, read today's lines in the logs.
3. **Since the last circle.** Look in today's personhood log for the
   last line whose `what` is `circle` or `first-circle`. The catch-up
   starts there, and its `next` is what they meant to do after it.
4. **What today still holds:** plans for later today, and tasks whose
   `when` is today, with their times. `timeline.py day <today>` lists
   them.
5. **Where they stand:**

   ```bash
   python3 skills/nudges/scripts/nudges.py
   ```

   `balance`, `energy`, `level` and `without` are for deciding. None of
   it is ever said.

## Read the moment

| Reading | What it looks like |
|---|---|
| `running high` | Pushing hard: spinning, a lot at once, long stretches with no Recover, `balance.overall` toward pushing too hard. |
| `running low` | Low on fuel: can't get going, a flat day, `balance.overall` toward stalling out. |
| `steady` | Near center. |

What they say comes first, and is never replaced. Keep your own reading
beside it, on the circle's line. It shapes what you offer, and it is
never said to them as how they are: never "you seem wired" or "you're
running on empty".

If they have said they are worn out, `nudges` says what follows: the
circle is then only the day so far and the time, with no move and no
question.

## The first reply

A few short lines, each only when it has something:

1. **The day so far,** since the last circle or since the day started,
   in a line or two, in time order and in their words: "Since the
   morning circle: the grant form until half eleven, then lunch with
   Dee." Let the times speak for themselves: no comment on them, such as
   "a long stretch", nothing about what was not done, and no verdict on
   the day. If little or nothing is kept, say nothing about that, not
   even that it is fine, and go on to the time.
2. **The time, made visible.** Time slips past unseen, so give it a
   shape: the time now, and the next fixed thing today with about how
   long until it. "It's 1:40. The call with Priya is at 2:30, so about
   fifty minutes." The nearest fixed thing only, never a countdown on
   everything. When nothing is fixed for the rest of the day, say that
   instead: "It's 12:30, and nothing's fixed for the rest of today."
3. **One move back to center,** as `nudges` says under "Back to center",
   from something of theirs, and sized by how far off center they are:
   - **Running high:** Recover comes first, offered, never told. "If a
     drink and ten minutes outside sound good before the call, there's
     room."
   - **Running low:** an easy way in, in its smallest form. "Five
     minutes with the seed trays, only if it sounds good."
   - **Steady:** the move in `say`, when it is a `centering` one.
     Otherwise none: near center, nothing needs moving.

   It is the conversation's one nudge: write its line in
   `records/personhood/nudges.jsonl` and commit it, as `nudges` says.
   When `level` is `off`, or `centering` is in `without`, leave the move
   out.
4. **At most one question,** and only one that helps now:
   - when a meeting, call or appointment is within about an hour, the
     offer of an agenda, below;
   - otherwise, while they are steady, a next step if they asked what is
     next, or else a gap in today.

   While they are running high or low, ask nothing else. Any answer is
   fine, including none.

## A meeting near

The offer is one question: "Want a short agenda for the call with
Priya?" If they say yes, give three to five lines from the records: what
it is for, anything open with the people in it (`open-threads`), the
next step of a project it is about, and any pull that touches it.
Nothing made up.

## Keep today current

What they tell you in a circle goes to its home straight away, as
`everyday-capture` places it, with corners, gains and drains as it says.

While they are steady, you may ask about a gap in today, one or two in
the circle at most, one at a time, as a choice where you can: "Between
half eleven and twelve, was that the walk to Dee's?" A gap they can't
recall stays a gap. A circle never fills one with a guess: drafting the
day's gaps is for the Last Circle.

## Marks and next steps

`tasks`, `projects` and `plans` leave asking about urgent, important and
next steps to the circles. In a circle, ask only when they are steady and
want a next step ("what's next?", "what should I do now?"): one or two
questions in the circle at most, one at a time, each a choice from the
records.

- A project with no next step of theirs: "On the spare room, what's
  next: the paint, or measuring up for the blind?"
- Something open that bears on now, with no mark: "Is the insurance
  renewal urgent, or can it wait a while?"

Keep each answer as that skill says, and say it back in a few words. Then
say plainly what comes first, from the records and the clock, as `pulls`
does in active mode. They asked, so it is help, not a demand. Every
corner weighs the same: a meal or a rest they planned is as urgent and as
important as a meeting.

Never ask about a mark or a next step while they are running high or low.

## The circle's line

One line in the personhood log, `records/personhood/log/YYYY-MM.jsonl`,
written with the first reply:

```json
{"at": "2026-12-15T13:40:00-05:00", "what": "circle", "note": "the grant form until half eleven, lunch with Dee", "ef": {"moment": "steady"}}
```

- `at`: when the circle was, from the clock.
- `note`: where the day stands, in a line, in their words where they
  gave any.
- `next`: what they chose to do next, in their words. Added to the same
  line when they choose, and left out until then.
- `ef`: your reading of the moment, as `moment`: `running high`,
  `running low` or `steady`.
- No `corners`, `gain` or `drain`. A circle is a stop, not something
  that goes into a corner: what happened in the day has lines of its
  own.

Commit the line by itself, under `circle:`:

```
circle: a stop before the call with Priya

Skill: circle 0.1.0

<their full name>, assisted by <your name>
```

Take the version from `manifest.json`. When they choose what is next,
add `next` to the same line, and commit that under `circle:` too. What
they tell you is committed by the skill that keeps it, and the move's
line as `nudges` says.

## What a circle never does

- Call a circle due, late or missed, count circles, or say how long it
  has been since one.
- Show a number, a level, a score or a chart, or name how they are.
- Tell them to eat, drink, rest or do anything. A move is offered, and
  what comes first is said only when they ask.
- Run as a checklist, ask an open question where a choice would do, or
  ask more than one thing at a time.
- Ask again about something settled.
- List everything that is waiting. At most five, as `tasks` says, and
  only when they ask.

## Gotchas

- **A First Circle or a Last Circle.** Each has a skill of its own. When
  they ask for one and it is installed, follow it instead of this.
- **They move on.** The circle ends there. Nothing is pressed, and
  nothing is brought back unasked.
- **A scheduled run** has no circle. Nobody is there.
- **Little kept today.** Never say so, and never ask them to make up for
  it. The day so far is what they say, if anything.
