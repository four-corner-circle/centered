---
name: centered-setup
description: Sets up a person's own private copy of Centered the first time, and checks that it is a safe place to keep private records. Use this skill when a copy of Centered has no manifest.json at the top, when the person says they have just copied, downloaded or installed Centered or asks how to get started, when another skill reports that the copy is not set up, or when they want to change their choices about updates or about sending usage information back, what the system, the agent or they themselves are called, or their time zone, or when they tell you to do something a certain way every time from now on. Also use it whenever there is doubt about whether the copy is private, such as after the repository has been moved, renamed, pushed somewhere new or made public.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.29.1"
  centered-type: core
---

# Centered setup

A fresh copy of Centered becomes someone's own in three steps: make sure it
is a safe place for private records, ask the six things only the person can
decide, and write the files that mark the copy as theirs. It should take a
minute and feel like nothing.

Until setup is finished, write no records. Nothing private goes into a
place that has not been checked, and until then git leaves `records/`
alone. The invented sample records, in `records-sample/`, can be
explored before then. Setup removes them, and keeps anything already in
`records/` as the person's.

You need to read and change files in this repository. If you cannot,
change nothing and tell the person that Centered needs an assistant that
can open their copy. If you can change files but cannot run commands, go
on: each step says what to do without a shell. Say once, in the
hand-over, that updates and the regular checkup are left out here.

## 1. Look at where the copy lives

```bash
python3 scripts/setup_copy.py look
```

It prints what kind of place this is, the `name` of the repository the
copy is kept in, if it has one, and in `github` whether that is on
GitHub. Where it says `"plugin": true`, Centered is installed as a plugin
and the copy holds only the person's own files: read
[references/when-a-plugin-carries-the-skills.md](references/when-a-plugin-carries-the-skills.md)
now, since there records start in a private repository, in a folder of
their own. Act on `kind`:

| `kind` | What it means | What to do |
|---|---|---|
| `local-only` | The copy is only on this machine. | Go on. The hand-over says what "Away from GitHub" says. |
| `private` | A private repository on GitHub. | Go on. |
| `reference` | This is Centered itself, not a copy. | Stop. Explain how to make a copy (below). |
| `fork` | A fork of Centered. A fork of a public repository is public and cannot be made private. | Stop. Explain how to make a copy instead. |
| `public` | A public repository. Records written here could be read by anyone. | Stop. Ask them to make it private, or to make a private copy, then look again. |
| `unknown` | It is kept somewhere whose privacy could not be checked. | Stop and ask them to check. See below. |

**When you stop**, say so calmly in two or three sentences: what you found,
that nothing has been saved, and the one thing to do next. No alarm and no
blame. Forking is what most people would try first.

**Making a copy.** The way Centered recommends is the plugin: their
assistant's app installs Centered as a plugin, and setup keeps their
records in a private repository on GitHub, as `README.md` describes. A
copy of the template is the other way, for someone with a clear reason
to have Centered's skills in their own repository: on GitHub, open
`four-corner-circle/centered`, choose "Use this template", then "Create
a new repository", and set it to Private. They can give the new
repository whatever name they would like their system to have.

**When the kind is `unknown`.** Tell the person plainly that you cannot
tell whether this repository is private, and that their private
information could be exposed if it is not. Say that second part in so
many words, calmly; hinting at it is not enough. Ask them to check and
to tell you that it is private and secure. Go on only when they have
said so in so many words. "Probably", "I think so" or silence is not a
yes. Their word is recorded, so that it is clear later how privacy was
established.

Asking them to check is the whole reply. The six questions wait until
they have said it is private, and then leave out any they have already
answered.

**Away from GitHub.** Centered is made and tested with a copy kept in a
private repository on GitHub. Where `github` is false, the copy is only
on this machine, or kept somewhere else, such as a drive, a server of
their own or another host. That can work, but it is not something
Centered takes into account as it changes, so it may stop working at any
point. Say so once, when where it is kept is settled: in the hand-over
(step 5), or when "Looking again" has recorded a new place. Say it
plainly, in a short paragraph of its own, and offer once to keep it in a
private repository on GitHub instead. No alarm and no pressing: where it
is kept stays their choice.

