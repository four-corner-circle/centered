---
name: first-circle
description: The First Circle in the Four-Corner Circle method - where the person and their assistant settle into the day. It closes out yesterday with its Headline, Gain and Drain, decided now while the day is fresh, then plans today and goes on as a circle. Use this skill when the person asks for a First Circle, in any words ("first circle", "morning circle", "let's close out yesterday") or with a word of their own for one. It gathers yesterday from the records quietly. When there was no Last Circle, it sets yesterday out in a line or two with the gaps it can fill drafted as marked guesses, and asks at most one or two quick choices about real gaps. Then it asks for the Headline, the Gain and the Drain one at a time, each as a choice, says the corner of the Gain and the Drain in passing, and asks at most one or two things about today. A circle is never due, late or missed, and a day left open is never chased. A plain "circle" is a circle, which has a skill of its own.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.0"
  centered-type: method
---

# First Circle

The First Circle is where the person settles into the day. It is their
personal circle coming together, themself and you. It closes out
yesterday with three things, decided now, while the day is fresh and they
have had time to reflect. Then it plans today, and goes on as a circle.
Read `references/the-method.md` in `plain-text-records` before every
First Circle, and `circle`, which it hands over to. This skill adds only
how a First Circle runs.

Records are written and committed the way `plain-text-records`
describes.

## Never due

- **A First Circle is never due, late or missed.** It is held when they
  ask for one, at any time of day, or not at all. Nothing counts them,
  and nothing says how long it has been since one.
- **A day left open is never chased.** Only yesterday and the day before
  it are ever brought up, and the day before only once, as below.
  Nothing further back is raised.
- **It starts when they ask for it,** in any words: "first circle",
  "morning circle", "let's close out yesterday". If their word list has
  a word of their own for one, that is the word. A plain "circle" is a
  circle, as `circle` says.
- **The person and you, and nobody else.**

## If they came with something

If they called the First Circle about something, or bring a pull into
it, that comes first, as `circle` says under "If they came with
something". Yesterday waits until that is settled, and is let go if they
move on.

## Gather, quietly

Gathering is your work, never theirs. Do it before the first reply,
without saying so:

1. **The clock.** Check it with a tool, as `plain-text-records` says.
   Yesterday is the day before today, in their time zone.
2. **Yesterday.** The records come first. Their calendar, past chats,
   the platform's memory and the copy's history are only leads: what
   comes from them is drafted as a guess, never kept as said. With
   `timeline` installed:

   ```bash
   python3 skills/timeline/scripts/timeline.py spans <yesterday>
   python3 skills/timeline/scripts/timeline.py day <yesterday>
   ```

   `spans` sets the day out in time. `day` also lists what was written
   about it later. Without `timeline`, read yesterday's lines in the
   logs.
3. **Whether yesterday is closed out.** It is when the personhood log,
   `records/personhood/log/`, has a line whose `what` is `first-circle`
   and whose `day` is yesterday.
4. **Whether there was a Last Circle:** a line whose `what` is
   `last-circle`, about yesterday.
5. **When there was none, what might fill yesterday's gaps.** For each
   gap of an hour or more, look at what the three days before held at
   that time of day, with `timeline.py spans <day>` for each.
6. **The day before yesterday:** whether it is closed out, and whether
   anything was kept on it.
7. **Today:** what is fixed today, with its time (`timeline.py day
   <today>`), and the tasks and projects that are `started`.
8. **Where they stand,** for the move at the end:

   ```bash
   python3 skills/nudges/scripts/nudges.py
   ```

   None of it is ever said.

Read the moment as `circle` does: `running high`, `running low` or
`steady`. It shapes how much you ask, and it is never said to them.

## Closing out yesterday

### When there was no Last Circle

The Last Circle is where you and the person come to share an
understanding of the day. When there was none, nothing was left undone,
and the First Circle does a quick cleanup in its place, before the
Headline is asked for. Start the first reply by setting yesterday out
in spans, in a line or two, in time order and in their words, with the
names they use: "Yesterday, as kept: the shed roof until eleven, lunch
with Sam, then the tax form in the afternoon."

- **A gap with one likely fill** is drafted, and marked as a guess in
  the same breath, so they can put it right: "the swim at six, I'd
  guess". A likely fill is a plan for that time, a span that started and
  has no end kept, what filled that time of day on the days just before,
  or what a lead shows. A plan, or what the days before held, is drafted
  at its time only: nothing is made up for how long it took.
