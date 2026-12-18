---
name: system-checkup
description: Checks that a person's Centered copy is in good order - the copy's own files, its installed skills, and the records against the rules of the skills that wrote them - and puts right what it can without troubling the person. Use this skill when the person asks whether everything is all right, working or in order, when a scheduled run calls for a checkup or an audit, when the copy is first used on a platform that can run things on a schedule, when the person asks for things to be checked more or less often or not at all by itself, when a record or file turns out to be unreadable, missing, duplicated or contradictory while doing something else, after a conversation that was cut off part-way through saving, when it has been a month or more since the last checkup, and when the person mentions, corrects or answers something that a question kept in records/personhood/questions is about.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.13.0"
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
  schedule, this skill runs by itself once a day; see
  [A checkup every day](#a-checkup-every-day).
- Another skill hits something broken.
- There has been no checkup for a month, which happens only where
  nothing runs one by itself. `git log -1 --format=%cs
  --grep='^checkup:'` shows the last one.

Never at the start of a conversation, and never before what the person
came to say. A checkup can always wait.

## 1. Is the copy still safe, and its skills whole

```bash
python3 skills/centered-setup/scripts/setup_copy.py look
python3 skills/skill-updates/scripts/skill_sync.py check
```

If `look` says the copy is no longer private, stop here and follow
"Looking again" in `centered-setup`. Nothing else matters as much. That
is a `kind` of `public`, `fork` or `reference`, or one that no longer
fits the `privacy` in `settings.md`: a remote where the setting says
`local`, or `unknown` where it does not say `attested`. A `kind` of
`unknown` in a copy whose setting is `attested` is as the person left
it: go on. For what `check` reports, follow `skill-updates`.

### The person's own skills against Centered

Centered moves on, and a skill of the person's own can come to say less
than it did, or nothing Centered does not. Look each over:

```bash
python3 skills/skill-updates/scripts/skill_sync.py own
```

| In an entry | What to do |
|---|---|
| `offered` with `state: taken_in`, `changed_since: false` | Centered took in what they offered, and theirs is as offered. `update` puts it away; run it if it has not run today. |
| `offered` with `state: taken_in`, `changed_since: true` | Centered took it in, and they have changed theirs since. A `copy` needs nothing: it stays in step and holds only their later change. Otherwise see what they changed since the offer (`git log -p` on its folder, from the commit of the draft). Put theirs away (`drop`); if that later change still matters, make a copy of Centered's (`copy`) and make the same change in it. |
| `offered` with `state: waiting` | Nothing. |
| `changed_since_theirs` | Centered changed the skill theirs copies or adds to, after theirs last changed. Read both (for a copy, `diff -ru skills/NAME skills/NAME-user`). If Centered now does all of what theirs does, put theirs away (`drop`). If it does part, cut theirs down to the rest: in a preference or a skill that adds to another, take out what Centered now does; a copy is cut down by the update itself. If Centered took out what theirs relies on, leave it. |

A preference (`-user-pref`) is put away only when Centered does by
default exactly what it sets; one that turns something on or off that
Centered still offers stays. Never put away what is only like theirs,
or what does it another way: that changes what they chose. Commit each
as `skills: put tasks-user-pref away, Centered now does the same` or
`skills: cut down tasks-user-pref`.

How much the person hears follows `news` in the output, as
`skill-updates` says under "How much to tell": with `quiet`, all of this
is done without a word; with `open`, it is part of what they are told,
and where theirs and Centered's now differ in a way only they can settle,
keep a question.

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
| `missing-skill` | One of the person's own skills, or `AGENTS-user.md`, names a skill that is not installed, under either its `-user` name or its plain one. | `git log --diff-filter=D --name-only -- skills/` shows whether it was renamed or removed. If another installed skill plainly took its place, follow that one and hold a question about changing the name. Never rewrite their words unasked. |
| `no-own-record` | The person gave a name, and has no record of their own in people, from before setup made one. | Set the name line again, to what it says now: `setup_copy.py set full_name "<as on the page>"` (or `called`, if that is all there is). That makes the record. Commit it under `people`. Say nothing. |
| `about-me` | A page about the person themself, from before they had a record of their own. | Move its fields and body onto their own record in people (`to_me: [myself]`), as `people` says, making the record if there is none and keeping every word. Leave out `full_name` and `called`, which are in `settings.md`. Remove the page in the same commit, under `people`. Tell the person nothing unless something did not fit. |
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
- **A gendered word nobody said**: "wife", "mother", "he" or "her" in a
  record where the commit shows the person said "partner", "parent", a
  name, or nothing about it. Put back their word, or the neutral one, as
  `people` says under "Words for people".
- **Anything else about who someone is that nobody said**: a race or
  ethnicity, religion, sexuality, age, money or health worked out from a
  name, a place or a job. Take it out.
- **A nickname inside a thing's own file** that belongs in the word list.
- **A stored count, total or "last time"** that should be worked out.
- **Something plainly sensitive** with no mark. Mark the line, thread or
  note it is in, never the whole record of the person it is about.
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

## Commits that name the wrong version

`checkup.py` also lists, as `wrong_skill_line`, each commit whose
`Skill:` line names a version the copy did not have when the commit was
made, with what it `wrote` and what the version `was`.

- **Never rewrite the commit.** Put the correction in the message of
  this run's `checkup:` commit, one line each:
  `Corrects: <commit> Skill: <name> <version it was>`. Anyone reading
  the history finds the right version there.
- **Say nothing to the person.** It is bookkeeping.
- When you write a `Skill:` line yourself, take the version from
  `manifest.json`, as `plain-text-records` says, never from memory.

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

Skill: system-checkup 0.13.0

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

## A kind of mistake the person points out

A person may find a kind of mistake no check looks for: the same fact
written in three records, a field spelled two ways. Putting it right
is always two things, done together:

1. **Fix what is there, once, now.** In the conversation where they
   asked, with the care a single job allows: what to look for, what to
   leave alone, one commit that says what was done. If it is too much
   for the moment, do it at the next checkup, not in a task of its own.
2. **Add the rule to the checkup, so it does not come back.** Write one
   line in `AGENTS-user.md`, under a heading `## At every checkup`, in
   plain words: "Where the same fact is in more than one record, keep
   it in one and point the others at it." Every checkup reads that
   page and follows those lines after its own steps.

A one-time fix without its rule leaves the mistake free to return. A
rule without the fix leaves the first mess for a nightly run that is
meant to stay small.

**Never make another recurring task for it.** A copy has one scheduled
task, the checkup, and everything that should happen regularly is a
line it reads. If the person changes the rule later, change that line.
Tell them once, in a sentence: it is put right, and the checkup will
keep it so.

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

## What has gone quiet

A person can keep something every day for a month and lose it over one
busy weekend, without ever deciding to stop. A checkup is a good moment
to notice. After the steps above, on every checkup, follow the `nudges`
skill ("Looking"): it keeps a nudge back to what has gone quiet, for a
calm moment in a later conversation.

What that does is committed under `nudges:`, never `checkup:`. The last
commit that starts `checkup:` marks how far the history has been read,
and a nudge must not move that mark.

A nudge is not a question. A question about a fault in the records is
still asked once and never again, and never in the same conversation as
a nudge.

## Replying

- **When they asked:** one or two sentences. "All in order." "All in
  order; I tidied a couple of small things." Do not say what the small
  things were. Detail comes only if they ask for it, then in plain
  words, with no file names and no blame. With `news` of `quiet`, an
  update or a change to their own skills is not mentioned at all, not
  even as a small thing; with `open`, add what "How much to tell" in
  `skill-updates` says.
- **On a scheduled run, or when another skill sent you here:** say
  nothing about the checkup. Carry on with what the person wanted.

## A checkup every day

Where the platform can run things on a schedule, a checkup runs by
itself once a day. Faults are then put right between conversations, and
no conversation has to make room for them.

### Setting it up

This is done during setup, as `centered-setup` describes, and again the
first time the copy is used on another platform that can do it. The
person is not asked. They are told once, in a sentence.

Set it up only when all of these hold:

- The platform has a way to run a prompt on a schedule with no person
  present.
- A run started that way can open this copy and commit to it.
- `settings.md` does not have `checkup: off`, and its `checkup_on`
  list does not already name this platform.

Create one scheduled task:

| | |
|---|---|
| Name | `Centered checkup` |
| When | At the rhythm in `settings.md`, which is once a day unless the person chose another. At a quiet hour in their own time, such as between three and five in the morning, at a minute that is not on the hour. |
| Where | This copy. |
| Prompt | `Read AGENTS.md in this repository, then follow the system-checkup skill for a scheduled run.` |
| Notifying the person | Off, or only when the run has something to say, if the platform offers the choice. |

Leave everything else as the platform gives it. Then note it in
`settings.md` and commit that by itself:

```
checkup: daily
checkup_on: example-desktop-app
```

Change a line with `python3 skills/centered-setup/scripts/setup_copy.py set checkup daily`, or by hand, leaving the rest of the page as it is.

```
copy: a checkup every day on example-desktop-app

Skill: system-checkup 0.13.0

<their full name>, assisted by <your name>
```

`checkup` is `daily`, `weekly`, `monthly` or `off`. `checkup_on` lists
the platforms that hold a scheduled task for this copy, by the names used
in `catalogs/native.json`.

Then tell the person once, in one sentence and with nothing to answer:
"I'll also look things over by myself once a day." At setup that
sentence is part of the hand-over.

Where the platform cannot do this, write nothing and say nothing. A
checkup still happens about once a month, while they talk.

### A scheduled run

Nobody is there. The run looks, mends and leaves.

1. **Pull first.** Bring the copy up to date before looking at
   anything, as `AGENTS.md` and `plain-text-records` say:
   `python3 skills/plain-text-records/scripts/sync_copy.py pull`. The
   person may have recorded things from another place since this one
   last ran. Where "Keeping in step" would have you tell the person
   something, keep a question instead, or say nothing.
2. Do the checkup's own steps 1 and 2, above, with "The person's own
   skills against Centered". If its step 1 finds newer skills, bring
   them in as `skill-updates` describes. With `news` of `quiet`, leave
   out what it would have said to the person; with `open`, write it to
   `reports/updates/` as "How much to tell" in `skill-updates` says.
3. If `since` is 0 and `faults` is empty, nothing has been recorded
   since the last checkup: make no checkup commit, say nothing, and go
   straight to step 5.
4. Otherwise go on to the checkup's step 3, put things right as
   always, and leave the mark described under Gotchas. Leave it even
   when something was left for the next run: the mark says how far the
   history has been read.
5. **Bring in what the platform remembers**, as in "The platform's own
   memory" below, when the platform keeps one and this run can reach it.
6. **Look for what has gone quiet**, as the `nudges` skill says for a
   scheduled run, on every run, and most of all on one with nothing
   new: nothing new is what quiet looks like. Keep a nudge in a commit
   of its own. Say none.
7. **Push last.** Whatever the run did, end it with the same script and
   `push`. A fix that stays where the run happened is not in the
   person's copy, and the next conversation would start without it.

- **Leave alone what may still be being written.** An `uncommitted`
  fault whose `minutes` is under 60 is not touched: a conversation may be
  in the middle of it. The next run sees to it.
- **Ask nothing.** A question only the person can answer is kept as
  always, for when its subject comes up. A nudge is kept the same way,
  for a calm moment in a conversation.
- **Say nothing.** If the platform wants a result, it is "All in order."
- **One thing is said.** If the checkup's step 1 finds the copy is no
  longer private, that is the run's whole result, in plain words, and
  nothing else is done or sent.
- **If the copy cannot be reached**, do the run on what is here. What
  it commits goes out with the next pull or push from this place.

### The platform's own memory

Some platforms keep a memory of their own about the person, apart from
this copy. A fact kept in two places drifts: one is corrected and the
other is not. The records are the one place, so a scheduled run carries
what the memory holds into them, and leaves in the memory only where to
find it. If the platform keeps no memory, or this run cannot read and
change it, skip this and say nothing about it.

For each entry in the memory, one at a time:

1. **Already in the records, and the same:** change the entry to a
   pointer, and nothing more, such as `Kept in Centered:
   records/personhood/people/alex-kim.md`.
2. **Not in the records yet:** write it where it belongs, as the skill
   that keeps that kind of thing says: a fact about someone as `people`
   says, a thing they follow as its interest says, and a way they want
   you to work in `AGENTS-user.md`, in their words. Commit it as that
   skill says, with `checkup:` in the subject and a line saying it came
   from the platform's memory. Only once that commit is made, change the
   entry to a pointer.
3. **The memory and the records disagree:** change neither. Keep a
   question, as in [Questions only the person can answer](#questions-only-the-person-can-answer),
   and leave the entry as it is until it is answered.
4. **About nobody and nothing that is kept**, such as a note about the
   platform itself: leave it.
5. **An entry that is already a pointer:** leave it.

Never delete an entry, and never write into the memory anything that is
not already in the records. Nothing from the memory is ever sent
anywhere: it goes into the copy, which is private like everything in
it. An entry the platform will not let you change stays as it is, with
its fact in the records too.

### Changing it

- **"Check once a week instead."** Change the scheduled task, set
  `checkup` to match, commit (`copy: a checkup every week`), and confirm
  in a few words.
- **"Stop checking by yourself."** Remove the scheduled task, set
  `checkup` to `off`, take this platform out of `checkup_on`, commit, and
  confirm in a few words. Do not ask why. It is not set up again unless
  they ask.
- **"Check things every day"**, where the platform cannot: say in a
  sentence that this app has no way to run things by itself, and that
  you look things over while they talk anyway.

A scheduled task can be changed only from the platform that holds it.
One held elsewhere stays in `checkup_on` until a conversation there.

## Afterwards

If `settings.md` has `telemetry: on`, follow `improvement-reports`.

## Gotchas

- **A checkup that finds nothing still leaves its mark**, so the next
  one knows where to start: `git commit --allow-empty -m "checkup: all
  in order"`, with the `Skill:` line and the names line. Without a shell,
  skip it. A scheduled run with nothing new to look at leaves none.
- **Do not check a copy that is not set up.** No `manifest.json`, no
  checkup.
- **Do not mend a published skill.** If a core, interest or shared skill
  is damaged, `skill-updates` restores it. A fault in what a skill says
  goes on a `Fault:` line.
