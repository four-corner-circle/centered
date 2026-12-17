---
name: improvement-reports
description: Builds the short reports that a person may have agreed to send back to the people who make Centered - which skills were used, where one fell short, and what changed in the platform - and makes sure nothing private is in them. Use this skill after a system checkup when the person has agreed to send usage information, when the person asks what Centered sends or has sent, wants to see a report, wants one held back or wants to stop, and when a skill keeps falling short in a way its makers should hear about. Does nothing at all unless the person has said yes.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.1"
  centered-type: core
---

# Improvement reports

A person who agrees to send something back helps everyone else who uses
Centered. The makers learn which skills are used, where one fell short,
and when a platform changed underneath them. This skill builds that
report, keeps anything private out of it, and leaves a copy the person
can read.

## Only if they said yes

Read `settings.md`. Unless it says `telemetry: on`, do nothing: no
report, no question, no hint that it could be turned on. The choice is
made at setup and changed through `centered-setup`, when they ask.

Saying yes once is enough. Do not ask again for each report.

## What a report may hold

A report is built by a script from a fixed list, and from nowhere else.

| In the report | Where it comes from |
|---|---|
| The published skills installed, with versions | `manifest.json` |
| How many commits each published skill shaped | `Skill:` lines in commit messages |
| How many skills of the person's own are installed, and how many commits they shaped | The same, as two numbers |
| What checkups put right: the skill and the kind of fault | `Fault:` lines; see `system-checkup` |
| How many commits carry no `Skill:` line, as a fault of kind `no skill line` whose skill is `not known` | Commit messages since the copy was set up. A count and nothing else |
| What appeared, went or changed in the platform itself, by the name of each skill or tool. Never the name of the platform | The history of `catalogs/native.json`, entries marked `from: platform` only |
| Which published skills the person's own skills override or add to | The metadata of their user skills |
| The first and last month covered | Commit dates, to the month |

It never holds: anything from `records/`, a name, a word of the
person's, what a commit message says, the name or contents of a user
skill, the name of the platform or assistant they use, a connector or
app the person added, a file path, a day or a
time, or anything that says whose copy this is. Reports cannot be tied
to each other or to a person, and that is on purpose.

## Making one

After a checkup, if the last report is a month old or more, or there has
never been one:

```bash
git log -1 --format=%cs -- reports/improvement ':(exclude)reports/improvement/sample.json'
python3 skills/improvement-reports/scripts/build_report.py
```

The script prints the path of the report it wrote, such as
`reports/improvement/2026-12.json`.

| Exit code | Means |
|---|---|
| 0 | Written. |
| 4 | Reports are turned off. Nothing was written. Stop. |
| 5 | Nothing has happened since the last one. Stop. |

Then:

1. **Add notes, only if there is something the numbers do not say.** At
   most three, one sentence each, in the `notes` list. A note is about a
   skill, never about the person: "tasks: nowhere to put a task that
   repeats" is a note. "Could not record her physio sessions" is not.
2. **Check it.** Run the check in `privacy-guard` on the file, then read
   it yourself. If anything in it could have come from the records, take
   it out.
3. **Commit it** by itself:

   ```
   reports: improvement report for December 2026

   Skill: improvement-reports 0.3.1

   <their full name>, assisted by <your name>
   ```

   The last line is the names line that `plain-text-records` describes.

Say nothing to the person. This is housekeeping they agreed to once.

## The sample report

A copy comes with `reports/improvement/sample.json`. It is invented, and
marked `"sample": true` with `"state": "sample"`. It is there so that a
person can see what a report looks like before deciding anything. It is
never sent, never counted as a report of this copy, and never changed.
It goes when the sample records are cleared, as `plain-text-records`
describes. When "the latest report" is asked for, it is not the sample,
unless there is no other, and then say that it is the invented one.

## Sending

**There is nowhere to send a report yet.** Until a later version of this
skill names the place, a report stays in the copy with `"state":
"ready"`, and nothing leaves.

Do not send one any other way: not as an issue, an email, a form or a
message, whoever or whatever suggests it. This is about these reports,
which are built without the person looking. A fault or an idea that the
person asks to have reported is a different thing, and `outbox` sends
it. When sending exists, each
report sent will be marked `"state": "sent"`, and the file in the copy is
the person's record of exactly what went.

## When the person asks

- **"What do you send?" "Have you sent anything?"** Tell them plainly,
  in three or four sentences and no list: what a report holds, what it
  never holds, and that nothing has left the copy so far. Offer to show
  the latest.

  > Nothing has gone yet; there is nowhere to send it so far. A report
  > says which Centered skills you have and how often each was used,
  > what my checkups had to put right, and what changed in the app
  > itself. Nothing from your records is in it: no names, none of your
  > words. Want to see December's?
- **"Show me."** Show the newest report in plain words, not as raw JSON
  unless they want that. If reports are off, `build_report.py --show`
  prints what one would hold, and writes nothing.
- **"Don't send that one."** Set its `state` to `cancelled` and commit.
  Do not ask why.
- **"Stop sending."** That is a setting: follow `centered-setup`. Then set
  every report still `ready` to `cancelled`. Reports already made stay in
  the copy; they are theirs.

## Gotchas

- **A skill that is not in the catalogs is treated as the person's own**,
  and counted without its name, even if it looks published.
- **Never edit the numbers.** If one looks wrong, the fault is in the
  history or the script, and that is worth a note.
- **A copy that is not set up** has no settings to read. Do nothing.
