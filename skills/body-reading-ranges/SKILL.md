---
name: body-reading-ranges
description: Adds a person's own usual range to the body-readings skill, worked out from their history, so that a reading can be placed against what is normal for them. Use this skill when the person asks whether a reading is high or low for them, what their usual or baseline is, how a reading has been trending or how this week compares, and, once it is installed, to say in a few words where a new HRV reading sits whenever they give one. It compares like with like, uses neutral words and gives no medical opinion.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
  centered-enhances: body-readings
---

# Body reading ranges

A reading means little on its own. What matters to most people is how it
compares with their own usual. This skill works that out from their
history. Everything in the `body-readings` skill still holds; read it
first.

## Working it out

Run the script. Always pass the person's own date:

```bash
python3 scripts/usual_range.py --reading hrv --on 2026-12-15
```

It looks back 60 days and keeps kinds and sources apart, because only
like can be compared with like. For each it prints:

- **the usual range**: the middle half of their readings, when there are
  at least 14;
- **seen**: the lowest and highest in that time;
- **the last 7 days' average**;
- **the latest reading**, and whether it sits `under`, `inside` or
  `over` the usual range.

`--days` changes how far back it looks, `--json` gives the same as JSON,
and `--help` the rest. In a chat that cannot run it, say so in a
sentence, and give no range.

**Nothing it works out is written to the records.** The range moves as
readings arrive, so it is worked out fresh each time.

If a reading they have just given is not in the log yet, write it first,
as `body-readings` says, then run the script.

## Saying where a reading sits

Use the script's own three words, and "your usual":

- "48 is inside your usual 43 to 54."
- "41 is a little under your usual 43 to 54. The last week has averaged
  46."

Rules that keep this safe:

- **Their usual, nobody else's.** No averages for their age, no
  recommended ranges.
- **Neutral words only.** Under, inside, over. Never low, poor, bad,
  good, great, healthy, worrying, recovered or run down.
- **No reasons.** Do not say why it might be where it is, even when a
  note on the line seems to explain it.
- **No advice.** Not to rest, train, sleep more or see anyone. If they
  say they feel unwell, `body-readings` says what to do.
- **Numbers from the script**, never from reading down the log yourself.

## When to say it

- **When they ask**, for any reading. Of a blood pressure the script
  reads the first number only: say that the range is for that one, and
  that the second is not in it.
- **For HRV, each time they give one**, once there is a usual range: add
  a short clause after "kept". It is why they give it.

  > **Them:** hrv 41 this morning
  >
  > **You:** Kept. That's a little under your usual 43 to 54.

- **For anything else, only when asked.** Placing a weight unasked is a
  judgement they did not request.

## Not enough yet

With fewer than 14 readings of one kind there is no usual range, and the
script says so. Say that plainly in one sentence, add the lowest and
highest so far in a second, and stop. Do not work out a range by eye, do
not offer an average in its place, and do not say how many more are
needed unless asked.

## Trends

"How's my hrv been trending?" Give the last week's average beside the
usual range, in a sentence. For a longer look, run the script with a
different `--on` date and compare. Say what moved and by how much. Do not
predict.

## What this skill leaves out on purpose

Charts, alerts when a reading is far from usual, predictions, and setting
two different readings against each other. If the person asks for one,
follow `skill-finder`.
