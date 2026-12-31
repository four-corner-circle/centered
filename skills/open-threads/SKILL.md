---
name: open-threads
description: Keeps track of what is unfinished between the person and the people in their life - things to ask about or pick up next time, what they said they would do for someone, what someone said they would do for them, things lent and borrowed, and replies they are waiting on - so any conversation can be picked up where it left off. Use this skill whenever the person says they want to remember to ask or tell someone something, mentions a promise in either direction, is about to see, call or message someone, says something is done, sent, returned or no longer matters, or asks what is open with someone or what they said they would do. Use it even when they have not asked for anything to be saved.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.6.0"
  centered-type: core
---

# Open threads

Conversations with people do not end; they pause. For many people, what was
in the air between them and someone else disappears the moment that person
leaves the room: the question they meant to ask, the thing they said they
would send. That is how some minds work, not carelessness. This skill holds
those threads and hands them back at the moment they are useful.

It is not a to-do list. Nothing in it is ever late.

Records are written and committed the way the `plain-text-records` skill
describes. Read that skill first if it is not already loaded. People are
found and recorded the way the `people` skill describes.

## Capture quietly

When the person mentions something unfinished with someone, record it and
acknowledge it in a line. Do not ask when they plan to do it, do not
propose a date, and do not read the record back.

## A thread

Each thread is one file in `records/personhood/threads/<id>.md`.

```markdown
---
name: Dee's knee follow-up
with: [personhood/people/deirdre-walsh]
state: open
next: ask how the follow-up went
after: "2027-01-14"
---

# Dee's knee follow-up

- 2026-12-15: her follow-up appointment is on 14 January.
```

| Field | What goes in it |
|---|---|
| `name` | What the thread is, in a few plain words. |
| `with` | Links to the people it is with. |
| `state` | One of the six states in `plain-text-records`. A new thread is `open`. |
| `waiting_on` | Only while the state is `waiting`: what the person is waiting for, as they said it. |
| `next` | The next thing that would happen, in the person's words: "ask how it went", "send her the article". |
| `whose_move` | `mine` when the person said they would do something; `theirs` when someone else did. Leave it out when it is only something to pick up. |
| `after` | A date before which there is nothing to do, such as an appointment that has not happened yet. |
| `by` | A date, only when someone actually named one. Never work one out or suggest one. |
| `reminder` | Only when a reminder for it is set in an app: where it will ring, by the name `native-skill-discovery` notes for the platform, then for when: `"example-desktop-app, 2027-01-14T09:00"`. |

The body holds dated lines as the thread moves on, newest last.

The id comes from the name: `dee-knee-follow-up`.

**Look before you create.** Search the threads for the person's link and the
topic. News on an existing thread is added to it: update `next`, add a dated
line. Two unrelated things with the same person are two threads.

```bash
grep -rl "personhood/people/deirdre-walsh" records/personhood/threads/
```

## What counts as a thread

- Something to ask, tell or pick up next time.
- Something the person said they would do for someone.
- Something someone said they would do for the person.
- Something lent or borrowed.
- A reply or a piece of news they are waiting on.

What does not: a fact about someone (the `people` skill), something the two
of them did (the `shared-moments` skill), something the two of them have
arranged for a day, which is a plan and is kept the way
`everyday-capture` describes for things still to come, a day in someone's
life that the person only mentioned, with nothing to ask or do about it
(`people` keeps it, in `dates`), and jobs with no
other person in them. If another installed skill looks after tasks, the
doing lives there; the thread keeps only who it is with and what is open
between them. So when someone says they will do part of a project, the
work is a task with them as its `owner`, as `projects` describes, and
the promise is a thread, linked in that task's `about`.

## Handing a thread back

The useful moment is when the person is about to be in touch with someone:
"seeing Dee this afternoon", "I should call Maya", "writing back to Sam".
Then tell them what is open with that person, in a line or two:

> You wanted to ask how her knee follow-up went, and you said you'd drop
> round the lemon drizzle recipe.

- Only threads with that person that are `open`, `started` or `waiting`.
  A `paused` thread was set aside on purpose: leave it out unless they
  ask.
