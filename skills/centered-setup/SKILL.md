---
name: centered-setup
description: Sets up a person's own private instance of 4C² Centered the first time, finds the one they have already, gives it a private home on GitHub, and checks that it is a safe place to keep private records. Use this skill when the person says "set me up", "look for my records" or "just let me try it", in any words and in any folder or chat, when they have just installed, cloned, copied or downloaded 4C² Centered, ask how to get started or how to use it on another device, when another skill reports that the instance is not set up, when they ask for or answer the offer of a home on GitHub or that offer comes back, when they want to change what the system, the agent or they themselves are called, their time zone or their choice about usage information, or when they tell you to do something a certain way every time from now on. Also use it whenever there is doubt about whether the instance is private, such as after its repository was moved, renamed or made public.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.57.0"
  centered-type: core
---

# Centered setup

Somebody says "set me up". A few messages later they have an instance of
Centered of their own: a welcome, one question, and the offer of a private
home on GitHub for their records. Each message leads to the next, and they
never have to sort anything out. It should feel like nothing.

A script leads all of it. It looks for records of theirs first. It holds
every word that is said to them, and it says what to run next. You run it,
say what it prints, and wait.

A person's instance holds only their own files: their records, their
settings, `manifest.json` and any skills of their own. All of it is in
one hidden folder, `.centered`, at the top of a repository of theirs, and
every file this page names in an instance is in that folder. Centered's
skills stay where Centered is, in the plugin. Whatever else the repository
holds is the person's own, and is left as it is.

Until they are set up, write no records: nothing private goes into a place
that has not been looked at.

You need to read and change files in the folder the person opened. If you
cannot, change nothing and tell them that Centered needs an assistant that
can open their instance. If you can change files but cannot run commands,
read [assets/interview.json](assets/interview.json), the page the script
works from, and do as its `by_hand` says: the same words, one message at a
time.

## How every step goes

Like every skill, this one names its files from its own folder: the script
is in the `scripts` folder beside this page. Run it from the folder the
person opened, or the one the conversation began in. Where that is in no
repository and this conversation holds just one, run it in that one.

| It prints | What to do with it |
|---|---|
| `say` | Tell the person just this, in the language they write in, with the same paragraphs: nothing added and nothing left out. A word or two that takes in what they just said may come first ("Thanks."). Then stop, and wait for their reply. |
| `replies` | What they may answer. Find the one that fits, and add the options under `add`, or do what is under `do`. |
| `do`, `before` | For you alone. `before` comes before you say anything. A command named there, such as `home --yes`, is this script's: `python3 scripts/setup_instance.py home --yes`. |
| `so_far` | The options for everything settled up to now: run `ask` again with these and what their reply added. |

One step is one message. Never say two together, and never say what is
still to come. No file names, no git, no "repository" in words of your own.

Three options are yours to add, since only you know. The commands a step names
carry them on by themselves from there:

- **`--own-computer`**, from the first `ask` or `find` on: the folder is on
  the person's own computer, and not on a machine that goes when the chat does.
- **`--nightly`**, on `hand-over` and `home`: your platform can run a prompt
  on a schedule, and such a run can open the instance where it will be, as
  "A checkup every day" in `system-checkup` says. Where it could only once
  there is a home on GitHub, leave it off `home --later`.
- **`--can-make`**, on `home`, in a chat on a machine of its own: your app has
  a connection to GitHub with a tool that makes a repository.

## 1. "Set me up"

```bash
python3 scripts/setup_instance.py ask --own-computer
```

Run it before you say a word. It looks for records they have already, and
for nothing else: in this folder, in the folders just inside their home
folder, and on their GitHub where somebody is signed in there. Go on until
it prints `"ready"`:

| `step` | What it is |
|---|---|
| `found` | They have records. There is no welcome then, and no question about setting up. Do what `do` says: it may be to run `join` first, which brings them here from GitHub. |
| `which` | They have more than one. Ask which, and run what the reply says. |
| `terms` | The welcome, with what they would be accepting. Where this very conversation set them up before, and the folder is gone since, say none of it: do as "The folder is gone" in [a repository of their own](references/a-repository-of-their-own.md) says. |
| `question` | The one question: what to call them. |
| `place` | They began in a folder of their notes, or in a repository of their own that holds other things, belongs to an organization, or cannot be seen to be private. One question about that. Do what `before` says first. |
| `ready` | Nothing is open. Go on to step 2. |
| `stop` | Something stands in the way, and `why_not` says what. With `"set_up_before": true`, go to "An instance that was set up before", below. Otherwise say calmly, in two or three sentences, what you found, that nothing has been saved, and the one thing to do next. No alarm, no blame. |

