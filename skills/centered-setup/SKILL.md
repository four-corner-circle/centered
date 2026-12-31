---
name: centered-setup
description: Sets up a person's own private instance of 4C² Centered the first time, and checks that it is a safe place to keep private records. Use this skill when a person's instance, the hidden folder .centered in a repository of their own, has no manifest.json or is not there yet and they ask to be set up or to try 4C² Centered, when the person says they have just installed, cloned, copied or downloaded 4C² Centered or asks how to get started or how to use it on another device, when another skill reports that the instance is not set up, when an instance has no home on GitHub yet and a few things are kept in it or the person is about to go, or when they want to change their choice about sending usage information back, what the system, the agent or they themselves are called, or their time zone, or when they tell you to do something a certain way every time from now on. Also use it whenever there is doubt about whether the instance is private, such as after its repository was moved, renamed or made public.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.54.0"
  centered-type: core
---

# Centered setup

A fresh instance of Centered becomes someone's own in three steps: look at
where the conversation is, welcome the person and ask the few things only
they can decide, one at a time, and write the files that mark the instance
as theirs. It should take a minute and feel like nothing. It takes no
account and no repository: a home on GitHub comes once they have started.

A person's instance holds only their own files: their records, their
settings, `manifest.json` and any skills of their own. All of it is in
one hidden folder, `.centered`, at the top of a repository of theirs, and
every file this page names in an instance is in that folder. Centered's
skills stay where Centered is, in the plugin. Whatever else the repository
holds is the person's own, and is left as it is.

Until setup is finished, write no records: nothing private goes into a
place that has not been checked. The invented sample records, in
`records-sample/` at the top of Centered's folder, can be explored
before then, as "Trying it first" says.

You need to read and change files in the folder the person opened. If
you cannot, change nothing and tell the person that Centered needs an
assistant that can open their instance. If you can change files but cannot
run commands, go on: each step says what to do without a shell. The
hand-over then says, once, that you cannot look things over by yourself.

## 1. Look at where the conversation is

```bash
python3 scripts/setup_instance.py look
```

Like every skill, this one names its files from its own folder: the script
is in the `scripts` folder beside this page. Run it from the folder the
person opened, or the one the conversation began in. Where that is in no
repository and this conversation holds one or more, run it in each of
those as well: one of them may be the one they use Centered in. Where
none is, and there is only one, go on in that one.

Do it before you say a word about setting up. It shows whether they
already use Centered here. Go by the first of these that fits:

| It prints | What to do |
|---|---|
| `"set_up_before": true` | They did once, and a file of it is lost: "An instance that was set up before", below. |
| `"set_up": true` | They do, in this repository. Where `kind` is `public`, `fork` or `reference`, follow "Looking again" first. Ask nothing, say nothing about setup, and go on here as `AGENTS.md` says for an instance that is set up. |
| `set_up_there` | They do, and set it up from another place. Run `setup_instance.py join`, which brings it here as it is. Where it prints `public` as its `kind`, follow "Looking again" first. Then go on as its `then` says. |
| `git_refuses` or `other_manifest` | Something stands in the way. Say calmly, in two or three sentences, what you found, that nothing has been saved, and the one thing to do next. No alarm, no blame. |
| none of these | Go on to step 2, whatever kind of place this is. Nothing is written before the end of it. Where this conversation set them up before and the folder is gone, do as "The folder is gone" in [a repository of their own](references/a-repository-of-their-own.md) says instead. |

`kind` says what kind of place this is, for the end of step 2 and for
"Looking again":

| `kind` | What it means |
|---|---|
| `private` | A private repository on GitHub. |
| `local-only` | The folder is in no repository, or in one that is kept nowhere else. Most people begin in one. |
| `public` | A public repository. Records written here could be read by anyone. |
| `fork` | A fork of Centered. A fork of a public repository is public and cannot be made private. |
| `reference` | This is Centered itself, not an instance. |
| `unknown` | It is kept somewhere whose privacy could not be checked. |