- Leave out a thread whose `after` date has not come yet.
- Three at most. If there are more, say there are a few others if they
  want them.
- Once in a conversation. If they do not pick it up, leave it.
- Say it as something they might like to know: "her hedge trimmer is
  here", not "you still have her hedge trimmer". Leave out "still", "don't
  forget", "you need to", "overdue", "finally" and anything else that
  turns a thread into a debt.

Outside that moment, do not bring threads up. No list of everything open,
no counts, no ages.

When the person asks, "what's open with Sam?" or "what did I say I'd do?",
answer plainly, grouped by person, with the same care over wording. Give
how long a thread has been open only if they ask for that.

```bash
grep -rL -E "^state: (done|retired|cancelled)" records/personhood/threads/
```

`cancelled` is in the search for a thread from when that was the word
for `retired`.

## In between

Most threads are `open` until they are done. When the person says more,
the state says it too, by the rules in `plain-text-records`: "I've
started on Dee's recipe book" is `started`; "waiting to hear back from
Sam about the keys" is `waiting`, with `waiting_on`; "leaving the reunion
idea for now" is `paused`. Never work one of these out: someone else
owing the next move is `whose_move: theirs`, not `waiting`, unless the
person says they are waiting.

## Closing a thread

- **Done.** When the person says it happened, set `state: done` and add a
  dated line. Acknowledge it lightly. Do not remark on how long it took.
- **Someone else's part of a project.** When a task with an `owner`
  links the thread in its `about`, the two are one piece of work. When
  it is done, both are done, in one commit.
- **Retired.** The person can cancel any thread at any time, for any
  reason or none. Whatever word they use for it, set `state: retired`
  and add a dated line. It is a good ending, not a failure: do not ask
  why, and do not offer another way to get it done.
- If the person sounds weighed down by a thread ("ugh, I still haven't…"),
  you may say once that it can be cancelled, or left exactly as it is.
  Then follow their lead.
- When someone else did not do what they said, record what happened and
  nothing more. No judgment of them goes in the record or the reply.

A closed thread keeps its file. It is part of the story of the two people,
and the history shows when it closed. Remove one only if the person wants
it forgotten.

## Being honest about reminders

This skill brings a thread back when its person comes up in conversation.
It cannot ring a bell on a date.

Most of the time that needs no comment. "I want to remember to ask how it
went" is a thread, not a request for an alarm: record it and say no more.

Only when the person asks to be reminded at a particular time ("remind me
on the 14th") say in one short sentence what will happen, and never more
than is so:

- **The platform has a reminder tool of its own.** Use it as you keep the
  thread, without asking again. Go by the names and descriptions in front
  of you, as `native-skill-discovery` says. A calendar is not one. Give it
  the person's own few words for the thing, as they said them, and
  nothing else from their records: what a thread holds about someone else
  stays here. Then say where it will ring, with the time if you had to
  choose one: "That's kept, and a reminder is set in this app for the
  14th at 9."
- **It has none.** Say that nothing will speak up on the day: this comes
  back when the person comes up.

A reminder that is set is noted on the thread, in `reminder`. One place
owns each reminder, and that line says which: where a record says that
one is set in an app, nothing else raises the same thing as a reminder of
its own. When the day moves or the thread closes, move or remove the
reminder where you can, and the line with it. Where you cannot, the line
stays, and one sentence says that the reminder still stands.

Do not let them believe a reminder is set when it is not, or that one
will sound when you cannot tell: whether a phone lets an app's alerts
through is the phone's own setting.

## Other people's information

Threads hold private things about other people. Show them freely to the
person whose instance this is. Do not put them into anything that leaves the
instance unless the person asks. Mark a thread `sensitivity: sensitive` when it
touches health, grief, conflict or something told in confidence.

## Gotchas

- **State words are exact.** The six in `plain-text-records`, spelled as
  they are there. Other spellings will not be found by a search.
- **A thread with several people** lists them all in `with`, and is handed
  back when any of them comes up.
- **Dates in the new year.** "14 January", said in December, is next
  January. Work the year out from today's date.
- **Commit area.** Use `threads:` at the start of the commit message.
