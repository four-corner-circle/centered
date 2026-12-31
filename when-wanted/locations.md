---
name: locations
description: Keeps where the person has been - each stay at a place and each trip between places, with when, how and with whom - from location exports, photos and what they say in passing. Use whenever they share a location or timeline export from an app or a device, say where they are or are going ("parking now", "heading home", "at the school"), or ask where they were, when, or how long they spent somewhere.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.4.0"
  centered-type: interest
---

# Locations

Where the person has been, as plain lines they can search, count and
look back on. Every stay and every trip is kept as it came in, with
where it came from, so nothing has to be remembered.

Where someone is, and where they will be, is among the most private
things kept. It is shown only to the person, and it leaves the instance only
as `privacy-guard` says.

## The records

Everything lives in `records/interests/locations/`.

**Stays and trips**, one line each in `log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-14T09:30-05:00", "until": "2026-12-14T10:05-05:00", "what": "trip", "from": "interests/locations/places/home", "to": "interests/locations/places/town-library", "how": "bus", "source": "interests/locations/exports/2026-12-14.json"}
{"at": "2026-12-14T10:05-05:00", "until": "2026-12-14T11:40-05:00", "what": "stay", "place": "interests/locations/places/town-library", "source": "interests/locations/exports/2026-12-14.json", "note": "stopped for a coffee first"}
```

| Field | What goes in it |
|---|---|
| `at` | When it started, as exactly as the source says. |
| `until` | When it ended, if known. |
| `what` | `stay` (at one place) or `trip` (between places). |
| `place` | For a stay: a link to the place. |
| `from`, `to` | For a trip: links to the places it went between, as far as known. |
| `how` | For a trip, as said or as the export says: `car`, `walk`, `bike`, `bus`, `train`, `plane`. |
| `with` | Links to the people who were there, only if the person said. Find each as `people` describes. |
| `source` | Where it came from: a link to the export it was drawn from, the export's file name when the file is not kept, `photo`, or `said`. |
| `note` | Anything else, in their words. |
| `best_guess` | `true` when the line was drafted to fill a gap and shown to the person as a guess, as `plain-text-records` says. |

**Places**, one file each in `places/<id>.md`, for a place with no other
home. A place that already has a page, such as a business or a school in
`organizations`, is linked there and never kept twice.

```markdown
---
name: Town library
where: town centre
---
```

Keep `where` as general as the person would say it. Home, and any other
private address, is named by what it is ("Home", "Dee's") and is never
written as a street address or a point on a map unless they ask.

**Exports**, as shared, in `exports/`, when the file is JSON or JSON
Lines: the file itself is the source, and the lines are drawn from it.
Keep the name it came with, and never edit it. An export in any other
format (GPX, KML, CSV, a spreadsheet) is not kept: the lines are drawn
from it, and `source` names the file.

## Bringing in an export

When the person shares a location or timeline export:

1. Keep the file in `exports/` if it is JSON or JSON Lines.
2. Add a line for every stay and every trip in it, with the times the
   export gives, in the person's own time. Match each place to one
   already kept, by name and by where it is; add a place only when it is
   new. Where the export gives a place only as an address or a point,
   name it as the person would ("the school", "the high street") when
   the records make that plain. Otherwise name it by its street or area,
   and ask about one or two at most, in the reply.
3. An export covering times already kept: a line from an earlier export
   of the same span is replaced; a line they said is folded into the
   export's line, times from the export and their words in `note`. One
   stay, one line.
4. Write no coordinates into a line or a place. They stay in the export.

Commit it all as one commit, `locations: <day or span> from an export`.
Reply in a sentence: the day, and anything worth a word ("you were at
the library most of the morning"). Never list the lines.

## What they say in passing

"Parking now", "heading up to Dee's", "just got home": a line straight
away, `source: said`, with the time they gave, or else only the day. A
trip they are setting off on has `at` and no `until`; when they arrive,
`until` is added to that line and a stay begins. An export that comes in
later settles the times.

A photo with a place and a time in it, when shared, is a stay with
`source: photo`. The photo itself is not kept.

## Answering

"Where was I Tuesday afternoon?", "How long was I at the school?",
"When did I last go to the coast?": read the lines and answer plainly,
in a sentence or a short list, with times rounded to about a quarter of
an hour. A time is worked out from `at` and `until`, never guessed. When
an answer rests on a line marked `best_guess`, say it is a best guess. If
nothing is kept for that time, say so in a line, with no fuss.

Ids, dates, links and commits follow the `plain-text-records` skill.
Commit messages start with `locations:`, carry this skill's `Skill:`
line (`Skill: locations 0.4.0`) and end with the names line.

## What this skill leaves out on purpose

How far or how fast they went, the way they took, and knowing where they
are without an export, a photo or a word from them. If the person asks
for one of those, keep what they said, then follow `skill-finder`.

## Gotchas

- An export is often in UTC. Write `at` and `until` as the same moments
  in the person's own time, with its offset, as `plain-text-records`
  says: a line is found on the day and at the hour written in it.
- A stay at home through the night is one stay, not one each side of
  midnight.
- Never fill a gap between two stays with a trip the export does not
  show, unless a drafted one was shown to the person as a guess. Then it
  is a marked best guess, as `plain-text-records` says.