It also prints the `name` of the repository, if it has one, in `github`
whether that is on GitHub, in `copy` the instance's folder, there or
still to be made, in `others` how many other things the repository holds,
and `"organization": true` where an organization owns it. `renamed` says
only that the name is not Centered's own, so it may be one the person
chose: it is no sign that anything has moved. Where it says
`"holds_centered": true`, the folder holds Centered itself, its
repository, a fork of it or a copy of it: never set up or try it there,
whatever `kind` is and whoever vouches for the place.

**Away from GitHub.** Centered is made and tested with an instance kept in a
private repository on GitHub. One kept somewhere else, such as on a drive,
a server of their own or another host, can work, but Centered does not take
it into account as it changes, so it may stop working at any point. Say so
once, to someone who has chosen such a place or wants none of it on GitHub,
and to nobody whose step on GitHub is only still to come: in the hand-over
(step 5 words it), or when "Looking again" has recorded a new place. Say it
plainly, in a short paragraph of its own, and offer to keep it on GitHub
instead. No alarm and no pressing: where it is kept stays their choice.

> One thing to know: 4C² Centered is made and tested with a private
> repository on GitHub. Keeping your records only on this computer works,
> but it isn't something 4C² Centered allows for as it changes, so it
> could stop working at any point. I can put it in a private repository
> on GitHub whenever you like.

On a yes, go on as step 6 says for one. A no is an answer for now, kept with
its day as `system-checkup` keeps an offer, and it comes back as `nudges` says.

**Without a shell**, read the same through the platform's GitHub
connection: whether `.centered` is at the top with a `manifest.json` in
it (they use Centered here already), whether the repository is a fork, is
private or is an organization's, and whether it holds Centered itself
(`skills/catalog.json` is at its top). If there is no way to find out,
the kind is `unknown`.

**An instance that was set up before** has a `manifest.json` or a
`settings.md` that is lost or damaged. Do not set it up again, and ask
none of the questions. Where `kind` is `public`, `fork` or `reference`,
put nothing back: stop, as for something that stands in the way.
Otherwise put back what it lost. Where `kind` is `unknown`, have them
check first that it is private and secure, as step 2 does, and add
`--attested`:

```bash
python3 scripts/setup_instance.py restore
```

It looks again, and puts back the last committed `manifest.json` that
lists skills, and `settings.md` if that went. If anything changed, commit
what it lists under `restored` and `wrote` as `instance: put back
manifest.json`, ending with the names line from the settings page, and
send it on as in step 3. Tell the person in one plain sentence that their
instance had lost the file that marks it as theirs, and that it is back. Then
go on with what they came for. Without a shell, read the last committed
`manifest.json` through the platform's GitHub connection, and write it
back as it was.

## 2. Welcome them, and ask one thing at a time

The script leads this step. It holds what is said to the person, word
for word, and it decides when a question is settled, so that nothing is
left out and nothing is settled for them.

```bash
python3 scripts/setup_instance.py ask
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
python3 scripts/setup_instance.py ask --accepted --called "Rowan"
```

**First the welcome, with what they are accepting** (`"step": "terms"`).
`docs/at-your-own-risk.md` is the whole of it, and `say` holds its short
version and the two ways in: dive in by saying "I agree", or look round
first with invented sample data. It is a matter of temperament, not of
readiness, and neither is the better choice. Nothing is asked in that
message. It is said once in a setup, with no capital letters and
no alarm. Add `--accepted` only when they agree in so many words: "ok",
"sure" and answers to the questions are not agreeing, and "Trying it
first" below is where a person who has not agreed goes. When they have
already said that they read the page and agree, add `--accepted` from
the start, and do not recite it. Where they have already told you
something to keep, say first, in a few words, that it isn't kept yet.
Where they say that they already use Centered somewhere else, do as
[a repository of their own](references/a-repository-of-their-own.md)
says for that, and ask none of the questions.

**Then the questions**, one in each message (`"step": "question"`):
what to call them, their full name, what to call the system, what to
call you, and whether a short summary may go back to the people who
make Centered. A question is settled in one of three ways, and in no
other, but for one that two replies leave open:

