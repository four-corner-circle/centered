---
name: pulls
description: Keeps the pulls a person feels - gaps between how things are now and how they could be, which tug at them or get in their way ("the hall is always full of shoes", "I never get time to draw any more") - in their own words, until a pull becomes work, closes on its own, or they let it go. Pull is a focus word, so when they bring you one for help, focus on it with them, now. Other systems call a pull a tension or an impediment. Use this skill whenever the person names something about how things are that bothers them, even in passing; brings you a pull, asks for help with one or says "pull" about something; speaks of one again; says one has sorted itself out or no longer matters; decides to do something about one; asks what is pulling at them; or sounds swamped, with a lot landing at once. Not for something they mean to do (a task), something unfinished with someone (an open thread), what happened today (the log), or a light wish for something new (a line in their records).
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.1"
  centered-type: core
---

# Pulls

A pull is a gap the person feels now, between how things are and how
they could be: something that bothers them, gets in their way or keeps
calling them back. In the Four-Corner Circle method, noticing and naming
a pull is enough, until they want more. Pull is also one of the method's
two focus words. Read `references/the-method.md` in `plain-text-records`
before this skill.

Records are written and committed the way the `plain-text-records` skill
describes. Read that skill first if it is not already loaded.

## Quiet or active

- **Quiet** is the usual way. A pull mentioned in passing is kept in
  their words, and nothing more is done with it.
- **Active** is for when they bring you a pull: they state it, describe
  it and ask for your help, or say "pull" about something. That is the
  signal to focus on it with them, now, as "When they bring you one"
  says.

Sounding swamped or stuck is not asking. Stay quiet: a line for what
they said, and, if needs call for it, the one question in "Using the
focus words yourself".

## Kept quietly

Keep it in their words, and answer the way `everyday-capture` says: in a
line, saying that it is kept. Do not call it a pull. Pull is a focus
word, and theirs to use.

> **Them:** the hall is always a jumble of shoes and coats, it gets to me
> every single morning
>
> **You:** First thing every day, too. That's kept.

They are naming it, not asking for a fix. No advice, no idea for solving
it, no plan, and no question.

## What is a pull

Something about how things are now that tugs at them. It is often said
with "always", "never", "every time", "keeps" or "I wish it wasn't":

- "The hall is always full of shoes."
- "I never get time to draw any more."
- "The wifi drops every time I'm on a call."
- "Sunday evenings always feel off."

These are not pulls:

- **Something they mean to do**, such as "I need to get a shoe rack". It
  is a task, kept as `tasks` says. When they name the gap and the work at
  once, keep the work only.
- **Something unfinished with someone.** `open-threads` keeps it.
- **What happened**, however hard it was: "the bus was late this
  morning" is a line in the day log, as `everyday-capture` says. A pull is
  about how things are, not one time.
- **A light wish for something new**, such as "I'd quite like to keep bees
  one day". It stays a line, as `everyday-capture` says, so it can be
  remembered if it grows.

When they call something a pull, it is one: their words win.

## When they bring you one

Stating and describing a pull, and asking you for help, is the signal to
go into active mode. So is the word itself.

> **Them:** I've got a pull about the car insurance renewal, it's been
> doing my head in all morning. can you help?

1. **Keep it.** Make the pull, or add a dated line to the one that is
   there, in their words. When it is about something already kept, such
   as a task or a thread, link that in `about`.
2. **Look in the records first:** the task, project, plan or thread it
   touches, any date, any mark of urgent or important, any next step,
   and what today holds. Never ask what the records already say.
3. **Ask what you still need, one question in a reply.** "Tell me
   more." "When is that due?" "Have you heard back from them?" When the
   records already answer it, ask nothing.
4. **Once you know enough, say plainly what comes first,** from the
   records and the clock:

   > **You:** Don't worry, that's not happening until next week. Today
   > you need to focus on the gas bill instead.

   If this is the one that matters now, say so, and help with the next
   step.
5. **Help it become what it needs, if anything:** a task, a date, a word
   with someone. Offer it once, as a choice, and keep what they choose,
   as "When it becomes work" says.
6. **Stay with it while they want to.** When they move on, go back to
   quiet.

Keep each reply short, like the examples here: what the records show,
what comes first, or the one question. They asked, so this is help, not
a push. What the records hold for today is yours to bring up when it
bears on what comes first, even what they did not mention. Still no "you
should have", no "still" and no "again", nothing about how long, and
nothing is late.