**"I agree" is what begins it.** `docs/at-your-own-risk.md` is the whole of
the terms, and the welcome holds their short version. Add `--accepted` only
when they agree in so many words: "ok", "sure" and a name are not agreeing.
When they have already said that they read the page and agree, add it from
the start, and do not recite it. Where they have told you something to keep
by then, say first, in a few words, that it isn't kept yet.

**Ask nothing but the one question.** No goals, no tour, no full name, no
name for you or for the system, no summary. Each of those has its usual, and
is theirs to change. What they say of one by themself, now or earlier in
this conversation, counts: `own_words` has the option for it ("call it
Harbor", "sign things as Rowan Hale"). Give each name exactly as they gave
it, and never work one out from another. Somebody who would rather give no
name is not pressed: `--no-name`, and speak to them without one.

**In a folder of their notes**, on their own computer, it goes there beside
them on a yes, and then you look after all of that folder: what they change in
it, with any app, is saved along. None of it is in git before they have said
what should stay, in step 4. Never open a note for its own sake.

**A place that is not for this settles itself.** In a folder that a service
such as iCloud keeps in step or where everything lands, in an empty one in
Documents or on the Desktop, in a public repository, and in Centered itself or
a copy or a fork of it, the options for `start` have it go in a new folder.
Say nothing of that: the hand-over does. Never in a repository other people
work in, whatever else they answered.

**Where nobody can see that a repository is private**, what `ask` prints
tells them that their private information could be seen by anyone if it is
not. Never leave that out or hint at it. "Probably", "I think so" or
silence is not a yes. When they have said in so many words that it is
private and secure, and theirs alone, just now or before you asked, add
`--attested`.

**Where they want one here all the same**, though they have one elsewhere, or
say that what you found is not theirs, run `ask --fresh`.

## 2. Write the instance's files

Run `start` with the options `ask` printed under `start`, exactly as they
are:

```bash
python3 scripts/setup_instance.py start --accepted --own-computer --fresh --called Rowan
```

Add their time zone when it is plain from what they said, or your platform
names it or where they are: `--time-zone "Europe/London"`, by its name. An
offset alone, such as UTC-05:00, names no zone. On their own computer the
script goes by the computer's where you give none. When nobody can tell, it
is kept later, as `plain-text-records` says. It is never a question, and
nobody hears of it.

It writes nothing without `--accepted`, and notes the day in
`manifest.json`. It looks at the place again, and refuses, with exit code 4
or 5, anywhere that is not one for private records. With 6, git is missing
here: say so in a sentence, with https://git-scm.com/downloads, and run it
again once it is there.

**From here on, work in the folder that `copy` names**: run every script and
every git command there. It may be a new one.

It makes a repository of the folder where it is in none, and the instance's
folder, `.centered`, at the top of it, and writes in that:

- `manifest.json`: the plugin's name, its version where it gives one,
  and its core and method skills, with versions. An interest skill
  joins the list when it is wanted, as `skill-finder` says.
- `settings.md`: the names, their time zone when it was plain, and their
  choices, each under the question it answers, in plain words they can read
  and change. The line on the monthly summary, `telemetry`, is empty: they
  have not been asked. `improvement-reports` asks, about a month later.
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
pages. It clears any samples placed in `records/` for looking round, and
keeps everything else there. Records the person brought from an older
instance or from somewhere else stay as they are, and their own record in
people is used rather than made again. With nothing there, it makes
`records/`. `plain-text-records` says how the names are used from here on.

`privacy` in `settings.md` says how it was established that the place is
private: `local` (kept nowhere else), `checked` (GitHub says so) or
`attested` (the person said so, or you saw on GitHub that it is).

`start` then commits what it did, and sends it on. Make no commit for
setup yourself, and send nothing. Like every commit in the instance from
now on, it ends with the names line:

```
instance: set up

Skill: centered-setup 0.57.0

<their full name>, assisted by <your name>
```

With no full name, the line has what they are called. With neither, it
is `Assisted by EF`, or your name in its place if they gave you another.
Records of the person's own that were there before and were not
committed yet go in a commit of their own straight after. `then` says what
to do next. `left_out` lists what setup wrote and git would not take, by a
rule of the person's own or for a reason it gives: leave it as it is.
`records_left_out` lists what of their records is still not saved: do what
`system-checkup` says for each `check` in it.

`sent` is what sending it printed. With `"pushed": true`, or
`"remote": false` where it has no home yet, there is nothing to do and
nothing to say, but for what `plain-text-records` has under `tell_first` and
`only_here`. Otherwise, or where `send_problem` says why it could not be
sent, `then` says what to do. The history goes to the instance's main
branch whatever branch this conversation began on, so leave the branch as
it is: never rename it, switch to another, or merge by hand. The person is
never asked whether to commit or to push.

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

**Without a shell**, write the same files yourself, the settings page as the
script has it, and commit them together, with that message, the way your
platform saves a change.

## 3. Hand over, with the offer of a home

Straight after `start`, in the same turn:

```bash
python3 scripts/setup_instance.py hand-over --nightly
```

It takes in their name, says the other two, says where the two of you are,
and offers their records a private home on GitHub, in one question. Their
reply leads to step 4. In a repository on GitHub there is nothing to offer,
and it prints the last message as well: step 5.

- **`--kept "Maya's birthday"`**: something they had already told you to keep.
  Keep it first, as `everyday-capture` says, then name it in a few words from
  your side that fit after "I've got": their "my mum's number" is "your mum's
  number". Once for each thing.
- **`--no-github`**: they said by themself that they want none of it there.
  After it, run `home --later`, say nothing of what that prints, and add the
  line that "None of it on GitHub" on
  [its own page](references/a-repository-of-their-own.md) has, so that it is kept.

Run it once, in the conversation that set the instance up. Everything that
Centered's `AGENTS.md` has you do once in a conversation, such as a first
look at what your platform can do, waits for a quiet moment after step 5.

## 4. A home on GitHub

A private repository of their own, called what they call the system.
`home` prints whatever comes next, and does the rest by itself. The first one
in a conversation takes `--own-computer` where the folder is on their own
computer, also on another day: an older instance has no note of that.

| They | Run |
|---|---|
| want it, or say that their part is done | `home --yes` |
| said what of their own things should stay, or that all may go | `home --yes --told` |
| answer what it is to be called | `home --name "Centered"` |
| made it in the browser, or you did with your app's tool | `home --at OWNER/NAME` |
| say not now | `home --later` |
| hear the offer again, on another day | `home` |

- **On their own computer** git and `gh`, GitHub's own program, are taken as
  given. Setup never puts anything on their computer and never offers to, and
  signing in goes by `gh` alone. Where nobody is signed in, `home` prints a code
  for them to type on GitHub's page, and the program waits for them by itself.
  That code is the only one that ever passes between you: never ask for a
  password, a code or a key. Only where GitHub will not let the program make a
  repository do they make it themself, with the link, as in a chat.
- **In a chat on a machine of its own** nobody types a code. You make it, with
  `--can-make`, or they do, with a link that has everything filled in, and tell
  you its name.
- **Where notes or other things of theirs are in the folder**, their yes brings
  one question first, and "ok" answers it: whether all of it may go, or, where
  something there is a journal by its name, whether that stays. What was once
  sent stays in the history for good, so nothing is made or sent before. What
  stays is named once more when the home is there.
- **What they answer is the name of both**, the system and its home. Say only
  that name, never how GitHub spells it. Where they had given the system a name
  before, they are not asked.
- **Nothing goes there before it is settled that it is private and theirs.**
  `"part": "missing"` names what stands in the way, with what to say.
- **A not now is an answer for now.** The offer is kept with its day, and comes
  back as `nudges` says, after about a week, or at once when they bring it up.

What else may come up is on [its own page](references/a-repository-of-their-own.md):
a repository they have already, one that other people work in, somebody who
wants none of it on GitHub, and a chat whose folder is gone.

## 5. The last message, and the nightly look

It comes once the home is there, or after a not now. Where it has
`say_then`, it is in two parts, so that what an app asks about the task comes
up right after the words that explain it:

1. Say what is under `say`.
2. In the same turn, make the scheduled task, as "A checkup every day" in
   `system-checkup` says.
3. Say what is under `say_then`. Where they refused the task, set nothing, and
   say what is under `say_if_refused` instead.

That task is the one thing setup makes outside the person's repository, and it
is never made before those words. Change nothing else outside the instance
without a yes. Do not copy the skills anywhere: a second copy goes stale.

Then go on as `AGENTS.md` says for an instance that is set up, with whatever
they came for.

## "Look for my records"

They think that they have records, and none were found:

```bash
python3 scripts/setup_instance.py find --own-computer
```

It looks again, and prints one turn in looking for them together: signing in
to GitHub where nobody is, then whether they were in another folder
(`--folder "its name"`), then what their home on GitHub is called
(`--repository "its name"`). `--folder ""` and `--repository ""` say that they
don't know, which is always fine. After each answer it looks again. What it
finds is `"found"`, as in step 1. Ask nothing more by yourself: the last turn
ends with what they can do.

With `--offline` it looks on this computer only, and says nothing where there
is nothing. That is for somebody who simply tells you something in another
folder than theirs, as `plain-text-records` says.

## An instance that was set up before

It has a `manifest.json` or a `settings.md` that is lost or damaged. Do not
set it up again, and ask nothing. Run `setup_instance.py look`. Where `kind`
is `public`, `fork` or `reference`, put nothing back: stop, as for something
that stands in the way. Otherwise put back what it lost. Where `kind` is
`unknown`, have them check first that it is private and secure, as step 1
does, and add `--attested`:

```bash
python3 scripts/setup_instance.py restore
```

It looks again, and puts back the last committed `manifest.json` that
lists skills, and `settings.md` if that went. If anything changed, commit
what it lists under `restored` and `wrote` as `instance: put back
manifest.json`, ending with the names line from the settings page, and
send it on as in step 2. Tell the person in one plain sentence that their
instance had lost the file that marks it as theirs, and that it is back. Then
go on with what they came for. Without a shell, read the last committed
`manifest.json` through the platform's GitHub connection, and write it
back as it was.

## What kind of place it is

`look` says what kind of place a folder is, for "Looking again" and for the
checkup. It looks for nothing anywhere else:

| `kind` | What it means |
|---|---|
| `private` | A private repository on GitHub. |
| `local-only` | The folder is in no repository, or in one that is kept nowhere else. Most people begin in one. |
| `public` | A public repository. Records written here could be read by anyone. |
| `fork` | A fork of Centered. A fork of a public repository is public and cannot be made private. |
| `reference` | This is Centered itself, not an instance. |
| `unknown` | It is kept somewhere whose privacy could not be checked. |

It also prints the `name` of the repository, in `github` whether that is on
GitHub, in `copy` the instance's folder, there or still to be made, in
`others` how many other things the repository holds, and `"organization":
true` where an organization owns it. `renamed` says only that the name is not
Centered's own: it is no sign that anything has moved. Where it says
`"holds_centered": true`, the folder holds Centered itself, its repository, a
fork of it or a copy of it: never set up or try it there, whatever `kind` is
and whoever vouches for the place.

## Away from GitHub

Centered is made and tested with an instance kept in a private repository on
GitHub. One kept somewhere else, such as on a drive, a server of their own or
another host, can work, but Centered does not take it into account as it
changes, so it may stop working at any point. Say so once, to someone who has
chosen such a place or wants none of it on GitHub: the hand-over does, or say
it yourself when "Looking again" has recorded a new place.

> One thing to know: 4C² Centered is made and tested with a private home on
> GitHub. Keeping your records somewhere else works, but it could stop
> working at any point. Just say so whenever you'd like a home there.

No alarm and no pressing: where it is kept stays their choice. On a yes, run
`home --yes`.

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
public, its address is changed, or a second place is added. When there is any
sign of that, or `sync_instance.py` prints `look_again`, read
[references/looking-again.md](references/looking-again.md) and do as it
says. A home on GitHub that `home` has just made needs none of it.

## Gotchas

- **A fork is never the place.** A fork of Centered is public, and a slip
  could send records from it to Centered's own repository. A repository of
  their own has no such link.
- **Updates are not a question.** They come with Centered itself. If they bring
  them up, answer in a sentence: "Centered's updates come with the plugin, so
  whether they arrive by themselves is set in your app's settings for plugins."
- **Someone setting up for another person.** The names and the choices belong to
  the person whose records these will be. If it is not clear that they are the
  one answering, ask. For anyone under 18, say in a sentence that Centered is
  not for them, and set nothing up.