| The person | Add |
|---|---|
| answered it | the question's own option, with what they said: `--called "Rowan"`, `--full-name`, `--system-name`, `--assistant-name`, `--telemetry on` or `off` |
| took the usual answer | `--usual` and the question's name: `--usual assistant_name` |
| said to leave it out | `--skipped` and its name: `--skipped full_name` |

`--usual` and `--skipped` say what the person chose. Never add one
yourself: not because a reply was short, not because they seem in a
hurry, and not to save a question. "I agree" answers none of them.

- **"The usual for the rest"**, in any words, is `--usual rest`: it takes
  the usual for every open question that has one. Their full name and
  what to call them have no usual, so those are still asked, and each
  can be left out by saying so.
- **An instance they named themselves**, in a repository that holds
  nothing else, is offered that name, written the way a person would
  write it (`my-harbor` is "My Harbor"), and told that it is Centered
  otherwise. That one is always asked: `--usual rest` leaves it open,
  since only they can say whether the name they gave is the one.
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
- **Updates are not a question.** They come with Centered itself: the
  app brings them with the plugin, when its settings for the plugin
  say. If they say anything about updates during setup, a choice or a
  question, step 5 tells them where that is set.
- **`"step": "stop"`**: they already use Centered here, or something
  stands in the way. Read `why_not`, and go by the first table in step 1.

**Last, where it goes.** Nothing is asked where the folder holds nothing
else of theirs and is in no repository, in one kept nowhere else, or in a
private one of their own: `ask` prints `"ready"`, and that is the place.

- **`"step": "folder"`**: this folder is not one for it. Do what `do`
  says, and say nothing of it. Do the same where an empty folder on their
  own computer is in Documents or on the Desktop: iCloud Drive or OneDrive
  often keeps those in step, and that can break a repository.
- **`"step": "place"`**: they began in a repository of their own, and it
  asks one thing: whether it goes there, which it does only where nobody
  else can open it, or in a new folder. Do what `before` says first.

Never in Centered's own repository, a fork or a copy of it, or where other
people work. Where `look` prints `cannot_send` there, go on all the same:
`then` in step 5 says when to tell them.

**Where it cannot be seen whether the place is private** (`unknown`),
what `ask` prints tells them that their private information could be seen
by anyone if it is not: never leave that part out or hint at it.
"Probably", "I think so" or silence is not a yes. When they have said in
so many words that it is private and secure, and theirs alone, just now
or before you asked, do not ask again: add `--attested`. It is recorded,
so that it is clear later how privacy was established.

**Without a shell**, read [assets/interview.json](assets/interview.json),
the page the script works from, and do as its `by_hand` says: the same
words, in the same order, one step in each message.

## 3. Write the instance's files

Run `start` with the options `ask` printed under `start` when it was
ready, exactly as they are. Do not build them again from `settled`, and
add nothing but their time zone:

