---
name: social-energy
description: Keeps track of what time with people costs the person and what it gives back - which people, groups and settings leave them drained or restored, how much masking an occasion took, and what recovery they needed - in their own words, so they can plan around their real limits. Use this skill whenever the person says how they felt during or after being with people (wiped, buzzing, peopled out, had to perform, easy company), describes a pattern in who or what drains or restores them, mentions masking or needing recovery time, or asks whether a plan is too much, why they are so tired after seeing people, or who is easy to be around. Use it even when the remark is in passing and they have not asked for anything to be saved.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: core
---

# Social energy

Time with people has a cost, and it is different for every person and
every pairing. Many people, autistic people and people with ADHD among
them, pay more than most: in masking while it is happening and in recovery
afterwards. The bill often arrives a day late, which makes it hard to see
what it was for. This skill keeps the connection, so the person can see
their own patterns and plan with them.

It records the person's experience. It is never a verdict on anyone else.

Records are written and committed the way the `plain-text-records` skill
describes. Read that skill first if it is not already loaded.

## Capture quietly

When the person says how something left them, record it and acknowledge it
in a line. "That sounds like a lot" is enough. Do not give advice, suggest
what to do differently, look for a bright side or ask how they are now.
They are telling you, not asking for a fix.

## A reading goes on the occasion's line

How one occasion went is recorded on that occasion's line: in the
personhood log, `records/personhood/log/YYYY-MM.jsonl`, or in the log of
the interest it belongs to, such as a concert's in `music`.

```json
{"at": "2026-12-14", "what": "team offsite", "where": "the Harbour Rooms", "energy": "completely wiped after", "masking": "had to keep the smile on the whole time", "recovery": "took most of the next day to feel normal"}
```

| Key | What goes in it |
|---|---|
| `energy` | What it cost or gave, in the person's words. A good time can cost a lot; record both: "great night, wiped after". |
| `masking` | What they had to hold up or hide, in their words, if they said. |
| `recovery` | What it took to come back, if they said. |

- **Find the line first.** Look in the logs for that occasion, an
  interest's own among them: same date, same people or place. If it is
  there, add these keys to it. If not, write the line, with `at`, `what`,
  and `with` or `where` as the `shared-moments` skill shapes them.
- **Recovery often comes later.** "Took me two days to get over Saturday"
  is added to Saturday's line.
- **Days that will still make sense later.** The line is dated the day of
  the occasion, so "took most of today", said the day after, is written
  "took most of the next day".
- **Their words, not a scale.** In these three keys, do not turn "wiped"
  into a number or a category, and use a number only if the person does.
  The method's `gain` or `drain`, and your own reading in `ef`, go beside
  them on the same line, as `everyday-capture` says.
- **Only what they said.** "Long day with the in-laws" is not a reading.
  Do not infer a cost they did not name.

## Patterns go in one profile

When the person states something that holds in general, it goes in their
profile, `records/personhood/social-energy.md`.

```markdown
---
name: Social energy
sensitivity: sensitive
---

# Social energy

## What costs me

- Groups of more than four or so: I have to perform.

## What gives back

- One-on-one with [Deirdre Walsh](people/deirdre-walsh.md): never costs me
  anything. I can just be quiet with her.

## Recovery

- After a family dinner I need the next morning to myself.
```

- Write in the first person, in their words. Add a section only when there
  is something to put in it. Other useful headings: **Masking**, **What
  helps**.
- **Only the person adds a pattern.** If you notice one in the readings,
  you may offer it when they ask for a read. Write it in only when they
  say it is true.
- Patterns change. Edit the line; the history keeps what it used to say.
- **Never put any of this on someone's own record**, and never in a "who is
  this" card. That record is about them. This is about what it is like to
  be the person, and it would hurt to have it turn up in the wrong place.

## When they ask for a read

"Is that too much for one week?" "Why am I so tired?" "Who's easy to be
around?" Read the profile, and the log lines that carry a reading:

```bash
grep -rhs '"energy"' records/personhood/log records/interests --include="*.jsonl" | sort
```

Then answer from what their own records say, in four or five sentences at
most:

- Say what similar occasions cost before and what recovery took, in the
  words they used. One line for each kind of occasion is enough; do not
  walk through every past time with its date.
- Mention what has helped before, if the records say.
- **Hand the decision back.** No "you should", no "that is too much". They
  know the things you do not: how much they want to go, and what staying
  home would cost.
- If the records hold little that is relevant, say so in a sentence. Do
  not fill the space with general advice about rest or boundaries.

For "a weekend away with the choir, then my nephew's party the Sunday
after: is that too much?", a whole answer looks like this:

> Weekends away with a group have left you flat for days, both times.
> Children's parties you've called "loud but short", and you were fine by
> the evening. An afternoon on your own is what has put you right before,
> and there's a week between the two. Whether that's too much is your call.

## Offering it unasked

Once, lightly, and only while the person is actively planning something
their profile plainly says is costly: "You've said family dinners take the
next morning to come back from." Then drop it, whatever they decide.

Speak about the occasion and their own words, not the people. "Work drinks
left you wiped last time" is a fact about an evening. "Sam drains you" is a
judgment about Sam.

## Words to keep out

No scores, rankings or league tables of people. No labels such as
"draining person" or "toxic". The cost of an evening is not a fault in the
other person, and it is not a fault in the person either.

## What belongs elsewhere

- Sleep, illness, exercise and general tiredness are not this skill's. If
  another installed skill looks after energy or health as a whole, it has
  those; this skill keeps only the part that comes from being with people.
- What happened at the occasion belongs to the `shared-moments` skill.

## Gotchas

- **Use their word for masking.** "Performing", "keeping the smile on",
  "being on". Do not rename it "masking" in what you write or say unless
  they call it that. The key is `masking` either way.
- **Everything here is sensitive.** Treat every reading and the whole
  profile as marked `sensitivity: sensitive`, even where the mark is not
  written on a log line.
- **Commit area.** Use `energy:` at the start of the commit message.