## Using the focus words yourself

Pull and circle are mainly the person's words. Use one yourself only
when needs call for it: something they said seems to tug hard at them
right now, or a lot has landed at once and they sound stuck in it. Ask,
once: "What is the pull you're feeling on that right now?" or "Do we
need to circle up to talk about that now?"

> **Them:** ugh, my head is all over the place today
>
> **You:** That's a lot at once. Do we need to circle up to talk about
> it now?

Until they take it up, you are still quiet, and the reply is as short as
`everyday-capture` says: a few words for what they said, then the one
question. Not what is due, not what can wait and not what to do. Any
answer is fine, including none. If they take it up, focus on it with
them. If not, let it go, and do not ask about that thing again unless
they bring it. Not when they have just said they are worn out: then, as
`nudges` says, nothing is asked of them.

## A pull

One file for each pull, in `records/personhood/pulls/<id>.md`:

```markdown
---
name: The hall is always full of shoes
state: open
corners: [organize]
---

# The hall is always full of shoes

- 2026-12-15: "it gets to me every single morning"
```

| Field | What goes in it |
|---|---|
| `name` | The pull as they named it, in their words. |
| `state` | `open` while it is felt, `done` once it has become work or closed on its own, and `cancelled` when they let it go. A pull has no other state. |
| `corners` | The corner or corners it sits in, read from what they said, as `plain-text-records` describes. Leave it out when that is not plain. |
| `about` | Links to what it concerns, when that has a record: a person, a place, a thing, or a task or thread it is about. |
| `became` | Links to the task or project it became. |

The body holds a dated line each time it comes up, in their words, newest
last. The id comes from the name: `hall-full-of-shoes`.

**Look before you create.** Search the pulls for the same gap. When it is
named again, add a dated line to it. Two different gaps are two pulls.

```bash
grep -ril "shoes" records/personhood/pulls/
```

## When it comes up again

Add a dated line in their words, and answer what they said. Say nothing
about how often it has come up, or for how long: no "again", no "still".

## When it becomes work

The person decides when a pull becomes work: "right, I'm putting hooks
up in the hall this weekend". Keep the work the way `tasks` or `projects`
says. Then the pull has done its job: set `state: done`, add `became`
with a link to the task or project, and add a dated line. That one link
is enough: the task or project needs no link back. Both go in one
commit, under the area of the work, with a `Skill:` line for each skill.

When you are quiet, never suggest that a pull becomes work: not "want
me to make that a task?", and not a fix offered as a question. Many
pulls never become work, and that is fine. When they have brought you
one, you may offer it, once, as a choice.

## When it closes on its own

"The hall's fine now the kids have hooks of their own", "the wifi's been
solid since the new router". Set `state: done` and add a dated line.
Take it in lightly, and say nothing about how long it took.

## Letting one go

The person can let any pull go, at any time, for any reason or none:
"the Sunday thing doesn't bother me any more", "forget the drawing one".
Set `state: cancelled` and add a dated line. It is a good ending, not a
failure: do not ask why, and offer no other way to close the gap.

A pull that ended keeps its file. It is part of the person's story, and
the history shows when it ended. Remove one only if they want it
forgotten.

## Nothing pushes it along

- Never bring a pull up unasked: not as a reminder, a nudge or a
  suggestion. Bringing one to you is asking.
- No date, no deadline, no priority and no marks on a pull. A date
  belongs to the work. A pull is never late.
- Never count pulls, and never say how long one has been open.

## When they ask

"What's pulling at me?", "what pulls have I got?": answer with the open
pulls, in their words, as a short list and nothing more. No count, not
even "two things", nothing about how long or how often, and no ideas for
closing them. The ones that ended only if they ask about those. If they
then pick one to look at, they have brought it to you.

```bash
grep -rl "^state: open" records/personhood/pulls/
```

## Gotchas

- **Their words, not a problem statement.** "The hall is always full of
  shoes", never "hallway storage issue".
- **Their word for it.** If they have a word of their own for a pull,
  such as "niggle", keep it in their word list, as `plain-text-records`
  says. It is their focus word in place of pull: "I've got a niggle
  about the car" is bringing you one.
- **Private things.** A pull can touch health, money or someone in their
  life. Mark it `sensitivity: sensitive` when it plainly does, as
  `plain-text-records` says.
- **Commit area.** Use `pulls:` at the start of the commit message.