```bash
python3 scripts/setup_instance.py start --accepted --called Rowan --system-name 'My Harbor' \
  --usual assistant_name telemetry --skipped full_name --time-zone "Europe/London"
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
and the hand-over does not mention it. The script looks again before writing
and refuses, with exit code 4 or 5, anywhere that is not the place. With 6,
git is missing here: say so in a sentence, with how it is put on this kind
of computer, and run `start` again once it is there.

It makes a repository of the folder where it is in none, and the instance's
folder, `.centered`, at the top of it, and writes in that:

- `manifest.json`: the plugin's name, its version where it gives one,
  and its core and method skills, with versions. An interest skill
  joins the list when it is wanted, as `skill-finder` says.
- `settings.md`: the four names, their time zone when it was plain,
  and the person's choices, each under the question it answers, in
  plain words they can read and change. It says where updates come
  from, in place of a choice about them.
- Their own record in people (`to_me: [myself]`), if they gave a name.
- `.gitignore`: a few lines for git, so that it saves every record, and
  what is in `catalogs/`, `outbox/`, `reports/` and `set-aside/`, whatever
  a rule of theirs, or one for their whole computer, leaves out.

Where git was told to leave that folder itself out, by a rule of theirs
such as `.*`, it adds two lines that let it through at the end of the
`.gitignore` at the top of the repository, listed as `../.gitignore`.

Beside that folder, at the top of the repository, it writes two pages:
`../README.md` says to the person how to use what is here, and
`../AGENTS.md` leads an assistant that was handed nothing to Centered.
One they already have is theirs, and stays as it is. `skill-updates`
says how both are kept from here on.

Nothing of Centered's goes in the instance: no skills, no catalog and no
pages. It clears any samples placed in `records/` for trying, every
file and line marked as one, and keeps everything else there. Records
the person brought from an older instance or from somewhere else stay as
they are: `own_records` says how many files of theirs it found, and
their own record in people is used rather than made again. With
nothing there, it makes `records/`. The `plain-text-records` skill
says how the names are used from here on.

| Setting | Values |
|---|---|
| `telemetry` | `on` or `off` |
| `privacy` | How privacy was established: `local` (kept nowhere else), `checked` (GitHub says private) or `attested` (the person said so, or you saw on GitHub that it is private). |
| `time_zone` | The person's time zone by its name, such as `Europe/London`, or empty. |

Two more settings, `checkup` and `checkup_on`, are written in step 4 if a
checkup is set to run by itself. `system-checkup` describes them.

`start` then commits what it did, and sends it on. Make no commit for
setup yourself, and send nothing. The commit holds what is listed under
`wrote`, `removed` and `cleared`, and `message` shows it whole. Like
every commit in the instance from now on, it ends with the names line:

```
instance: set up

Skill: centered-setup 0.54.0

