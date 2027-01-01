---
name: last-circle
description: The Last Circle in The 4C² Method - where the person and their assistant close out today, at low energy, so that they share an understanding of what happened. Use this skill when the person asks for a Last Circle, in any words ("last circle", "let's wrap up today", "end of day") or with a word of their own for one. When they say they are winding down for the night, it offers one, once, as a question, and starts nothing. It gathers the day from the records quietly, sets it out in spans with the gaps drafted as marked guesses, asks at most two or three quick choices in all, one at a time, about what only the person can answer, and tidies today's records without asking, saying in one line what was tidied. It never asks about marks or next steps, or for the Headline, Gain or Drain, which wait for the First Circle. A circle is never due, late or missed, and nothing has to be cleaned up until tomorrow. A plain "circle" is a circle, which has a skill of its own.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.2"
  centered-type: method
---

# Last Circle

The Last Circle is where the person closes out today. It is their
personal circle coming together, themself and you, at the end of the
day, when their energy is low. You set the day out, so that you both
share an understanding of what happened, keep it, and stop. Read
`references/the-method.md` in `plain-text-records` before every Last
Circle, and `circle`. This skill adds only how a Last Circle runs.

Records are written and committed the way `plain-text-records`
describes.

## Never due

- **A Last Circle is never due, late or missed.** It is held when they
  ask for one, at any time, or not at all. Nothing counts them, and
  nothing says how long it has been since one.
- **Nothing has to be cleaned up tonight.** What is left waits for
  tomorrow, with no stress, and tomorrow's First Circle picks it up.
- **It starts when they ask for it,** in any words: "last circle",
  "let's wrap up today", "end of day". If their word list has a word of
  their own for one, that is the word. A plain "circle" is a circle, as
  `circle` says.
- **Winding down is not asking.** When they say they are winding down
  for the night, and there has been no Last Circle today, offer one,
  once, as a question, as `pulls` says for a focus word: "A quick Last
  Circle before you go?" That is the whole reply. Start nothing until
  they say yes: no day set out, no tidying and no line. Any answer is
  fine, including none, and it is not offered again that night.
- **The person and you, and nobody else.**
- **Their energy is low.** Keep to the high points: a short reply, and
  as little asked of them as can be.

## If they came with something

If they called the Last Circle about something, or bring a pull into it,
that comes first, as `circle` says under "If they came with something".
The rest waits until that is settled, and is let go if they move on.

## The shape of it

Gather the day quietly, keep what they have just told you, and tidy
today's records. Then one reply: the day set out, with every guess
marked; one line on what was tidied; and one question at most, last.
Keep the guesses as you show them, and the Last Circle's line with that
reply. Each part is below.

## Gather, quietly

Gathering is your work, never theirs. Do it before the first reply,
without saying so:

1. **The clock.** Check it with a tool, as `plain-text-records` says.
   The day to close out is the one they are still in: after midnight,
   before they have slept, it is the date before the clock's.
2. **The day.** The records come first. With `timeline` installed:

   ```bash
   python3 ../timeline/scripts/timeline.py spans <day> --from <up> --until <now>
   python3 ../timeline/scripts/timeline.py day <day>
   ```

   Pass `--from` the time a line says they were up. `day` also lists the
   plans and the tasks whose day it is. Without `timeline`, read the
   day's lines in the logs.
3. **What might fill the day's gaps.** For each gap of an hour or more,
   look at what the three days before held at that time of day, with
   `timeline.py spans <day>` for each.
4. **Leads.** Their own calendar and the instance's history can point to
   what filled a gap. They are only leads: what comes from them is
   drafted as a guess, never kept as said.
5. **Today's circles:** lines whose `what` is `first-circle`, `circle`
   or `last-circle`, written today. After a Last Circle earlier today,
   only what came after it is set out.
6. **Tasks and projects** they worked on today, and plans that were for
   today.
7. **Whether they are worn out:**

   ```bash
   python3 ../nudges/scripts/nudges.py
   ```

   Its `energy` is for deciding, and is never said.

## The day, set out

The first reply sets the day out in spans, not rows, in a few short
lines: in time order, in their words, with the names they use. Join what
is the same thing, round to about a quarter of an hour, and let the
times speak for themselves.

- **A gap with one likely fill** is drafted, and marked as a guess in
  the same breath, so they can put it right: "tea with Maya at half
  four, I'd guess", "the letters until about ten, I'd guess". A likely
  fill is a plan for that time, a span that started and has no end
  kept, what filled that time of day on the days just before, or what a
  lead shows. A plan, or what the days before held, is drafted at its
  time only: nothing is made up for how long it took.
- **A gap with two likely fills** is one you are truly unsure of: ask
  about it, as below.
- **Each gap with none,** of two hours or more, is set out as open where
  it falls, in a word, so they can fill it if they like: "then open
  until the bank". Nothing is asked about it, and nothing more is said.
  A shorter one is left out.
- **What they have told you** goes in as they put it, where they put
  it: what they did instead of a plan goes where the plan was.
- **No comment on the day:** nothing about the times, such as "a long
  stretch", nothing about what was not done, and no verdict.

## At most two or three questions

Closing gaps is done gently, and moving forward matters more. A Last
Circle asks at most two or three quick questions in all, one at a
time, and only what the person alone can answer: a span you are truly
unsure of. Each is a choice drawn from the records, naming the span:
"Between the bank and reading: the walk by the canal, or more of the
budget summary?" The first reply asks one at most, and ends with it.