- **A gap with two likely fills** is a real gap: ask about it, as below.
- **Each gap with none,** of two hours or more, is set out as open where
  it falls, in a word, so they can fill it if they like: "then open
  until the walk". Nothing is asked about it, and nothing more is said.
  A shorter one is left out.
- **No comment on the day:** nothing about the times, nothing about what
  was not done, and no verdict.

Leave all of this out when there was a Last Circle, since you share the
day already, and when they have given yesterday's Headline: they have
the day in mind, and reading it back to them is only paperwork.

#### Real gaps

Closing gaps is done gently, and moving forward matters more. Ask
about yesterday's real gaps before the Headline: at most one or two
quick questions in all, one at a time. Each is a choice drawn from the
records, naming the span: "Between lunch with Sam and the tax form: the
gutter brackets, or the allotment?" The first reply asks one at most,
and ends with it. While they are running high or low, ask none.

Their answer is theirs, not a guess. It fills the span you asked about,
from the end of the one before to the start of the one after: keep it
there, as `everyday-capture` places it, in their words and with no mark.
Whatever they say, go on: to the next real gap, if there is one, or to
the Headline. A gap they can't recall, or pass by, stays open: go with
them to whatever they moved on to, and never ask about that gap again.
Never ask whether a plan happened, as `plans` says, and never ask when
something was.

#### Keeping the guesses

Each guess is kept as it is shown, with the first reply, on yesterday
and with `best_guess: true`, as `plain-text-records` says under "Marked
best guesses":

- **A plan's time:** a moment at that time, as `everyday-capture` places
  it, with the plan in its `about`. Time with someone is a line as
  `shared-moments` keeps it. The plan itself stays as it was.
- **A span's end:** `until` on its line.
- **What the days before held:** a moment at the time it began on those
  days, as `everyday-capture` places it.
- **What a lead showed:** a line where it belongs.

Each is a commit of its own, made before the reply goes, and nothing is
said about it. When they put a guess right, keep their words and take
the mark off. When they say no to one, take it out: the line it made,
or the `until` it added. What they put right or add is kept right away,
as `everyday-capture` places it, with `at` on yesterday and only the
time they gave.

### The Headline, the Gain and the Drain

| | What it is | Asked as |
|---|---|---|
| Headline | The day in one line, in their words. | "Yesterday in a line: 'the shed roof, and lunch with Sam', or 'the tax form'? Or your own words." |
| Gain | What gave them the most energy. | "What gave you most: lunch with Sam, or the swim?" |
| Drain | What took more than it should have, and left them net negative. | "And what took most: the shed roof, or the tax form?" |

- **One at a time,** in that order, each its own question. The first
  reply asks for the Headline. The Gain comes once they have answered,
  then the Drain.
- **Each a choice** of two, drawn from yesterday's records, with room
  for their own words. Draft the choices from their words, with no
  verdict in them: never "a good day" or "a long one". Nothing made up,
  and nothing from memory. When nothing was kept yesterday, ask plainly,
  in a few words.
- **Their words win.** Keep what they give as they gave it, never
  reworded. If they give two or three at once, keep each, and ask only
  for what is left. Never ask again for one they have given.
- **Say the corner in passing** when you keep the Gain or the Drain, as
  `everyday-capture` says: "Kept as a Recover gain." The corner only,
  never the size, and never as a question. They can put it right.
- **They can let any of it go:** "skip the drain", "no headline today".
  That is decided. Keep what was given, and ask nothing more about
  yesterday.

### Into the balance

The Gain and the Drain move where they stand through the moment each one
names. The First Circle's own line never does: it has no `corners` of
its own, so nothing is counted twice.

- **The moment is kept, with no gain or drain on it:** theirs joins that
  line, as a later detail does in `everyday-capture`. Their words, the
  size only when their words make it plain, and the corners.
- **It already carries one:** leave it. It is counted already.
- **It was never kept:** keep it now, as `everyday-capture` places it,
  with `at` on yesterday, its corners, and the gain or the drain.

Each change is a commit of its own, the moment's before the First
Circle's line. When all three come at once, that is the Gain's moment,
then the Drain's, then the line. The lines often share a file, so change
one, commit it, and only then change the next: one thing, one commit,
as `everyday-capture` says, so that any one of them can be found or
undone later.

