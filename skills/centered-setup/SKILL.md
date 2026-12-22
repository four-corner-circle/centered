---
name: centered-setup
description: Sets up a person's own private copy of Centered the first time, and checks that it is a safe place to keep private records. Use this skill when a copy of Centered has no manifest.json at the top, when the person says they have just copied, downloaded or installed Centered or asks how to get started, when another skill reports that the copy is not set up, or when they want to change their choices about updates or about sending usage information back, what the system, the agent or they themselves are called, or their time zone, or when they tell you to do something a certain way every time from now on. Also use it whenever there is doubt about whether the copy is private, such as after the repository has been moved, renamed, pushed somewhere new or made public.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.32.6"
  centered-type: core
---

# Centered setup

A fresh copy of Centered becomes someone's own in three steps: make sure it
is a safe place for private records, ask the few things only the person can
decide, one at a time, and write the files that mark the copy as theirs. It
should take a minute and feel like nothing.

Until setup is finished, write no records. Nothing private goes into a
place that has not been checked, and until then git leaves `records/`
alone. The invented sample records, in `records-sample/`, can be
explored before then. Setup removes them, and keeps anything already in
`records/` as the person's.

You need to read and change files in this repository. If you cannot,
change nothing and tell the person that Centered needs an assistant that
can open their copy. If you can change files but cannot run commands, go
on: each step says what to do without a shell. The hand-over then
says, once, that updates and the regular checkup are left out here.

## 1. Look at where the copy lives

```bash
python3 scripts/setup_copy.py look
```

Like every skill, this one names its files from its own folder: the
script is in the `scripts` folder beside this page. Run it from the top
of the copy.

It prints what kind of place this is, the `name` of the repository the
copy is kept in, if it has one, and in `github` whether that is on
GitHub. `renamed` says only that the name is not Centered's own, so it
may be one the person chose: it is no sign that anything has moved.
Where it says `"plugin": true`, Centered is installed as a plugin
and the copy holds only the person's own files: read
[references/when-a-plugin-carries-the-skills.md](references/when-a-plugin-carries-the-skills.md)
now, since there records start in a private repository, in a folder of
their own. `"inside": true` means this folder is inside a larger
repository, a project's or one the person keeps many things in. Never
set up or try it there: that repository is not the copy's, and whoever
shares it could read the records. Say so as "When you stop" says, and
offer to set it up in a folder of its own, outside that one. Otherwise
act on `kind`:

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

Asking them to check is the whole reply. What they are accepting and
the questions wait until they have said it is private. When they have,
whether just now or before you asked, do not ask again: `ask` takes
`--attested`, and carries it in `so_far` to `start`.

```bash
python3 scripts/setup_copy.py ask --attested
```

**Away from GitHub.** Centered is made and tested with a copy kept in a
private repository on GitHub. Where `github` is false, the copy is only
on this machine, or kept somewhere else, such as a drive, a server of
their own or another host. That can work, but it is not something
Centered takes into account as it changes, so it may stop working at any
point. Say so once, when where it is kept is settled: in the hand-over
(step 5 words it), or when "Looking again" has recorded a new place. Say it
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

## 2. Ask, one thing at a time

The script leads this step. It holds what is said to the person, word
for word, and it decides when a question is settled, so that nothing is
left out and nothing is settled for them.

```bash
python3 scripts/setup_copy.py ask
```

It prints one step at a time:

- **`say`** is what to tell the person now. Say it as it is written, in
  the language they are writing in, with nothing added and nothing left
  out. A word or two that takes in what they just said may come first
  ("Thanks.", "Harbor it is."). Then stop, and wait for their reply.
- **`replies`** lists what they may answer. Find the one that fits their
  reply, and take the options it says to `add`, or do what it says to
  `do`.
- **`so_far`** holds the options for everything settled up to now.

Then run `ask` again with everything in `so_far` and what their reply
added, and say the step it prints. Go on until it prints `"step":
"ready"`. One step is one message: never two steps together, and never
a list of what is still to come.

```bash
python3 scripts/setup_copy.py ask --accepted --called "Rowan"
```

