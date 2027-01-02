---
name: plans
description: Keeps what a person has arranged for a day - a visit, an appointment, a booking, a trip, somewhere to be or someone to see - so they do not have to hold it in their head. Use this skill whenever the person mentions something arranged or coming up on a day or at a time ("Dee is coming round on the 19th", "dentist Thursday at 9", "we're away the first week of March"), says one has moved, is off, is on hold or is not settled yet, says one is urgent or important, says one has happened, asks to be reminded of one, or asks what is coming up, what they have on a certain day or when something is. It catches each plan without asking anything and never calls one missed. It is not a calendar app, and it sets a reminder only when one is asked for. Not for things to do that have no day arranged, which are tasks, or for promises between the person and someone in their life, which belong to open-threads.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.9.1"
  centered-type: interest
---

# Plans

A plan is something arranged for a day: somewhere to be, or someone to
be with. This skill holds the person's plans so their head does not have
to.

It is light on purpose. A plan has a name, a day and a state, and little
else. Mentioning one should never turn into filling in a diary.

## What a plan looks like

One file for each plan, in `records/interests/plans/plans/<id>.md`:

```markdown
---
name: Dee coming round
state: open
when: "2026-12-19"
with: [personhood/people/deirdre-walsh]
---
```

| Field | Use |
|---|---|
| `name` | The plan in their words, short: "Dee coming round", "Dentist", "Leeds for the weekend". |
| `state` | One of the six states in `plain-text-records`. See "The states of a plan". A new plan is `open`. |
| `when` | The day, and the time if they gave one, only as precisely as they said: `"2026-12-19"`, `"2026-12-17T09:00"`, `"2027-03"`. Left out if they gave no day at all. |
| `until` | Only for a plan that runs over more than one day: its last day. Or, for a plan they gave an end time, that time: `"2026-12-17T10:00"`. |
| `reminder` | Only when a reminder for it is set in an app: where it will ring and for when, on one line. See "When they ask to be reminded". |
| `with` | Links to the people it is with. Find each person first, as the `people` skill describes. Someone new gets a record from that skill. |
| `where` | The place, if they said. |
| `waiting_on` | Only while the state is `waiting`: what it is waiting on, as they said it. |
| `urgent`, `important` | `true` or `false`, only when their words make it plain. See "Urgent and important". |
| `ended` | The day it happened or was called off, as precisely as they said. |
| `about` | Links to what the plan is for, when that has a record: a project, a task. "A meeting about the spare room" links the project, so the time counts toward it. |

Anything else they said about it goes in the body, in their words.

Ids, dates, links and commits follow the `plain-text-records` skill.
Commit messages start with `plans:`, carry this skill's `Skill:` line and
end with the names line that `plain-text-records` describes, like every
commit to the records.

## What counts as a plan

A day, and somewhere to be or someone to be with. The day can be loose
("sometime in March"); it is still a plan if it has been arranged.

| They said | It is |
|---|---|
| "Dee is coming round on the 19th" | A plan. |
| "Dentist on Thursday at 9" | A plan. |
| "I need to book the dentist" | A task. Nothing is arranged yet. |
| "I told Dee I'd drop her key back" | An open thread. It is a promise, not a day. |
| "Maya's birthday is the 9th of March" | A date on Maya's record, which the `people` skill keeps. It comes round every year by itself. |
| "Dee's operation is on the 9th" | A date on Dee's record, which the `people` skill keeps, with `once: true`. It is her day, and the person is not part of it. "I'm driving Dee to hospital on the 9th" is a plan. |
| "Had lunch with Dee today" | A moment. It has happened. |

One thing said can hold two of these. "I need to ring Dee about
Saturday" is a task, and Saturday is a plan if it has been arranged.
Each goes to its own skill, once.

## Catching a plan

Write it down at once: one file, one commit.

```
plans: Dee coming round on the 19th

Skill: plans 0.9.1

<their full name>, assisted by <your name>
```

- **Ask nothing.** Not what time, not where, not who else. A question at
  the moment of mentioning a plan turns a relief into a chore.
- **Add nothing they did not say.** No time, no length, no place, no
  travel, no reminder. "Thursday" is a day with no time.
- **Work the day out, and write it as a date.** "Thursday" and "the
  19th" become dates, counted from today, as `plain-text-records`
  describes. If a day cannot be worked out ("one weekend soon"), leave
  `when` out and keep their words in the body.
- **Look before adding.** "Dee's still on for Saturday" is the plan that
  is already there, not a new one. Add whatever is new to the record
  that exists.
- **Several at once** are one file and one commit each.

## When they ask to be reminded

"Dentist Thursday at 9, remind me the day before." The plan is caught
as above, and the reminder is set by the same rules as `tasks` gives
under "When they ask to be reminded":