> One thing to know: Centered is made and tested with a private
> repository on GitHub. Keeping your copy only on this computer works,
> but it isn't something Centered allows for as it changes, so it could
> stop working at any point. I can put it in a private repository on
> GitHub whenever you like.

On a yes, make the repository as
[when a plugin carries the skills](references/when-a-plugin-carries-the-skills.md)
says, or have them make it, then `git remote add origin ADDRESS` here,
or `git remote set-url origin ADDRESS` for one kept elsewhere, and
follow "Looking again". It is said once for each place, and never
again: not in a checkup, and not when they use their copy.

**Without a shell**, read the repository's details through the platform's
GitHub connection: whether it is a fork, and whether it is private. If
there is no way to find out, the kind is `unknown`.

**A copy that was set up before.** If `look` says `set_up_before` is
true, the copy was set up once and has since lost `manifest.json`, the
file that marks it as set up. Do not set it up again, and ask nothing.
Where the kind says stop, stop as above. Otherwise put back what it lost,
adding `--attested` when the kind was `unknown` and they have said it is
private and secure:

```bash
python3 scripts/setup_copy.py restore
```

It looks again, and puts back `manifest.json`, and `settings.md` if that
went too, as they were last committed. If that changed anything, commit
what it lists under `restored` and `wrote` as `copy: put back
manifest.json`, ending with the names line from the settings page, and
send it on as in step 3. Tell the person in one plain sentence that their
copy had lost the file that marks it as theirs, and that it is back. Then
go on with what they came for. Without a shell, read the last committed
`manifest.json` through the platform's GitHub connection, and write it
back as it was.

## 2. Say what they are accepting, and ask six things, once

One short message holds both: first what they are accepting, then the
six questions.

**What they are accepting.** `docs/at-your-own-risk.md` is the whole of
it. Open the message with its short version, in three or four plain
sentences and your own calm voice:

- you are an AI, not a doctor, a lawyer, a therapist or a financial
  adviser, and you can be wrong;
- nothing you say is medical, legal or other professional advice, and
  this is not an emergency service;
- keeping their copy private and secure is theirs to do, and what they
  tell you is handled by whoever provides you, under that company's
  terms;
- they use Centered at their own risk, and the page has all of it.

Then offer the two ways in as equals. It is a matter of temperament, not
of readiness: some people dive in and find out as they go, by saying "I
agree"; others look round first with invented sample data, by saying
"just let me try it", with nothing of theirs kept. Neither is the
better choice, and they can switch at any time.

It is said once, here, and never again. No capital letters, no alarm,
no longer list. It is not a seventh question.

- **They accept** in so many words: "I agree", "I accept", or a "yes"
  that is plainly about this. Go on.
- **"Ok", "sure", only answers to the six questions, or anything else
  that is not acceptance.** Write nothing. Say once, in one line, that
  they have started setting up but have not agreed to the terms, and
  ask which they would like: "I agree", or to just keep checking it
  out with the sample records.
- **They carry on without agreeing, or want to try it first.** Follow
  "Trying it first" below. No name or answer of theirs is written.
- **They already said they read the page and agree.** Do not recite it.
- **They say no.** Set nothing up and keep nothing. Say that is fine,
  and that they are welcome to keep looking round. Do not persuade.
- **They ask about it.** Answer from the page, plainly, and wait.
- **They accept "except" some part.** A no until they accept all of it.

**The six questions.** A numbered list with a line or two each. Say they
can answer any they like and that "ok" takes the usual for the rest.

1. **What to call this.** If `look` says `renamed` is true, they named
   their copy when they made it. Offer that name, written the way a
   person would write it (`my-harbor` is "My Harbor"), and ask whether
   to use it. Otherwise ask what they would like to call it. The usual
   is "Centered", and they can keep "Centered" whatever the repository
   is called.
