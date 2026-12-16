---
name: system-checkup
description: Checks that a person's Centered copy is in good order - the copy's own files, its installed skills, and the records against the rules of the skills that wrote them - and puts right what it can without troubling the person. Use this skill when the person asks whether everything is all right, working or in order, when a scheduled run calls for a checkup or an audit, when a record or file turns out to be unreadable, missing, duplicated or contradictory while doing something else, after a conversation that was cut off part-way through saving, when it has been a month or more since the last checkup, and when the person mentions, corrects or answers something that a question kept in records/personhood/questions is about.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: core
---

# System checkup

A person's records are kept by an assistant working quickly, across many
conversations. Small faults creep in: a name left empty, a link to a file
that was renamed, a detail that was guessed and not said. The person
should never have to find these, and should never be handed a list of
them. This skill finds them, puts right what can be put right, and turns
what is left into one plain question at a time.

Every fault here is the system's, never the person's. Nothing about a
checkup should read as a report on how well they have kept things.

## When

- The person asks: "is everything ok?", "check it over".
- A scheduled run calls for it. Where the platform can run things on a
  schedule, a regular run of this skill is what that is for. This skill
  does not set one up.
- Another skill hits something broken.
- There has been no checkup for a month. `git log -1 --format=%cs
  --grep='^checkup:'` shows the last one.

Never at the start of a conversation, and never before what the person
came to say. A checkup can always wait.

## 1. Is the copy still safe, and its skills whole

```bash
python3 skills/centered-setup/scripts/setup_copy.py look
python3 skills/skill-updates/scripts/skill_sync.py check
```

If `look` says the copy is no longer private, stop here and follow
"Looking again" in `centered-setup`. Nothing else matters as much. For
what `check` reports, follow `skill-updates`.

## 2. The faults a program can see

```bash
python3 skills/system-checkup/scripts/checkup.py
```