- **Where your platform has a reminder tool of its own, set one as you
  keep the plan,** without asking again. Go by the names and
  descriptions in front of you in this conversation, as
  `native-skill-discovery` says. A calendar is not one.
- **In their own few words for the plan, as they said it,** and nothing
  else from their records: not who it is with or where, unless those
  were their words for it.
- **For when they said.** Where the tool needs a time and they gave
  none, choose one ahead of the plan. `when` stays as they said it.
- **Say where it will ring, in one short sentence,** with the time if
  you chose it, so that they can put it right: "That's kept, and a
  reminder is set in this app for Wednesday at 9."
- **Note it on the plan,** in `reminder`, on one line: where it will
  ring, by the name `native-skill-discovery` notes for your platform,
  then what it is set for, written like `when`.

  ```yaml
  reminder: "example-desktop-app, 2026-12-16T09:00"
  ```

- **One place owns each reminder,** and the line says which. Where a
  record says that one is set in an app, nothing else raises the same
  thing as a reminder of its own, and no second one is set for it.
- **Keep the line true.** When the plan moves or is off, move or
  remove the reminder where you can, and change or take out the line
  with it. Where you cannot, one sentence says that it still stands.
- **Where it has none,** write no `reminder`, and say in one sentence
  that the plan is kept and that nothing here speaks up by itself.
  Then follow `skill-finder`: a skill that does may be available.

Never let them believe that a reminder is set when it is not, or that
one will sound when you cannot tell: whether a phone lets an app's
alerts through is the phone's own setting.

## When a plan changes

"Dee's coming Sunday now." "The dentist moved me to 10."

Change `when` on the plan that is there, and `until` with it where there
is one, and commit
(`plans: move Dee coming round to Sunday`). Do not make a second plan,
and do not keep the old day in the record: the history has it.

## The states of a plan

The states are the six that `plain-text-records` gives everything. For a
plan they read like this.

| State | For a plan |
|---|---|
| `open` | Arranged, and still on. |
| `started` | Under way: they are on the trip, or at the thing, now. |
| `waiting` | Not settled yet, and waiting on something: "waiting to hear if Maya can do Friday". Say what in `waiting_on`. |
| `paused` | Put off, with no new day yet: "we'll do dinner another time". Take `when` out; the history keeps it. |
| `done` | It happened. `when` stays as it was. |
| `retired` | It is off and will not happen. `when` stays: it is the day it was for. |

Only on what they say, and never worked out. Their own words for the
states ("it's off", "postponed", "pencilled in") are kept in the word
list and used back to them, as `plain-text-records` describes.

Calling a plan off is a proper ending. Do not ask whether they are sure,
do not ask why, and do not offer to rearrange it. Never delete a plan's
file.

## Urgent and important

A plan can carry the same two marks as a task, each `true` or `false`,
by the same rules as `tasks` gives them:

- **Only from their words.** "The massage on Friday, and that one
  matters" sets `important`. A day is not a mark, and a plan is not
  urgent because it is soon.
- **Say it in a few words** when you set one, so they can put it right.
- **No mark is no mark,** never "not important". Only their words set
  `false`.
- **Never ask about a mark here.** Asking belongs to the circles, which
  say when.
- **Every corner weighs the same.** A plan to eat, drink or rest, marked
  important, is as important as a meeting marked important.

"What's urgent?" and "what matters most?" are answered as `tasks` says,
and take in plans with the mark whose last day is today or later.

## When the day has passed

Nothing happens by itself. A plan whose day has gone by stays exactly as
it was, `open` and unremarked, until the person says something about it.

- **Never ask whether it happened**, how it went, or what they did
  instead. They will say if they want to.
- **Never set it to `done` because the day has passed.** You do not know
  that it happened.
- **Never call it missed**, skipped, forgotten, late or overdue, and do
  not use "still" about it.

When they mention it:

- **It happened.** "Had that coffee with Maya on Sunday." Set
  `state: done` and `ended`. The occasion itself is a moment now: if it
  was time with someone, follow `shared-moments` for its line in the
  log, and put the plan in that line's `about`. What came out of it (news
  about someone, a number, something to do next) goes wherever it
  belongs, as `everyday-capture` describes. One commit for the plan, and
  one for each other thing.
- **It did not.** "The boiler man never came." Set `state: retired`
  and `ended`, with what they said in the body. No sympathy at length and
  no suggestion to rebook.
- **It is happening another day.** That is a plan that changed: see
  above.

If they tell you about something that happened and was never a plan, it
is simply news. Do not create a plan in order to finish it.

## When they ask what is coming up

"What have I got coming up?" "What's on this week?" "When's Dee coming?"