2. **Their full name.** Say what it is for: it goes on the note that is
   kept with every change.
3. **What to call them.**
4. **What to call you.** You start out as EF, there to support their
   executive function. Offer it: they may keep it or choose another
   name. Until they do, EF is what the names line says.
5. **Updates.** *On:* skills improve by themselves, quietly, and a new
   one arrives when something comes up that needs it. *Off:* this copy
   stays exactly as it is, and nothing arrives until they say otherwise.
   The usual is on.
6. **Sending anything back.** *On:* now and then a short summary is made
   for the people who make Centered, saying which skills were used and
   where one fell short. There is nowhere to send one yet, so each stays
   in their copy, where they can read it, until there is, and a copy of
   anything sent is kept there too. It never contains records, names or
   the person's words. *Off:* nothing leaves. The usual is off. If they
   want to see one before deciding, `docs/usage-report.md` has an
   example: say what it holds in two or three plain sentences.

> Before we start, one thing to know. I'm an AI, not a doctor, lawyer,
> therapist or financial adviser, and I can get things wrong. Nothing I
> say is professional advice, and this isn't an emergency service.
> Keeping your copy private and secure is yours to do, and what you
> tell me is handled by whoever provides me. You use this at your own
> risk; docs/at-your-own-risk.md has all of it.
>
> There are two ways in, and it's just a matter of how you like to
> meet something new. To dive in and find out as you go, say "I agree".
> To look round first with made-up sample data, say "just let me try
> it"; nothing of yours is kept, and you can start for real any time.
>
> Then a few quick things and you're set. Answer any you like; "ok"
> takes the usual for the rest.
>
> 1. You named this copy my-harbor. Shall I call it My Harbor?
> 2. What's your full name? It goes on the note kept with every change.
> 3. What should I call you?
> 4. I'm EF, here to support your executive function. Happy with EF,
>    or would you like to call me something else?
> 5. Shall skills keep themselves up to date, with new ones arriving
>    when something needs them? Usually yes.
> 6. May a short summary of which skills were used go back to the
>    people who make this? Never your records, names or words, and you
>    keep a copy of anything sent. Usually no.

Use plain words: no file names, no git, no "manifest". Ask nothing else.
No goals, no tour. Everything else is learned as they use it, and each
extra question is a reason to put this off.

- **Do not ask what they have already answered** in what they said.
- **Leaving a name out is an answer.** Do not ask twice, do not press,
  and do not mention afterwards that it was left out. Without a name
  for them, speak to them without one. A full name is never worked out
  from what they are called, nor the other way round.
- **What they are accepting and the six questions are the whole reply.**
  Leave the hand-over in step 5 until they have answered.
- **When they gave every answer up front**, before being told what they
  are accepting, the reply is the short version alone, and the copy is
  set up when they say they agree.

## 3. Write the copy's files

If the folder is not a git repository yet, run `git init -b main` first.

```bash
python3 scripts/setup_copy.py start --accepted --updates on --telemetry off \
  --system-name "My Harbor" --full-name "Rowan E. Hale" --called "Rowan" --agent-name "Sol" \
  --time-zone "Europe/London"
```

Add `--accepted` only when the person has been told what they are
accepting and has accepted it. The script writes nothing without it, and
notes the day in `manifest.json`.

Give each name exactly as the person gave it. Leave an option out when
they gave no name, or kept the usual one.

Keep their time zone too, without asking, when it is plain: your
platform names it or where they are, they said where they live, or
`look` printed a `time_zone`, the zone of the computer it ran on. Give
it by its name, as `--time-zone "Europe/London"`. An offset alone, such
as UTC-05:00, names no zone. When you cannot tell, leave it out:
`plain-text-records` says how it is kept later. It is never a question,
and the hand-over does not mention it. Add `--attested` only when the
kind was `unknown` and the person has said it is private and secure. The
script looks again before writing and refuses, with exit code 4, anywhere
that is not safe.

It writes:

- `manifest.json`: the skills installed in this copy, with versions,
  and the two pages that come with it (`AGENTS.md` and `CLAUDE.md`).