**First, what they are accepting**, by itself (`"step": "terms"`).
`docs/at-your-own-risk.md` is the whole of it, and `say` holds its short
version and the two ways in: dive in by saying "I agree", or look round
first with invented sample data. It is a matter of temperament, not of
readiness, and neither is the better choice. Nothing is asked in that
message. It is said once and never again, with no capital letters and
no alarm. Add `--accepted` only when they agree in so many words: "ok",
"sure" and answers to the questions are not agreeing, and "Trying it
first" below is where a person who has not agreed goes. When they have
already said that they read the page and agree, add `--accepted` from
the start, and do not recite it.

**Then the questions**, one in each message (`"step": "question"`):
what to call them, their full name, what to call the system, what to
call you, whether skills keep themselves up to date, and whether a short
summary may go back to the people who make Centered. A question is
settled in one of three ways, and in no other:

| The person | Add |
|---|---|
| answered it | the question's own option, with what they said: `--called "Rowan"`, `--full-name`, `--system-name`, `--assistant-name`, `--updates on` or `off`, `--telemetry on` or `off` |
| took the usual answer | `--usual` and the question's name: `--usual assistant_name` |
| said to leave it out | `--skipped` and its name: `--skipped full_name` |

`--usual` and `--skipped` say what the person chose. Never add one
yourself: not because a reply was short, not because they seem in a
hurry, and not to save a question. "I agree" answers none of them.

- **"The usual for the rest"**, in any words, is `--usual rest`: it takes
  the usual for every open question that has one. Their full name and
  what to call them have no usual, so those are still asked, and each
  can be left out by saying so.
- **A copy they named themselves** is offered that name, written the way
  a person would write it (`my-harbor` is "My Harbor"), and told that it
  is Centered otherwise. That one is always asked: `--usual rest` leaves
  it open, since only they can say whether the name they gave is the one.
- **A reply that settles more than one question** adds an option for
  each, as `open` lists them. What they said earlier in this
  conversation counts as well: add it, and it is not asked again.
- **A reply that does not settle the question** adds `--unclear`, which
  prints a second wording of it. That is said once: its `replies` say
  what to do if it is still not settled.
- **Give each name exactly as the person gave it.** A full name is never
  worked out from what they are called, nor the other way round.
- **A name left out is an answer.** Do not press, and do not mention it
  afterwards. Without a name for them, speak to them without one.
- **Ask nothing else.** No goals, no tour, no file names, no git, no
  "manifest". Everything else is learned as they use it, and each extra
  question is a reason to put this off.
- **`"step": "stop"`** means setup cannot begin here. Read `kind` and
  `why_not`: stop as step 1 says, or run `join` where it says to.

Their time zone is never a question: step 3 says how it is kept.

**Without a shell**, read [assets/interview.json](assets/interview.json),
the page the script works from, and do as its `by_hand` says: the same
words, in the same order, one step in each message.

## 3. Write the copy's files

Run `start` with the options `ask` printed under `start` when it was
ready, exactly as they are. Do not build them again from `settled`, and
add nothing but their time zone:

```bash
python3 scripts/setup_copy.py start --accepted --called Rowan --system-name 'My Harbor' \
  --usual assistant_name updates telemetry --skipped full_name --time-zone "Europe/London"
```

It writes nothing without `--accepted`, and notes the day in
`manifest.json`. It writes nothing while a question is open, either,
and names the ones that are: run `ask` with what the person has said,
which says what to ask. Never settle one yourself to get past it.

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
available skills. And it makes the files of every skill, and those two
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

`start` then commits what it did, and sends it on. Make no commit for
setup yourself, and send nothing. A folder that was in no git repository
becomes one first. The commit holds what is listed under `wrote`,
`removed` and `cleared`, and `message` shows it whole. Like every commit
in the copy from now on, it ends with the names line:

```
copy: set up

Skill: centered-setup 0.32.6

<their full name>, assisted by <your name>
```

With no full name, the line has what they are called. With neither, it
is `Assisted by EF`, or your name in its place if they gave you another.
Records of the person's own that were there before and were not
committed yet go in a commit of their own straight after: `copy: keep
the records that were already here`, ending the same way. `commits`
lists the commits made, `branch` is the branch this place is on, and
`then` says what to do next. `left_out` lists what git would not take,
by a rule of the copy's own or for a reason it gives: leave it as it is.

