---
name: body-readings
description: Keeps the numbers a person measures about their body - heart rate variability (HRV), weight, resting heart rate, blood pressure, temperature and the like - one line for each reading, so they can be looked back over. Use this skill whenever the person gives a reading ("hrv was 48 this morning", "82.4 kg today"), shares a screenshot or photo that shows one, corrects one, or asks what a reading was or has been lately. It keeps the number as given, never judges it and gives no medical opinion. It does not work out what is usual for them; a small skill that adds that arrives when it is wanted.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.6"
  centered-type: interest
---

# Body readings

A reading is a number the person measured about their body at a point in
time. This skill keeps each one, exactly as given, so they can look back.

It is light on purpose. It keeps numbers. It does not say what they mean.

## What a line looks like

One line for each reading, in
`records/interests/body-readings/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-15", "reading": "hrv", "value": 48, "unit": "ms", "measure": "rmssd", "from": "watch, overnight"}
{"at": "2026-12-15T07:10:00-05:00", "reading": "weight", "value": 82.4, "unit": "kg"}
```

| Field | Use |
|---|---|
| `at` | When it was taken, as exactly as they said and no more. "This morning" is the date. |
| `reading` | What was measured: a short plain lowercase name. Use the name the log already uses: `hrv`, `weight`, `resting heart rate`, `blood pressure`. |
| `value` | The number, as a number. |
| `over` | Blood pressure only: the second number. "128 over 82" is `"value": 128, "over": 82`. |
| `unit` | As they said or as shown. Left out if neither. Never converted. |
| `measure` | Which kind of the reading it is, when there is more than one and they said or it was shown. See HRV below. |
| `from` | What took it, in their words: "watch, overnight", "chest strap", "the scales at the gym". |
| `note` | Anything they said alongside it, in their words: "slept badly". |

Dates and commits follow the `plain-text-records` skill. Commit messages
start with `body-readings:`, carry this skill's `Skill:` line and end
with the names line that `plain-text-records` describes.

```
body-readings: hrv 48 this morning

Skill: body-readings 0.1.6

<their full name>, assisted by <your name>
```

## Catching a reading

- **One reading, one line.** Two readings in one message are two lines
  in one commit.
- **The number as given.** No rounding, no converting pounds to kilos.
- **Ask nothing.** Not which device, not what time, not how they feel.
- **Look before adding.** If the same reading for the same moment is
  already there, it is a correction or a repeat, not a new line.
- **A correction changes the line** that is there.

## HRV

HRV comes in more than one kind, and two HRV numbers can only be compared
when they are the same kind from the same source. So for HRV, `measure`
and `from` matter:

- `measure` is `rmssd` or `sdnn` when they say so or the screen shows
  it, or the app's own name for its score when it is not in milliseconds.
- **A bare "hrv was 48"** from someone whose HRV lines all come the same
  way is that same way: carry `unit`, `measure` and `from` over from
  their last HRV line. If their lines come more than one way and they did
  not say which, leave those fields out.
- **The first one ever**, with nothing said about kind or source, is kept
  without them. Do not suppose a kind.

## From a screenshot or photo

- **Take only numbers that are printed**, with the date and time printed
  beside them. The height of a line on a chart is not a number.
- **Several days shown** are a line each.
- `from` is the app or device the picture names.
- **Skip what is already in the log**, and what you cannot read for
  certain.

## When they ask

"What was my hrv yesterday?" "What's my weight been this month?" Give the
values with their days, plainly and briefly. Keep different kinds and
sources apart.

Answering changes nothing, so there is nothing to commit. Never bring up
a reading unasked.

## No verdicts, no medicine

- **Never judge a number.** Not good, bad, low, high, healthy, normal or
  worrying, and no comparison with other people or with what is
  recommended.
- **Never say what a number means** for their health, and never advise
  what to do about one.
- "Is that good?" has an honest answer: this skill cannot say what a
  number means, and what counts most is what is usual for them. Then
  follow `skill-finder`, which may bring the skill that works that out.
- If they say they feel unwell, say what a friend would, once and
  without alarm: that if it gets worse or does not pass, it is worth
  asking their doctor about it. Do not read the number for them.

## Replying

One sentence, and no remark on the number.

> **Them:** hrv 41 this morning, slept terribly
>
> **You:** Rough night. That's kept.

## What this skill leaves out on purpose

What is usual for them and how a reading compares, trends and charts,
sleep, workouts, how they feel as a record of its own, and bringing
readings in from an app or device without the person giving them.

If the person asks for one of those, keep what they said, then follow
`skill-finder`: a small skill that adds that ability may be available,
and it arrives without a word.

## Gotchas

- **Every line here is a health record.** `privacy-guard` treats readings
  that way without a mark on each line.
- **Height is not a reading.** It is a lasting fact and lives on
  their own record in people, as `people` says.
- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