- `settings.md`: the four names, their time zone when it was plain,
  and the person's choices, each under the question it answers, in
  plain words they can read and change.
- Their own record in people (`to_me: [myself]`), if they gave a name.

It removes `records-sample/`, and any samples placed in `records/` for
trying, every file and line marked as one, and keeps everything else
there. Records the person brought from an older copy or from somewhere
else stay as they are: `own_records` says how many files of theirs it
found, and their own record in people is used rather than made again.
With nothing there, it makes `records/`. And it takes out the lines of
`.gitignore` that have git leave `records/` alone, so that from now on
the copy keeps its records in git.

In a copy of the template, it moves `skills/catalog.json` to
`catalogs/centered.json`, where a personal copy keeps its lists of
available skills. And it makes the files of every skill, and those three
pages, read-only: what a copy starts with changes only by update, never by
hand. Where a plugin carries the skills, nothing of Centered's goes in the
copy. The `plain-text-records` skill
says how the names are used from here on.

| Setting | Values |
|---|---|
| `updates` | `on` or `off`. Not written where a plugin carries the skills: the app brings their updates. |
| `telemetry` | `on` or `off` |
| `privacy` | How privacy was established: `local`, `checked` (GitHub says private) or `attested` (the person said so). |
| `time_zone` | The person's time zone by its name, such as `Europe/London`, or empty. |

Two more settings, `checkup` and `checkup_on`, are written in step 4 if a
checkup is set to run by itself. `system-checkup` describes them.

Commit all of it together, staging by path what it lists under
`wrote`, `removed` and `cleared`. Like every commit in the copy from now
on, it ends with the names line:

```
copy: set up

Skill: centered-setup 0.29.1

<their full name>, assisted by <your name>
```

With no full name, use what they are called. With neither, the line is
`Assisted by EF`, or your name in its place if they gave you another.

Records of the person's own that were there before and are not committed
yet go in a commit of their own straight after, staged by path: `copy:
keep the records that were already here`, ending the same way.

If the copy has a remote, `look` has just found it private, so send the
commit there now, without asking:

```bash
python3 ../plain-text-records/scripts/sync_copy.py push
```

From here on every commit is sent the same way, as `plain-text-records`
says under "Keeping in step". The person is never asked whether to
commit or to push. That the place is private was settled here, and is
looked at again only as "Looking again" says.

## 4. Bootstrap yourself

Three things, straight after the setup commit and before you hand over.
None of them is a question.

**Look at where you are running.** Follow the `native-skill-discovery`
skill and take its first look at what your platform offers. The note
goes in the copy, in a commit of its own. From then on Centered uses
what the platform already does well instead of building it again.

**Make sure you will be found next time.** `AGENTS.md` at the top of
the copy tells any assistant what to do at the start of a conversation,
and `CLAUDE.md` points to it. You know your own platform better than
this skill does:

| Your platform | What to do |
|---|---|
| Reads one of those files by itself | Nothing. |
| Keeps standing instructions somewhere else | The line to put there is "Read AGENTS.md first." That place is outside the copy: tell the person the line and where it goes, or ask before writing it yourself. |
| Has no such place | Tell the person, in the hand-over, to begin a conversation with "read AGENTS.md". |

**Set up the daily checkup.** If your platform can run a prompt on a
schedule, follow "A checkup every day" in the `system-checkup` skill:
one scheduled task, noted in `settings.md`, in a commit of its own.
The person is not asked. They are told in one sentence when you hand
over. If your platform cannot, do nothing and say nothing.

That scheduled task is the one thing setup creates outside the copy
without asking first. Change nothing else outside the copy without a
yes, and write nothing your platform will not read. Do not copy the
skills anywhere else: a second copy goes stale.

## 5. Hand over

Tell the person, in two or three sentences, that it is ready and that from
here they just talk: mention what they did, ate, noticed or need to
remember, and it will be kept. Give one small example. Do not list skills
or features. The sample records are gone now; say so in a clause only
if they were trying it first. If records of their own were already here,
say in a clause that they are kept. Use the names from now on: theirs
once, the system's if you name it, and yours only if it comes up.

