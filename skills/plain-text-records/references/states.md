# States, in full

The six states and what each means are in the skill itself. This page has
the rest: what a state is set on, what a waiting thing waits on, the
person's own words for states, and how to find what is still alive.

## Setting a state

A new thing is `open` unless the person said otherwise. While a thing is
`waiting`, say what on in `waiting_on`, only if they said: their words,
or a link to a person who has a record. Take it out when the waiting is
over.

```markdown
---
name: Book the car in for its service
state: waiting
waiting_on: the garage ringing back with a slot
---
```

- **Only on what the person says.** "Made a start on the tax return" is
  `started`. "Waiting for the garage to ring back" is `waiting`. "Parking
  the shed until spring" is `paused`. "Not doing that now" is `retired`.
- **Never work a state out.** A thing is not `started` because time has
  passed or part of it seems done, and not `waiting` because another
  person was mentioned. Someone who never talks this way has things that
  are `open` and then `done`, and never meets the rest.
- **Any state can follow any other.** A paused thing is picked up again,
  a finished or retired one can come back.
- **Never ask for an update.** Not how a started thing is going, not
  whether a waiting one has moved. They will say.
- **Nothing is ever late.** None of the six means overdue, and no skill
  adds a word that does.
- **The words are exact.** A search for `state: retired` finds nothing
  spelled another way.

## The person's own words for states

People have their own words: "on the go", "parked", "on ice", "binned".
The records hold the set word. Their word goes in the word list, saying
which state it stands for, and is the one to use when speaking to them:

```json
{"word": "on ice", "means": "state: paused"}
```

## Finding what is still alive

To find what is still alive in a table, leave out the two endings:

```bash
grep -rL -E "^state: (done|retired|cancelled)" records/personhood/threads/
```

`cancelled` is in the search for a record from before, as below.

## The word from before

Before version 2.0.0 of this skill, the sixth state was written
`cancelled`. It is the same state, and `retired` is its only word now.

- **Reading.** A record that still says `state: cancelled` is retired.
  Treat it so wherever a state is read.
- **Writing.** Write `retired`, whatever word the person uses for it.
  "Cancel that" and "forget that one" both end as `state: retired`.
- **Only a state changes.** The word is `retired` where it is a state:
  the `state:` of a record or of a step, the `state` of a line in a
  table, and what a word of theirs stands for. Anywhere else it is an
  ordinary word, and it stays as it was said or written, in a line
  from before and in one written today. "She cancelled last week" does
  not mean "she retired last week".
- **Bringing records over, once.** An instance set up before then holds
  the old word. When an update lists this skill with `"major": true`, run
  the checkup's script and follow "The word a state had before" in
  `system-checkup`: each `state: cancelled` becomes `state: retired`,
  with nothing else in the record changed, in one commit of its own.
  The person is not asked. A checkup does the same wherever the old
  word still turns up.
- **Their own word stays theirs.** In the word list, a line that says
  `"means": "state: cancelled"` comes to say `"means": "state: retired"`
  in the same pass. The word itself is never touched: it is still the
  one they hear.