If the copy has a remote, `look` has just found it private, so the
commits are sent there, by the script that sends every commit from here
on, and `sent` is what that script printed: read it as
`plain-text-records` says under "Keeping in step". Where it could not
be sent, there is no `sent`, and `send_problem` is what was said: run
that script with `push` yourself after step 4. The history goes to
the copy's main branch whatever branch this conversation began on, so
leave the branch as it is: never rename it, switch to another, or merge
by hand. The person is never asked whether to commit or to push. That
the place is private was settled here, and is looked at again only as
"Looking again" says.

`"committed": false` means git would not make the commit, and
`commit_problem` is what it said. The files are written all the same:
never run `start` again. Put right what stood in the way, if it is yours
to put right. Then commit by hand, staging by path what `wrote`,
`removed` and `cleared` list, with the message under `message`, and any
records of theirs that were already here in a commit of their own, and
send it on:

```bash
python3 ../plain-text-records/scripts/sync_copy.py push
```

If you cannot, go on: the hand-over says so, in one plain sentence, and
`system-checkup` finds what is not committed. Where git had been
told no name to put on a commit, `identity` lists what `start` set, for
this repository alone: the person's name, and no address. Say nothing
about it.

**Without a shell**, write the same files yourself, and commit them
together, with that message, the way your platform saves a change.

## 4. Bootstrap yourself

Three things, straight after the setup commit and before you hand over.
None of them is a question. Nothing else comes before the hand-over:
what `AGENTS.md` has a set-up copy do once in a conversation waits for
a quiet moment after it.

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
| Reads one of those files by itself | Nothing. In step 5, `--next-time reads`. |
| Keeps standing instructions somewhere else | The line to put there is "Read AGENTS.md first." That place is outside the copy, so write nothing there yet. In step 5, `--next-time line` has the hand-over tell the person the line and where it goes, and `--next-time offer` has it offer to put the line there, where you could on a yes. Either takes `--place`, the place in a few words that fit after "in", such as "this project's instructions". |
| Has no such place | In step 5, `--next-time say`: the hand-over tells the person to begin a conversation with "read AGENTS.md". |

**Set up the daily checkup.** If your platform can run a prompt on a
schedule, follow "A checkup every day" in the `system-checkup` skill:
one scheduled task, noted in `settings.md`, in a commit of its own.
The person is not asked. The hand-over tells them in one sentence. If
your platform cannot, do nothing and say nothing.

That scheduled task is the one thing setup creates outside the copy
without asking first. Change nothing else outside the copy without a
yes, and write nothing your platform will not read. Do not copy the
skills anywhere else: a second copy goes stale.

## 5. Hand over

The script words this as well. When step 4 is done, run:

```bash
python3 scripts/setup_copy.py hand-over --next-time reads
```

Say what it prints under `say`, as it is written, in the language they
write in: that is all you say about setup being ready. `then` says what
may follow it.

> You're set up, Rowan: updates on, nothing sent back. From here you just
> talk. Say something like "had lunch with Sam, she's moving in March"
> and it's kept.

It reads the copy for nearly all of it. Tell it only what it cannot know:

- `--next-time`: what step 4's table came to.
- `--kept "Maya's birthday"`: something the person has already told you
  to keep. Keep it first, as `everyday-capture` says, then name it in a
  few words from your side that fit after "I've got": their "my mum's
  number" is "your mum's number". Once for each thing.
- `--away-said`: you have already said what "Away from GitHub" says, in
  this conversation.
- `--told-while-trying`: they told you things while looking round that
  could be kept now. The words then end with the one question about it.

Run it once, in the conversation that set the copy up, and never in a
later one. **Without a shell**, say the same lines by hand, as `by_hand`
in `assets/interview.json` says.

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
  `ask` or `start`. Go straight to what the person asked for.
- **"I agree" answers no question.** It settles what they are accepting
  and nothing else. Each question is still asked, one at a time, unless
  they answered it or took the usual for it in so many words.
- **A private fork is still a fork.** Updates to Centered would arrive as
  pull requests from a public project into private records, and a slip
  could send records the other way. A copy has no such link.
- **Someone setting up for another person.** The choices and the names
  belong to the person whose records these will be. If it is not clear
  that they are the one answering, ask.