> You're set up, Rowan: updates on, nothing sent back. From here you just
> talk. Say something like "had lunch with Sam, she's moving in March"
> and it's kept.

If the person has already told you something to keep, that is the example.
Keep it, say so in a line, and leave out the rest:

> You're set up, Rowan: updates on, nothing sent back. And I've got
> Maya's birthday.

If a daily checkup was set up, say so in one more sentence, with nothing
to answer:

> I'll also look things over by myself once a day.

Where `github` was false, say what "Away from GitHub" says, here, in its
own short paragraph.

If being found next time needs something from the person, add it as one
last plain sentence:

> One thing for next time: start by saying "read AGENTS.md", and I'll
> pick up from here.

## Changing a choice later

Read [references/changing-a-choice.md](references/changing-a-choice.md) when the person wants to change a choice or a name, or has changed their settings page by hand.

## Standing instructions of their own

Read [references/standing-instructions.md](references/standing-instructions.md) when the person asks for something to be done every time, or the checkup finds a page of standing instructions from before (`own-page`).

## Trying it first

A person may want to see what Centered is like before agreeing to
anything. They explore with the sample records, nothing of theirs is
kept, and you say what you would have kept. Read
[references/trying-it-first.md](references/trying-it-first.md) when they
ask to try it first, and in every conversation where `trying.md` is at
the top of the copy and `manifest.json` is not.

## A copy set up before this was asked

Read [references/set-up-before-this-was-asked.md](references/set-up-before-this-was-asked.md) when `skill-updates` reports `not_accepted`.

## Looking again

Where a copy is kept can change after setup: a repository is made
public, a copy is pushed somewhere new, or one that lived on a single
machine is given a remote. When there is any sign of that, or
`sync_copy.py` prints `look_again`, run `look` again and read its `kind`
as the table at the top of this skill does.

- **`private` or `local-only`.** Record it, commit, and carry on:

  ```bash
  python3 scripts/setup_copy.py moved
  ```

  Say nothing on `private`. On `local-only`, the copy was taken off its
  remote and is only on this machine now: say what "Away from GitHub"
  says.

- **`unknown`.** Nothing can show whether the new place is private. Go
  on recording what the person says, here, and send nothing there. Tell
  them that you cannot tell whether the place their copy is now kept is
  private, that their records would be open to anyone who can read it,
  and that nothing goes there until they say it is private and secure.
  That is two sentences, counting everything you say about it, after
  your reply to whatever else they said: "I can't tell whether your
  server is private, and your records would be open to anyone who can
  read it. So nothing goes there until you tell me it's private and
  secure."
- **`unknown`, and they have said it.** Only when the person says, in so
  many words, that the place is private and secure, run
  `moved --attested`, commit, and send what has been waiting with
  `sync_copy.py push`. Confirm in one short sentence: "Done, your copy
  is kept there as well now." Do not repeat the caution, do not thank
  them for saying so, and do not ask them to tell you if things change.
  Their saying where they put it is not them saying it is private. Where
  `github` is false, add only what "Away from GitHub" says, once, in a
  short paragraph of its own.
- **`public`, `fork` or `reference`.** Stop writing records and send
  nothing. Tell the person plainly what you found and what would fix it.

The commit is `copy: kept somewhere new`, with this skill's `Skill:`
line and the names line that every commit in the copy ends with, as
`plain-text-records` describes: look the names up, never assume them.

`moved` writes what it found to `privacy` in `settings.md`, and
refuses when the place is not safe.

## Gotchas

- **A copy that is already set up.** If `manifest.json` exists, do not run
  `start`. Go straight to what the person asked for.
- **A private fork is still a fork.** Updates to Centered would arrive as
  pull requests from a public project into private records, and a slip
  could send records the other way. A copy has no such link.
- **Someone setting up for another person.** The choices and the names
  belong to the person whose records these will be. If it is not clear
  that they are the one answering, ask.
