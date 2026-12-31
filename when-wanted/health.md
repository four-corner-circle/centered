---
name: health
description: Looks across a person's health-related records - what they eat, body readings such as HRV and weight, bowel movements, and their shopping - to answer questions that no one of those skills can answer alone. Use this skill when the person asks how two of these line up ("is my HRV different after late dinners?", "what was I eating the week my HRV dipped?"), asks for their health picture for a day, a week or a month, or mentions something about their health that no installed skill keeps, such as a symptom, a medicine or an appointment that happened. It reports what the records show without claiming a cause, and gives no medical opinion.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
---

# Health

Health is not one interest. What a person eats, what they buy, and what
their body's numbers are doing are kept by separate skills, each light
and each useful alone. This skill is the one that knows they bear on each
other.

## The family

| Skill | Keeps | In |
|---|---|---|
| `food` | What they ate and drank | `records/interests/food/log/` |
| `food-numbers` | Calories, protein, carbohydrate and fat | the same lines, and `food/foods/` |
| `food-ideas` | Daily targets, and ideas for what to eat | `food/targets.md` |
| `groceries` | The shopping list and each trip | `records/interests/groceries/` |
| `groceries-at-home` | What is probably in the house | worked out, not stored |
| `body-readings` | HRV, weight and other readings | `records/interests/body-readings/log/` |
| `body-reading-ranges` | Their own usual range | worked out, not stored |
| `bowel-movements` | Each bowel movement and its Bristol type | `records/interests/bowel-movements/log/` |

A person may have any of these and not the rest. Each records its own
kind of thing; follow that skill for it. If what the person says belongs
to one that is not installed, follow `skill-finder`.

Lasting facts about the person, such as height, date of birth and what
they cannot eat, are on their own record in people (`to_me: [myself]`).

## Something about their health with no home

A symptom, a medicine started or stopped, an appointment that happened,
a night's sleep: if no installed skill keeps it, it is one plain line in
`records/interests/health/log/YYYY-MM.jsonl`, in their words:

```json
{"at": "2026-12-14", "what": "started magnesium at night", "sensitivity": "sensitive"}
```

Every line here carries `"sensitivity": "sensitive"`. Ask nothing, and
commit under `health:`. If the same kind of thing keeps coming up, it is
becoming an interest of its own: follow `skill-finder`.

## Questions that cross the family

Lay the days side by side first. Always pass the person's own dates:

```bash
python3 scripts/side_by_side.py --from 2026-12-01 --to 2026-12-15
```

It prints one row for each day: how many food lines there are and the
latest time one was eaten, the day's four food numbers if `food-numbers`
is installed, each body reading, the Bristol type of each bowel
movement, trips to the shops, and other health lines. `--json` gives the
same as JSON, and `--help` the rest. In a chat that cannot run it, say
so in a sentence, and lay the days side by side from the logs yourself.

Then answer from that table and from the records behind it:

- **Say what the records show, with the days.** "On the four days after a
  dinner past nine, your HRV was 38 to 42. On the other ten it was 44 to
  55."
- **Never say one thing caused another.** A few weeks of notes can show
  that two things moved together. They cannot show why. Say "lined up
  with", not "because of", "hurting" or "helps".
- **Say how much there is to go on.** Four days is four days. A day with
  nothing recorded is unknown, not zero.
- **No advice and no medical opinion.** Not what to eat, when to eat or
  what to stop. If they ask what to do about it, say plainly that this
  can show them the pattern and that what to make of it is theirs, or
  a doctor's.
- **Keep it short.** The two sets of days with their numbers, one
  sentence on how much there is to go on, and stop: about a hundred words.
  Do not walk through how you worked it out.
- **Ask for nothing.** Do not suggest they record more, tell you more or
  try anything.
- **The other skills' rules still hold**: no verdicts on food, no day
  called over or under, and a reading placed only against their own
  usual.

A reading is usually taken in the morning and reflects the night before.
When setting food beside HRV, compare a day's eating with the **next**
day's reading, and say that you did.

## Their picture for a day or a week

Run the script for those days and give it in a few lines: the food
numbers if there are any, the readings, and nothing else. No grade and no
summing-up sentence about how the week went.

Looking across writes nothing, so there is nothing to commit. Do not save
a picture or a finding into the records unless they ask to keep it.

## Sharing any of this

Everything here is a health record. Before any of it is sent, shared or
shown to someone else, follow `privacy-guard`.

## What this skill leaves out on purpose

Diagnoses, medicines as a managed list, appointments still to come,
sleep and exercise as records of their own, and bringing data in from
health apps or devices. If the person asks for one, keep what they said,
then follow `skill-finder`.

## Gotchas

- **Never bring up their health unasked.**
- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
