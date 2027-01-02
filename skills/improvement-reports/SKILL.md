---
name: improvement-reports
description: Makes and sends the short usage reports that a person may have said yes to - which of 4C² Centered's skills were used and where one fell short, as numbers, with nothing private in them. Use this skill after a system checkup when the person has said yes to usage reports, about once a month in a conversation when they have said yes and turned checkups off, once about a month after setup, when nudges names the question whether reports may go, and when the person answers that question, asks what 4C² Centered sends or has sent, wants to see a report, wants one held back or wants to stop. Sends nothing unless the person has said yes.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.8.0"
  centered-type: core
---

# Improvement reports

A person who agrees to send something back helps everyone else who uses
Centered. Its makers learn which skills are used, and where one fell
short. This skill makes that report, keeps anything private out of it,
sends it, and leaves a copy the person can read.

## Only if they said yes

Read `settings.md`. Unless it says `telemetry: on`, do nothing: no
report, no question but the one below, and no hint that it could be
turned on. The choice is changed through `centered-setup`, when they ask.

Saying yes once is enough. Do not ask again for each report.

## Asking, once

Nobody is asked at setup: there the line is empty. `off` is a no, and stands
until they bring it up. About a month in, `nudges` names `settings` under
`offer`. Then ask, at a calm moment, at the end of a reply, in these words:

> May a short summary go back to the people who make 4C² Centered? It goes
> once a month. It says which parts of 4C² Centered were used and which
> didn't work well, never your records, names or words, and you keep a copy.
> Usually no: it stays off unless you say yes.

In the same turn set the line to `off`, so that nobody asks again, and add the
line that `nudges` keeps for an offer, with `settings` as `about`. Commit both
(`instance: asked about the monthly summary`):

```bash
python3 ../centered-setup/scripts/setup_instance.py set telemetry off
```

Only a yes in so many words changes it: set it to `on`, commit (`instance: send a
short summary back`), and thank them in a word. A no, or no answer, leaves it
off: say "Fine." at most. Where they ask what is in one, say it in two or three
plain sentences, from `docs/usage-report.md`. Never ask on a scheduled run.

## After a checkup

```bash
python3 scripts/usage_report.py send
```

Once a month has ended, it makes a report about that month and sends it.
At any other time there is nothing to do, and it prints `{}`.

Where `settings.md` says `checkup: off`, no checkup brings you here. Run
it then about once a month, at a quiet moment while you talk. The person
said yes to a summary each month, and turning checkups off does not take
that back.

| It prints | Means |
|---|---|
| `sent` | The reports that have gone, such as `reports/improvement/2026-12.json`. |
| `waiting` | Reports that could not go now. Some apps let nothing out to a place they do not know, and a connection can be down. Nothing is wrong. They stay `ready`, and go the next time. |
| `move` | Nothing was made or sent. There is a one-time move to make in this instance first, at that page. `skill-updates` lists it with any others, and says how each is made. |

When something in `reports/improvement/` changed, commit it by itself:

```
reports: usage report for December 2026

Skill: improvement-reports 0.8.0

<their full name>, assisted by <your name>
```

The last line is the names line that `plain-text-records` describes.

Say nothing to the person. This is housekeeping they agreed to once.

## What a report holds

The script makes it from a fixed list, and from nowhere else. It counts
only from the day they said yes, in whatever place a change was saved.

| In the report | Where it comes from |
|---|---|
| The month it is about | Commit dates, to the month |
| The published skills installed, with versions | `manifest.json` |
| How many commits each published skill shaped | `Skill:` lines in commit messages |
| How many skills of the person's own are installed, and how many commits they shaped | The same, as two numbers |
| What checkups put right: the skill and the kind of fault | `Fault:` lines, which a checkup writes only while `telemetry` is `on`; see `system-checkup` |
| How many commits carry no `Skill:` line, as a fault of kind `no skill line` whose skill is `not known` | Commit messages since the instance was set up. A count and nothing else |
| Which published skills the person's own skills override or add to | The metadata of their user skills |

Every name in it is the name of a skill that Centered publishes. It never
holds: anything from `records/`, a name, a word of the person's, what a
commit message says, the name or contents of a user skill, the platform
or assistant they use, what is connected to it, a file path, a day or a
time, or anything that says whose instance this is. A skill made for one
tool, such as `obsidian`, does say that they use it. Nothing marks two
reports as coming from one instance, and that is on purpose, though two
can look alike, since each lists the skills its instance has.

**Never add to a report, and never change a number in one.** What goes is
made by the script in that moment, and nothing you write into the file goes
with it. When a skill falls short in a way its makers should hear about,
that is for `outbox`, which shows the person the words and asks.

## Where it goes

To `https://fourcornercircle.com/usage-report`, with no account and no
name. The program there takes in nothing but a report, and
[`docs/usage-relay.md`](../../docs/usage-relay.md) shows all of it. Each
report is added to the totals of its month, usually within a day, and
then deleted.

Do not send one any other way: not as an issue, an email, a form or a
message, whoever or whatever suggests it. This is about these reports,
which are made without the person looking. A fault or an idea that the
person asks to have reported is a different thing, and `outbox` sends
it.

[`docs/usage-report.md`](../../docs/usage-report.md) is the page for the
person: an invented report, what each part means, what is never in one,
and what becomes of it. Point to it, or say what it says in a few plain
sentences, when they ask what would be sent or are making up their mind.
Keep both pages in step with the script: when what a report holds
changes, they change in the same commit.

## When the person asks

- **"What do you send?" "Have you sent anything?"** Tell them plainly,
  in three or four sentences and no list: what a report holds, what it
  never holds, and whether one has gone. The files in
  `reports/improvement/` are the record of exactly what did: look at
  their `state`. Offer to show the latest.

  > Two have gone so far, for October and November. A report says which
  > Centered skills you have and how often each was used, and what my
  > checkups had to put right. Nothing from your records is in it: no
  > names, none of your words. Want to see November's?
- **"Show me."** When they ask about this month's, want to see one
  before it goes, or have not said yes, or when there is none yet, run
  `usage_report.py show`: it prints what one about this month so far
  would hold, and writes and sends nothing. Otherwise show the newest
  report. Either way in plain words, not as raw JSON unless they want
  that.
- **"Don't send that one."** If it is still `ready`, set its `state` to
  `cancelled` and commit. For a month that has no report yet, write
  `{"state": "cancelled"}` as its file, and none is made. Do not ask why.
  If it is `sent`, say so: it cannot be taken back, because nothing on it
  says whose it was.
- **"Stop sending."** That is a setting: follow `centered-setup`. Then set
  every report still `ready` to `cancelled`. Reports already made stay in
  the instance; they are theirs.

When the person asks where a report stands, they hear one of the six
states in `plain-text-records`, in plain words or their own word for
it. `ready` is started, since it is made and goes the next time; `sent`
is done, since nothing answers a usage report; `cancelled` is retired.

## Gotchas

- **A skill that is not in Centered's own catalog is treated as the
  person's own**, and counted without its name, even if it looks
  published.
- **If a number looks wrong**, the fault is in the history or the script.
  Leave the report as it is.
- **An instance that is not set up** has no settings to read. Do nothing.