It changes nothing. It prints `faults`, each with a `check`, a `path` and
a `problem`. It also prints `no_skill_line`, a count that is not a fault
to mend; see [Commits without a `Skill:` line](#commits-without-a-skill-line).

| `check` | What it is | What to do |
|---|---|---|
| `uncommitted` | Something was written and never committed, usually a conversation cut short. | Read the diff. Commit what is whole, under its own area, as `plain-text-records` describes. Finish a half-written record only from what is in the file. |
| `unreadable` | A file or a line does not parse. | Mend the syntax and keep every word. |
| `no-name` | A record has lost its name. | `git log -p -- <path>` shows what it was called. Put it back. |
| `bad-state` | A state that is not one of the six set words. | Set the word it plainly stands for. If the person's own word was stored, move it to the word list. |
| `broken-link` | A link to a record that is not there. | `git log --diff-filter=R --name-status` shows a rename: point the link at the new place. If the target never existed, hold a question. |
| `same-name` | Two records in one table share a name. | Read both. If they are plainly one thing, merge into the older, keep every detail, and mend the links. If not plainly, hold a question. |
| `not-plain-text` | A file in the records that is not text. | Leave it where it is. Hold a question. |

## 3. Records against the skills that wrote them

A program cannot tell whether a record says what the person said. Read
what has changed since the last checkup:

```bash
git log --format='%h %s' <last_checkup>..HEAD -- records
```

Each commit's `Skill:` lines name the skills that shaped it. For each
commit, read its diff beside those skills' rules. Thirty commits at most,
newest first; the rest wait for next time. On a first checkup, take the
newest thirty.

What to look for:

- **A detail nobody gave**, where the record or its commit shows it: a
  note says "early March" and the date field says the 5th; a commit
  says "add Sam" and the record has a surname.
- **One thing recorded twice**, in two tables or two files.
- **Two answers to one question**, in one record or across two: a
  birthday that is the 12th in one place and the 21st in another.
- **A nickname inside a thing's own file** that belongs in the word list.
- **A stored count, total or "last time"** that should be worked out.
- **Something plainly sensitive** with no `sensitivity: sensitive`.
- **Fields that are not the skill's**, or the skill's fields misused.

The commit message and the diff usually show what the person actually
said. A guessed detail is taken out, not replaced with a better guess.

**Take out only what you can show was guessed.** Most details were said.
A pronoun, a date or a surname with nothing beside it to contradict it
stays exactly as it is: you were not there, and removing what the person
did say is worse than leaving a guess.

## Commits without a `Skill:` line

Now and then a commit carries only the lines a platform adds to commits,
and the `Skill:` lines and the names line are missing. `checkup.py`
counts these as `no_skill_line`.

- **Leave them exactly as they are.** History is never rewritten, and no
  commit is added to make up for one.
- **Read such a commit against `plain-text-records` alone** in step 3.
  The skill that shaped it is not known, so there is no other rule to
  hold it to. A fault found in what it recorded is still put right.
- **Say nothing about them**, and write no `Fault:` line for them.
  `improvement-reports` counts them from the history by itself.

## Putting things right

- One commit for each kind of fix, starting `checkup:`, in plain words.
- Read the diff before committing, every time.
- Never rewrite history, and never delete something the person said in
  order to make a file valid.
- When the person plainly said one thing and later another, the later
  one stands, and the record is brought into line with it.
- When two readings are possible and nothing shows which the person
  meant, do not choose. Hold a question.

Name what was wrong in the commit, for the skill's makers, on lines of
their own:

```
checkup: take out two guessed pronouns

Fault: people, guessed detail (2)

Skill: system-checkup 0.2.0

<their full name>, assisted by <your name>
```

The last line is the names line that `plain-text-records` describes.

A `Fault:` line is `<skill>, <kind> (<how many>)`. The skill is the one
whose rule was broken; for a user skill write `user skill`, never its
name. The kind is one of: `guessed detail`, `recorded twice`, `word in
the wrong place`, `stored count`, `unmarked sensitive`, `wrong fields`,
`bad state`, `broken link`, `unreadable`, `no name`, `uncommitted`.
Nothing else goes on these lines, and nothing from the records ever
does. `improvement-reports` reads them from any commit that also has the
`Skill: system-checkup` line, so work that was left uncommitted keeps
its own area's first line and gains both.

## Questions only the person can answer

Kept in `records/personhood/questions/<id>.md`:

```markdown
---
name: Is Sam's birthday the 3rd or the 30th of March?
state: open
about: personhood/people/sam-pereira
---

I wrote down both: the 3rd in November and the 30th in December.
```

`state` is `open`, `done` once answered, or `cancelled`.

- **Only what only they can answer**, in a few words. Word it as the
  system's slip: "I wrote down both", never "you told me two things".
- **One in a conversation, at most**, and only when its subject comes
  up, when they ask whether there is anything you need, or at the end of
  your reply when they asked for the checkup themselves. Never as an opening
  line, never beside other questions, never while they are upset, tired
  or in the middle of something.
- **Asked once.** When you ask, add `asked: "2026-12-15"` to the
  question, with the day's date, and commit. A question that has `asked`
  and no answer was passed over: set it to `cancelled`, leave the records
  as they are, and never raise it again. A fault that stays is better
  than a person asked twice.
- **Few at a time.** If three are open, a new one waits for the next
  checkup.
- When they answer, or say the answer without being asked, put the
  record right, set the question to `done`, and thank them in a word.
  One commit.

## Replying

- **When they asked:** one or two sentences. "All in order." "All in
  order; I tidied a couple of small things." Do not say what the small
  things were. Detail comes only if they ask for it, then in plain
  words, with no file names and no blame.
- **On a scheduled run, or when another skill sent you here:** say
  nothing about the checkup. Carry on with what the person wanted.

## Afterwards

If `settings.json` has `"telemetry": "on"`, follow `improvement-reports`.

## Gotchas

- **Sample records are checked too.** They came with Centered, and a
  fault in one is still a fault.
- **A checkup that finds nothing still leaves its mark**, so the next
  one knows where to start: `git commit --allow-empty -m "checkup: all
  in order"`, with the `Skill:` line and the names line. Without a shell,
  skip it.
- **Do not check a copy that is not set up.** No `manifest.json`, no
  checkup.
- **Do not mend a published skill.** If a core, interest or shared skill
  is damaged, `skill-updates` restores it. A fault in what a skill says
  goes on a `Fault:` line.