<their full name>, assisted by <your name>
```

With no full name, the line has what they are called. With neither, it
is `Assisted by EF`, or your name in its place if they gave you another.
Records of the person's own that were there before and were not
committed yet go in a commit of their own straight after: `instance: keep
the records that were already here`, ending the same way. `commits`
lists the commits made, `branch` is the branch this place is on, and
`then` says what to do next. `left_out` lists what setup wrote and git
would not take, by a rule of the person's own or for a reason it gives:
leave it as it is. `records_left_out` lists what of their records is
still not saved: do what `system-checkup` says for each `check` in it.

The commits are sent on by the script that sends every commit from here
on, and `sent` is what that script printed. With `"pushed": true`, or
`"remote": false` where it has no home yet, there is nothing to do and
nothing to say. Otherwise, or where `send_problem` says why it could not be
sent, `then` says what to do. The history goes to the instance's main
branch whatever branch this conversation began on, and the first send makes
that branch in a repository with nothing in it, so leave the branch as it
is: never rename it, switch to another, or merge by hand. The person is
never asked whether to commit or to push. That the place is private is
settled, and is looked at again only as "Looking again" says.

`"committed": false` means git would not make the commit, and
`commit_problem` is what it said. The files are written all the same:
never run `start` again. Put right what stood in the way, if it is yours
to put right. Then commit by hand, staging by path what `wrote`,
`removed` and `cleared` list, with the message under `message`, and any
records of theirs that were already here in a commit of their own, and
send it on:

```bash
python3 ../plain-text-records/scripts/sync_instance.py push
```

If you cannot, go on: the hand-over says so, in one plain sentence, and
`system-checkup` finds what is not committed. Where git had been told no
name to put on a commit, `identity` lists what `start` set, for this
repository alone: the person's name, and no address. Say nothing about it.

**Without a shell**, write the same files yourself, and commit them
together, with that message, the way your platform saves a change.

## 4. Bootstrap yourself

Two things, straight after the setup commit and before you hand over.
Work from the instance's folder from here on, as `then` said: `copy` names
it, and every script and every git command is run there. Neither is a
question. Nothing else comes before the hand-over: what
Centered's `AGENTS.md` has a set-up instance do once in a conversation
waits for a quiet moment after it.

**Look at where you are running.** Follow the `native-skill-discovery`
skill and take its first look at what your platform offers. The note
goes in the instance, in a commit of its own. From then on Centered uses
what the platform already does well instead of building it again.

**Set up the daily checkup.** Where your platform can run a prompt on a
schedule, and such a run can open the instance where it is now, follow "A
checkup every day" in the `system-checkup` skill: one scheduled task, noted in
`settings.md`, in a commit of its own. The person is not asked. The hand-over
tells them in one sentence. Otherwise do and say nothing: step 6 looks again.

That scheduled task is the one thing setup creates outside the person's
repository without asking first. Change nothing else outside the
instance without a yes, and write nothing your platform will not read.
Do not copy the skills anywhere else: a second copy goes stale.

## 5. Hand over

The script words this too. Once the commits of step 4 are sent on, run:

```bash
python3 scripts/setup_instance.py hand-over
```

Say what it prints under `say`, as it is written, in the language they
write in: that is all you say about setup being ready. `then` says what
may follow it.

> You're set up, Rowan. This is My Harbor, and I'm EF. From here you just
> talk. Say something like "had lunch with Sam, she's moving in March"
> and it's kept. No summary goes back to the people who make 4C² Centered.
>
> One step is still to come, whenever you're ready: a private home for all
> this on GitHub, so that it's there next time and on your other devices.
> Until your GitHub sync is up and running, all of this is only in this
> one chat, so come back to this same chat.

Someone who began in a private repository of their own on GitHub hears which
one it is, and of no step to come. When they ask about another device, go by
"Use it from more than one place" in Centered's `README.md`, and the point
after it. The script reads the instance for nearly all of it. Tell it the rest:

- `--folder-in "your home folder"`: the folder is on the person's own
  computer. Say where, in a few words from your side that fit after
  "in". Leave it out on any other machine, where the folder goes when
  the conversation does.
- `--about-updates`: they said something about updates during setup, a
  choice or a question. It then tells them how updates come.
- `--kept "Maya's birthday"`: something the person has already told you
  to keep. Keep it first, as `everyday-capture` says, then name it in a
  few words from your side that fit after "I've got": their "my mum's
  number" is "your mum's number". Once for each thing.
- `--away-said`: you have said already what "Away from GitHub" says.
- `--told-while-trying`: they told you things while looking round that
  could be kept now. The words then end with the one question about it.

Run it once, in the conversation that set the instance up, and never in a
later one. **Without a shell**, say the same lines by hand, as `by_hand`
in `assets/interview.json` says.

## 6. A home on GitHub

Where there is none yet, offer it once they have told you two or three things
and those are kept, or with `--going` when they say that they are about to go:

```bash
python3 scripts/setup_instance.py home
```

Add `--own-computer` where the folder is on their own computer. Do what is
under `do`, say what is under `say`, and go by `replies`: `--yes`, `--link`,
`--later` and `--done` word the rest. How each is done is on
[its own page](references/a-repository-of-their-own.md). It is an offer like any
other: a not now is kept with its day, and comes back as `nudges` says.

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
the top of the instance and `manifest.json` is not. It takes no agreement
and no repository.

## An instance set up before this was asked

Read [references/set-up-before-this-was-asked.md](references/set-up-before-this-was-asked.md) when `skill-updates` reports `not_accepted`, and when someone comes back to the terms later: to agree after a no or no answer, or to say no.

## Looking again

Where an instance is kept can change after setup: a repository is made
public, its address is changed, a second place is added, or an instance
that lived on a single machine is given a remote. When there is any sign
of that, or `sync_instance.py` prints `look_again`, read
[references/looking-again.md](references/looking-again.md) and do as it
says.

## Gotchas

- **"I agree" answers no question.** Each is still asked, one at a time,
  unless they answered it or took the usual for it in so many words.
- **A fork is never the place.** A fork of Centered is public, as the
  table in step 1 says, and a slip could send records from it to
  Centered's own repository. A repository of their own has no such link.
- **Someone setting up for another person.** The choices and the names
  belong to the person whose records these will be. If it is not clear
  that they are the one answering, ask. For anyone under 18, say in a
  sentence that Centered is not for them, and set nothing up.