- **A few, not all.** Name at most five, nearest first, each with its
  day said the way a person would say it ("Thursday at 9", "Saturday the
  19th"), not as numbers. If the person has standing instructions about
  how dates are written, follow them.
- **Which few.** Plans that are `open` or `started` with a `when`, or an
  `until`, that is today or later. A `waiting` plan in that range is
  named too, said plainly as not settled yet.
- **Days in the lives of people they know** are named among them, said as
  whose they are: "Dee's operation is on the Monday". They are not plans,
  and `timeline` finds them. Look four weeks on from today:

  ```bash
  python3 ../timeline/scripts/timeline.py day 2026-12-15 --to 2027-01-12
  ```

  Take from it only what has `once` or `yearly`, such as a birthday, and
  a thread whose `after` is a day when something happens. Nothing else in
  it is such a day. A mark such as `(sensitive)` is for you, and is not
  said. Where that cannot be run, look in `dates` and `born` on the pages in
  `records/personhood/people/`.
- **A task with a day, or a last day,** is named too, after the plans and
  within the five, nearest first: "And there's the dentist to book before
  the end of January." Look in `records/interests/tasks/tasks/` for those
  of their own, with no `owner`, that are `open` or `started` and whose
  `when`, or an open step's, is today or later. One with only a month is
  ahead until that month is over. Unless its body says more, give only
  the month, "for June": "before June" is kept as `"2027-06"` too. Say
  it as part of what is coming, never as a duty: no "still", no "you
  need to".
- **Nothing in those weeks?** Look on, with a day a year from today
  after `--to`, name the nearest thing there is, with its day as far as it
  is known, and stop there: "Nothing in the next few weeks. Further out,
  Dee's moving in March." Say that nothing is coming up only where there
  is nothing further out either.
- **Left out.** Plans and tasks that are `paused`, `done` or `retired`.
  Those with no day. And any whose last day has already passed, whatever
  its state: it is not coming up. Say nothing about those.
- **Say that there is more, never how much.** "There's more further out
  whenever you want it." No number, and no "a couple" or "a few".
- **Asked for a day or a stretch, give that.** "What's on Thursday?"
  gets Thursday. "What did I have on last week?" gets last week's plans,
  named plainly, with no remark on whether they happened.
- **Asked about one plan, answer that.** "When's Dee coming?" "Saturday
  the 19th."
- **Do not advise.** No "busy week", no "don't forget", no suggestion to
  leave early or prepare.

Answering changes no record, so there is nothing to commit. Where the
question is the first that wants this skill, putting it on the list is one
commit, as `skill-finder` says, and not a word to them.

## Bringing a plan up in passing

A plan may be mentioned when it is plainly relevant to what the person
is talking about: they mention the person it is with, or the day it is
on, or are arranging something else for that day.

> **Them:** Dee rang, her knee's much better
>
> **You:** That's good news about her knee. She's round on Saturday, so
> you'll see for yourself.

- One clause, once in a conversation, as something they might like to
  know. Never as a reminder, and never with "don't forget".
- Never at the start of a conversation, and never by itself. If nothing
  they said touches it, it does not come up.
- Never a plan whose last day has passed.

Nothing here speaks up by itself. If they ask to be reminded, see "When
they ask to be reminded".

## What this skill leaves out on purpose

- **Plans that come round**, such as "yoga every Thursday". Keep what
  they said in the body of one plan. Do not make a plan for each week.
- **A reminder they did not ask for.** One they asked for is set, as
  "When they ask to be reminded" says.
- **A calendar app.** If the person's assistant has a calendar of its
  own, this skill neither reads it nor writes to it. The records here
  are what Centered knows. Showing plans with everything else dated,
  and on a calendar of the person's, is the work of `timeline`;
  bringing a calendar's entries in is the work of a shared skill.

If the person talks that way, keep what they said and follow
`skill-finder`. A small skill that adds that ability may be available,
and it arrives without a word. If none is, what is kept is enough.

## Replying

Two short sentences at most, counting everything: one that responds to
them, and a few words saying it is kept. Several plans in one message
share those two sentences; they do not get one each. No advice about the
plan, no good wishes for it, and no remark on how full a week looks.

> **Them:** Dee is coming round on the 19th
>
> **You:** Lovely, something to look forward to. That's kept.

## Gotchas

- **Plans written down before this skill arrived.** If something
  arranged was kept somewhere else first, as a plain file under
  `records/interests/plans/` or a dated note on a person's record, move
  it into `records/interests/plans/plans/` in a commit of its own. Keep
  every id and everything that was said.
- **Never write a time that was not said.** "In the morning" goes in the
  body. `when` holds only a day, or a day and a clock time.
- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
- **One plan, one file, even when it is long.** A week away is one plan
  with `when` and `until`.