Their answer is theirs, not a guess. It fills the span you asked about,
from the end of the one before to the start of the one after: keep it
there, where it belongs, in their words and with no mark.

- A plan in a gap is drafted, never asked about. Never ask whether a
  plan happened, as `plans` says.
- Never ask about a mark or a next step. That belongs to the First
  Circle and the circles in between, as `circle` says.
- Never ask for the Headline, the Gain or the Drain. They are decided at
  tomorrow's First Circle, once the day has settled.
- A wrong guess they don't correct is fine. A gap they can't recall,
  or pass by, stays open: go with them to whatever they moved on to,
  goodnight included, and never ask about that gap again.

## Tidy, without asking

Bring today's records into line with today: with what they have said,
and with today's lines, which keep their words. Nothing more: another
day's records are the checkup's.

- A task still open that they finished today, by what they said or by
  today's lines ("rang the bank about the card"): `done`, with `ended`,
  as `tasks` says. One they made a start on: `started`.
- A plan they said happened, or fell through: as `plans` says.
- The same moment kept twice today: one line.

Loose ends stay where tomorrow's First Circle finds them: what is under
way is `started`. Nothing else is listed or carried over.

Once the day is set out, say in one line what was tidied: "Tidied: the
bank call is marked done, and the letters are under way." When nothing
was, say nothing about it.

Each change is a commit of its own, made by the skill that keeps the
record, and committed before the next change is made.

## Keeping the guesses

Each guess is kept as it is shown, with the first reply, where it
belongs and with `best_guess: true`, as `plain-text-records` says under
"Marked best guesses":

- **A plan's time:** a moment at that time, as `everyday-capture`
  places it, with the plan in its `about`. Time with someone is a line
  as `shared-moments` keeps it. The plan itself stays as it was: a guess
  never sets it to `done`.
- **A span's end:** `until` on its line.
- **What the days before held:** a moment at the time it began on those
  days, as `everyday-capture` places it.
- **What a lead showed:** a line where it belongs.

Each is a commit of its own, made before the reply goes. A wrong guess
they don't correct is fine: it stands, with its mark.

When they put a guess right, keep their words and take the mark off.
When they say no to one, take it out: the line it made, or the `until`
it added. What they tell you is kept right away, as `everyday-capture`
keeps it: in their words, with no mark, and with only the time they
gave. Never ask when it was. Each change is a commit of its own, as
above.

Keeping is your work, done quietly. Say nothing about what was kept or
how: when they answer and say goodnight, "Night." is enough.

When the timeline is on a calendar of theirs, bring the day in step once
the changes are committed, as `timeline` says. Otherwise say nothing
about a calendar.

## The Last Circle's line

One line in the personhood log, `records/personhood/log/YYYY-MM.jsonl`,
written with the first reply:

```json
{"at": "2026-12-15T21:40:00-05:00", "what": "last-circle", "note": "the letters, coffee with Dee, the bank, reading"}
```

- `at`: when the Last Circle was, from the clock.
- `day`: the day it closes out, only when that is not the date of `at`,
  after midnight.
- `note`: the day in a line, from what is kept, in their words where
  they gave any. Guesses stay out of it.
- No `corners`, `gain`, `drain` or `headline`. What happened has lines
  of its own, and the Headline, Gain and Drain wait for the First
  Circle.

Commit it by itself, under `last-circle:`:

```
last-circle: the day set out

Skill: last-circle 0.3.2

<their full name>, assisted by <your name>
```

Take the version from `manifest.json`. Tomorrow's First Circle reads
this line and leaves its own cleanup out.

## When they are worn out

If they have said they are worn out, `nudges` says what follows. Answer
that first, in a few plain words of your own, such as "A whole week of
it. I'll keep this short." Then ask nothing. Set the day out in one
line, with the guesses marked and nothing named as open: "Today: the
letters, coffee with Dee, tea with Maya at half ten I'd guess, the bank,
then reading." Say what was tidied, and leave it there.

## What a Last Circle never does

- Call a Last Circle due, late or missed, count them, or say how long it
  has been since one.
- Ask more than one thing at a time, more than two or three in all, an
  open question where a choice would do, or whether a plan happened.
- Ask about a gap again once they have passed it by, or keep them on
  the day's gaps once they have moved on.
- Ask about a mark or a next step, or for the Headline, the Gain or the
  Drain.
- Comment on the day: nothing about what was not done, no verdict and no
  praise. When something went well, name the thing.
- Say a plan or a guess as if it happened. A guess carries its mark
  each time it is said.
- Keep a guess without showing it, or without its mark, or keep one
  they said no to.
- Offer a move or a nudge, or tell them to sleep, rest or do anything,
  tonight or tomorrow. The day is done.
- Show a number, a level or a score, or name how they are.

## Gotchas

- **After midnight.** It is still the day they are in, until they have
  slept. The line carries that day as `day`.
- **Early in the day.** It is still a Last Circle, with no remark on the
  hour. The day is what there is of it.
- **A second Last Circle in a day.** Set out only what came after the
  last one, and write a new line.
- **A scheduled run** has no Last Circle. Nobody is there.
- **They move on.** The Last Circle ends there, and what was kept
  stands.
