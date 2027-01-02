---
name: shared-moments
description: Keeps the story of time spent with people - what the person did with whom, where and when, and the milestones along the way - so they can always find their way back to it. Use this skill whenever the person mentions doing something with someone (a coffee, a walk, a call, a visit, a trip, a party), tells a story about a time with someone, marks a first, a last or a big day in a relationship, or asks what they have done with someone, when they last saw them, or what happened on a trip or occasion. Use it even when the mention is in passing and they have not asked for anything to be saved.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.3"
  centered-type: core
---

# Shared moments

Time spent with people is easy to lose. The feeling of an afternoon stays
and the details go: when it was, who else came, what the place was called.
This skill keeps the details, so the person can find their way back to a
moment without having to carry it.

Records are written and committed the way the `plain-text-records` skill
describes. Read that skill first if it is not already loaded. People are
found and recorded the way the `people` skill describes.

## Capture quietly

The person is telling you about their day, not filing a report. Record what
they said, acknowledge it in a line in their own words, and carry on. Do not
ask who else was there, where it was, or how it went. Do not read the record
back. A moment with a date and three words is a good record.

## A moment is a line

Each occasion gets one line in the personhood log,
`records/personhood/log/YYYY-MM.jsonl`, in the month it happened.

```json
{"at": "2026-12-12", "what": "walked the canal path to the lock, chips after", "with": ["personhood/people/maya-okafor"], "note": "best afternoon in ages"}
```

| Key | What goes in it |
|---|---|
| `at` | When it happened, only as exactly as the person said. With no day said, as in "had lunch with Dee", it is today. Put it first on the line, so a sorted list reads in date order. |
| `what` | What they did, in the person's words. |
| `with` | Links to the people who were there. Find each person first, as the `people` skill describes. Someone new gets a record from that skill; if it is not installed, put their name here as plain text. |
| `where` | The place, if they said. |
| `note` | How it was, or a detail worth keeping, in their words. |
| `milestone` | A few words, when this was a first, a last or a big day. See below. |
| `about` | Links to anything else on record that this was part of, such as a named moment. |

Use only the keys you have something for.

**One line per occasion.** Before adding a line, look in the log around that
date for the same occasion: people often mention a thing twice, or add to it
later. If the line is there, add to it. Other skills do the same: how an
evening left the person feeling is added to that evening's line, not written
as a second one.

## A moment with a name gets a file

Some moments are more than a line: the person gives it a name they will use
again ("the Lisbon trip"), tells more of the story than fits in a few words,
or it ran over several days. That moment is a thing, with a file in
`records/personhood/moments/<id>.md`.

```markdown
---
name: The Lisbon trip
when: "2026-10-03"
until: "2026-10-07"
with: [personhood/people/maya-okafor]
where: Lisbon
---

# The Lisbon trip

Got lost in Alfama the first night and found the tiny place with the
grilled sardines.
```

- `when` is the day, or the first day. Add `until` only when it ran longer.
- `with`, `where` and `milestone` mean what they mean on a line.
- The body is the story as the person told it. Keep their words. Add to it
  when they tell more.

A moment is a line or a file, never both: two copies of one afternoon drift
apart. If a line grows into something with a name or a story, write the
file and remove the line in the same commit. Smaller things that happened
inside a named moment can still be lines, pointing at it with `about`.

## Milestones

A milestone is a moment the person would put on the timeline of a
relationship or a life: the day they met, a wedding, a funeral, moving in, a
graduation, a last day somewhere. Mark it with `milestone` and a few plain
words: `"milestone": "Maya's wedding"`.

Mark a milestone when the person frames it as one or it plainly is one. Do
not promote an ordinary afternoon because it sounded nice.

A date that comes round every year, such as an anniversary, belongs on the
person's record under `dates`, where the `people` skill keeps it. The
milestone holds what happened on the day itself.

## Only what was shared

This skill records occasions the person was part of.

- **News about someone's life** that the person was not there for goes on
  that person's record.
- **Plans** are not moments yet. Something arranged for a day is kept as
  a thing still to come, the way `everyday-capture` describes. Record
  the moment when it has happened.
- **Something still open** afterwards, such as a promise or a question to
  ask next time, belongs to the `open-threads` skill. **What the occasion
  cost or gave in energy** belongs to the `social-energy` skill, which adds
  to the same line. If either is not installed, `note` keeps the detail.
- **Something that also belongs to an interest**, such as a hike with a
  friend when there is a `hiking` interest, is recorded once, in the
  interest's log, with a `with` key added. Do not write it twice.

## Looking back

To find the moments with one person, search every log and the named
moments for their link:

```bash
grep -rh "personhood/people/maya-okafor" records --include="*.jsonl" | sort
grep -rl "personhood/people/maya-okafor" records/personhood/moments/
```

Answer in a few lines, in date order, in the person's own words for each
moment. Leave out file names and anything they did not ask about.

**Never bring up how long it has been.** If the person asks when they last
saw someone, tell them the date and what it was, and stop. No "that's a
while", no count of weeks, no suggestion to get in touch. A gap is not a
failure, and a tool that remarks on gaps teaches people to stop asking.

## Hard moments

An argument, a hospital visit, a funeral, a goodbye: record these the same
quiet way when the person tells you about them, and add
`"sensitivity": "sensitive"`. Do not look for a bright side, give advice or
ask how they are coping unless they open that door. Acknowledge it plainly
and kindly.

Moments with someone who has since died are some of the most valuable
things this skill holds. Take care with the wording when they come up, and
never treat them as stale.

## Other people's information

Moments hold private things about people who have not agreed to be written
about. Show them freely to the person whose instance this is. Do not put them
into anything that leaves the instance unless the person asks for that.

## Gotchas

- **"We" with no names.** Use the conversation to work out who. If it is not
  clear, leave `with` out; do not guess.
- **A regular thing**, such as a monthly book club, gets a line each time
  the person mentions going. The rhythm itself is described on the people's
  records, not here.
- **Told long after.** "We went to that place by the river back in April"
  is recorded with `"at": "2026-04"`, as much as they said and no more. If
  only the year is known, the line goes in that year's January file.
- **Commit area.** Use `moments:` at the start of the commit message.