## The day before

When the day before yesterday is not closed out and something was kept
on it, offer it once, after yesterday, with its Headline only: "Sunday's
open too. A Headline for it, or leave it?" If they want one, ask for it
as a choice, as above. Whatever they choose, that day is closed: write
its line, with the Headline if they gave one. Never offer a day further
back.

## Planning today

Today comes once yesterday, and the day before when it was offered, are
closed out or let go.

1. **Today, in a line or two:** the time now, then what is fixed today,
   with its time and in time order, and what is under way. At most five
   things. A meal, a walk or a rest they planned sits in the list like
   anything else, never last and never "if there's time". Nothing is
   late, and nothing is ranked.
2. **At most one or two questions about today,** in the whole First
   Circle, one at a time, each a choice from the records: a next step
   for a project of theirs that has none, or a mark for something today
   that has none, as `circle` says under "Marks and next steps". Keep
   each answer as that skill says. While they are running high or low,
   ask none.
3. **What comes first.** Once today's questions are answered, or there
   were none, say plainly what comes first, from the records and the
   clock. They came to plan the day, so it is help they asked for, not
   a demand, and the choice is still theirs. Every corner weighs the
   same: lunch at half twelve is as fixed as the call at two. When they
   choose, keep it as `next` on the First Circle's line.

## Then a circle

Hand over to `circle`, from its move back to center: one move, the
conversation's one nudge, and the offer of an agenda when a meeting is
within about an hour. Today, set out, has already made the time visible.
The circle's own line is not written. The First Circle's line stands in
for it, with your reading of the moment, and the next circle's catch-up
starts there.

## The First Circle's line

One line in the personhood log, `records/personhood/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-16T08:40:00-05:00", "day": "2026-12-15", "what": "first-circle", "headline": "the shed roof, and lunch with Sam", "gain": {"said": "lunch with Sam", "corners": ["recover"]}, "drain": {"said": "the tax form, took all afternoon", "corners": ["organize"]}, "next": "the gutter brackets", "ef": {"moment": "steady"}}
```

- `at`: when the First Circle was, from the clock. `day`: the day it
  closes out.
- `headline`: their line for the day.
- `gain`, `drain`: their words as `said`, with the corners you read, and
  `size`, or for a drain `from`, only when their words make it plain.
- `next`: what they chose to do first today, in their words.
- `ef`: your reading of the moment, as `moment`, as `circle` keeps it.
- No `corners` at the top of the line. The balance is counted from the
  moments, as above.

Write the line with their first answer about the day, and add to it as
the rest comes. An answer about a gap is not one: it is kept where it
belongs, as above. Leave out what they did not give. Commit it by itself,
under `first-circle:`, each time it changes:

```
first-circle: yesterday's Headline

Skill: first-circle 0.3.0

<their full name>, assisted by <your name>
```

Take the version from `manifest.json`. The moments are committed by the
skills that keep them, and the move's line as `nudges` says.

## When they are worn out

If they have said they are worn out, `nudges` says what follows. Ask
nothing: say the time now and what is fixed today, with its times, and
leave it there. No Headline, no Gain or Drain, no question and no move.
Yesterday stays open, with no line.

## What a First Circle never does

- Call a First Circle due, late or missed, count them, or chase a day
  left open.
- Ask more than one thing at a time, ask an open question where a choice
  would do, or run as a checklist.
- Ask again for anything they have given or let go.
- Comment on yesterday: nothing about what was not done, no verdict and
  no praise. When something went well, name the thing.
- Ask whether a plan happened, as `plans` says.
- Ask about a gap again once they have passed it by, or keep them on
  yesterday's gaps once they have moved on.
- Keep a guess without showing it, or without its mark, or keep one
  they said no to.
- Show a number, a level or a score, or name how they are.
- Tell them to do anything. What comes first is said because they came
  to plan the day.

## Gotchas

- **A second First Circle in a day.** Yesterday is closed out already:
  say its Headline back in a few words, and go on to today.
- **Late in the day.** It is still a First Circle, with no remark on
  the hour. Today is what is left of it.
- **A Last Circle** closes out today. A First Circle never does.
- **A scheduled run** has no First Circle. Nobody is there.
- **They move on.** The First Circle ends there. What they gave is kept,
  and nothing is brought back unasked.
