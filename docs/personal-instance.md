# What a personal instance holds

Everything 4C² Centered keeps for a person is stored in a private git
repository of their own, kept on GitHub. Some of it is hidden: their
instance of Centered is one folder, `.centered`, at the top of that
repository, with their records in it. Some of it can be seen: what they
will want to open themself, such as their writing, is beside that
folder, in plain sight. The instance becomes theirs when the
`centered-setup` skill has run. Centered itself is never in that
repository. It reaches the person's assistant in one of two ways:

- **As a plugin**, the way we recommend. The assistant's app installs
  Centered, which carries its skills, and brings their updates.
- **As a clone of Centered's repository**, for someone who would rather
  not use the plugin, whatever their reason. The clone, on their own
  computer, is the tool, and they bring it up to date themselves.

Either way the person works in their own repository, and the instance in it
is the same.

## The two ways

| | The plugin (recommended) | A clone of Centered's repository |
|---|---|---|
| Centered's skills | In the plugin, installed in the assistant's app | In the clone, a folder on the person's computer |
| Updates | The app brings them with the plugin. Its settings for plugins say when. | `git pull` in the clone, by the person, or by their assistant when asked |
| What the person's repository holds | Only what is theirs | The same |
| Which assistant | One whose app can install the plugin | Any that can read and change files, and run commands, on the computer the clone is on |
| How an assistant finds Centered | The plugin says, as each conversation starts | The first time, the person says where the clone is. After that, `AGENTS.md` at the top of their repository leads there |
| From more than one place | The plugin is added in each app | A clone is kept on each computer |
| The privacy guard before each command | Yes, where the app runs a plugin's hooks | No. The skills keep the instance private either way |
| Commands that call a skill by its name | The app lists the core and method skills, and the repository holds the rest | No app lists any, so the repository holds one for every skill in use |
| How it starts | "Set me up", in an empty folder or a repository of the person's own | The same, once the assistant has been told where the clone is |

Either way, the repository is kept private, on GitHub, where Centered is
made and tested. See
[Where the records are kept](#where-the-records-are-kept).

A repository opened where Centered is not, in an app without the plugin
on a computer without a clone, finds none of Centered's skills. The
`AGENTS.md` at its top has the assistant say so, and keep nothing until
Centered is found.

## What a person's repository holds

At the top of the repository, in plain sight:

| Path | What it is | Who changes it |
|---|---|---|
| `README.md` | A welcome page for the person: how to use what is here, in a few lines. Centered writes it once, where the repository has never had a README. From then on it is theirs: Centered never writes it again, and never puts it back if they remove it. | Setup, once. Then the person. |
| `AGENTS.md` | A short page for an assistant that was handed nothing: it says that this repository holds a person's instance, and how to find Centered on this machine. It is not Centered's own `AGENTS.md`, which stays in the plugin or the clone. Centered keeps it current, and puts it back if it goes. A page of that name the person already had is theirs, and stays as it is. | Setup and `skill-updates`. |
| `.gitignore` | Names of files for git to leave out: what a computer or Python leaves in a folder by itself, such as `.DS_Store`. Any other line in it is the person's, and stays as it is. | The checkup, which adds a line that is missing, and the person. |
| `.claude/commands/centered/`, `.agents/skills/` | The commands that call a skill by its name: `/centered:birdwatching` and the like in Claude Code, and in most other apps `/birdwatching`, `$birdwatching` or `@birdwatching`, as the app has it. See [Calling a skill by its name](skills.md#calling-a-skill-by-its-name). Each only says which skill to read and follow. The interest and shared skills on the person's list have one, and their own skills; with a clone, every skill in use has one. | Written from `manifest.json` by the scripts that change it, and put right by the checkup. Never by hand. |
| `.centered/` | The instance: the person's records and the rest of what makes Centered work for them, in the next table. Its name begins with a dot, so most file listings leave it out. It is the person's, and they can look inside whenever they like. | See the next table. |
| `Writing/` | Present once the person writes with Centered: what they write, in plain sight, where any tool of theirs can open it. A folder for each kind, such as `Writing/Poems`, and one plain file for each piece, named by its title. The `writing` skill makes the folders and saves what is in them, the person's own changes included. What Centered keeps about a piece, such as how far along it is and the notes on it, stays in the records. | The person, in any tool they like, and the `writing` skill. |
| Anything else | The person's own: notes, a journal, another project. Centered leaves it as it is, and commits none of it unless the person says so. | The person. |

A folder that a skill makes at the top, for something the person will
want to open themself, is named in UpperCamelCase: each word with a
capital, and nothing between them. That is only the name it starts
with. When the person asks for another name or place, such as
`writing/poems`, the skill moves it and keeps what they asked for as
their preference, beside the skill.

Inside `.centered`:

| Path | What it is | Who changes it |
|---|---|---|
| `manifest.json` | The skills in use in this instance, and what carries them. Together with the privacy line that setup writes in `settings.md`, it marks an instance that has been set up. An instance that loses it, or whose own is damaged, gets it back from its history, at setup. See [The catalog and the manifest](catalog-and-manifest.md). | Setup, and the skills that add, update and remove skills. |
| `settings.md` | The person's choices. | Setup, and the person, by asking. |
| `records/` | Everything the person has told Centered. While they are trying Centered it holds the invented samples, which setup clears. | The person, by talking. |
| `.gitignore` | A few lines for git, which say that it saves every record and what is in `catalogs/`, `outbox/`, `reports/` and `set-aside/`, whatever a rule of the person's own, or one for their whole computer, leaves out. | Setup, and the checkup in an instance that does not have it yet. |
| `skills/` | The person's own user skills, and nothing else: a published skill is never in an instance. | The person, by asking, through `skill-maker` and `skill-updates`. |
| `catalogs/native.json` | A note of what the assistant's own platform offers: its built-in skills, connectors, plug-ins and tools. For each tool the person's skills work with, it also has the newest release seen from that tool's makers. It is how Centered avoids building what is already there. It never leaves the instance. | The `native-skill-discovery` skill. |
| `trying.md` | Present only while the person is trying Centered with the sample records, before agreeing to anything: a short page that says so. Setup removes it. | Setup. |
| `set-aside/` | Present only when something of the person's own that is not a record, such as a skill of theirs or a note beside the instance, was changed in two places before they were brought together: one plain file for each, showing what the other place had. A file leaves once the person has said which is right. | `plain-text-records`, as it brings two places together. |
| `outbox/` | Present only while something is queued for the people who make Centered: a fault in a skill, an idea, a comment, or a change the person made to a published skill. One plain file for each, holding exactly what will be posted and nothing from their records. A file is here only once the person has seen it and said yes, and leaves when it is posted. Drafts are in `reports/drafts/`, what went is in `reports/sent/` with where it is, and what they decided against is in `reports/not-sent/`. [`issues.md`](issues.md) has the whole path. | The `outbox` skill, and `skill-updates` for an offered change. |
| `reports/updates/` | Present only for a person who has offered something to Centered, between a scheduled checkup and the next conversation: what the updates changed and what became of their offers, told once and then removed. | The `system-checkup` and `skill-updates` skills. |
| `reports/improvement/` | Usage reports, if the person said yes to them: one plain file for each month, holding exactly what was sent. [`usage-report.md`](usage-report.md) shows an invented one. | The `improvement-reports` skill. |
| `AGENTS-user.md` | Retired. An instance set up long ago may still have it: the checkup moves each line to a preference beside the skill it is about (`plain-text-records-user-pref` for how the person wants to be worked with in general), and removes it. | The checkup, once. |

Every script finds the instance from anywhere in the repository, and names
each file from the top of the instance: `records/`, `settings.md`. A file
beside the instance is named with `../` in front, as `../AGENTS.md`.

Centered's own repository holds none of this: no `.centered` folder and
no commands. Git leaves that folder out there, and
`scripts/check_personal_files.py` refuses a change that brings any of
it in.

The person has a record of their own in `records/personhood/people/`,
like everyone they know, found by `to_me: [myself]`. It holds the lasting
facts they have given about themself, such as their date of birth and
height, kept once so that any interest can read them. It starts when the
first such fact comes up. No instance comes with one. An instance from before this
kept them in `about-me.md`, and its next checkup moves them across.

## How setup asks

Setup is the one conversation in Centered that follows a script, word
for word. What is asked there, and what happens to the answers, matters
too much to leave to how an assistant reads a page.

One page holds all of it:
[`skills/centered-setup/assets/interview.json`](../skills/centered-setup/assets/interview.json).
It has what the person is accepting, each question in order, the usual
answer where a question has one, and what each reply settles. The setup
script reads it and prints one step at a time, with `setup_instance.py ask`:
what to say now, and which options each reply adds. The assistant says
it, waits, and runs the script again with what the person answered. An
assistant that cannot run the script reads the same page and does the
same by hand.

- **What they are accepting comes first, by itself.** Nothing is asked
  until the person agrees in so many words.
- **Then one question in each message,** and the question is the last
  thing in it. What they have already said is never asked again.
- **A question is settled in one of three ways, and no other:** the
  person answered it; they took the usual, where it has one; or they
  said to leave it out, which their full name and what to call them
  allow. "The usual for the rest" takes the usual wherever there is one.
- **A person who named their repository themselves is always asked what
  to call the system.** They are offered their name for it, and told
  that it is Centered otherwise. "The usual for the rest" leaves that
  one open, since only they can say whether the name they gave is the
  one.
- **Nothing is written while a question is open.** `setup_instance.py start`
  refuses, and names what is still open. "I agree" answers no question.
- **Nothing is written before that either.** The script keeps the
  answers nowhere: the assistant passes them back each time, so a
  person who stops part way has left nothing behind.
- **What setup says at the end is on the page too.** Every sentence is
  there with the fact it is said under: the names and choices, a checkup
  that runs by itself, where the instance is kept, how the assistant is
  found next time. `setup_instance.py hand-over` reads the instance for nearly
  all of those and prints the words, and the assistant says them as
  they are. It tells the script only what the script cannot know, such
  as something the person has already asked to have kept.

`scripts/check_interview.py` walks the interview in made-up
repositories with every change: one step at a time, nothing written
until every question is settled, and no usual taken that was not
chosen. It also holds the script to the page's words at the end,
whatever is true of the instance.

## Names

Setup asks for four names, and each can be changed later by saying so.
A usual name is used only when the person takes it, and a name is left
out only when they say so.

| Name | Kept in | The usual, or what leaving it out does |
|---|---|---|
| What the person is called | `called` in `settings.md` | No usual. Left out, no name is used |
| The person's full name | `full_name` in `settings.md` | No usual. Left out, no name is used |
| What the person calls the system | `system_name` in `settings.md` | Centered. In a repository they named themselves, it is always asked |
| What the person calls the agent | `assistant_name` in `settings.md` | EF |

The settings page is the only place these are kept. An instance set up
before that kept them in `about-me.md` and the word list, and its next
update moves them across. The person's own record in people carries the
full name too, kept in step with the settings page, which wins.

A person may name the repository itself what they want the system called;
setup then offers that name, written the way a person would write it
(`my-harbor` is "My Harbor"), and says that it is Centered otherwise.
Whatever the system is called, nothing is renamed: the folders, files
and skills keep their names, `.centered` among them, and the person's
name for the system is used only in conversation.

Every commit in a personal instance ends with a line naming the person and the
agent, such as `Rowan E. Hale, assisted by EF`. Above it, a `Skill:` line
names each skill that shaped the change. Some platforms have an assistant
add lines of their own to every commit; those come after the names line,
and never in place of either. A commit that lacks a `Skill:` line is left
as it is, since history is never rewritten. A checkup counts such commits
and says nothing, and a usage report, if the person said yes to them,
gives the count and nothing else.

`records/personhood/questions/` holds the few things only the person can
settle, such as which of two recorded dates is right. A checkup keeps them
there and asks one, once, when its subject comes up.

`records/personhood/nudges/` holds a small record for each thing that
was helping the person and has gone quiet, and for each thing they
wanted to do and set aside for a quiet day, and
`records/personhood/nudges.jsonl` has one line for each nudge that was
said, and for when the person said they were worn out or better. The
`nudges` skill keeps both, and works out from them when a nudge may be
said again.

## Sample records

Centered comes with a small set of invented records in
`records-sample/`, so that a person can explore before any of it is
about them. Each is marked `sample: true`. Trying Centered makes the
instance's folder, writes `trying.md` in it, and copies the samples into its
`records/`, where the skills read them, with their dates moved so that the
newest day is yesterday. The samples are never committed
there. They are only there until the instance is set up: setup clears every
sample from `records/` in the same step, and keeps anything else there
as the person's. A person's own records never sit beside invented ones
once the instance is set up. See
[`records-sample/README.md`](../records-sample/README.md).

## Settings

`settings.md` holds the person's choices that cut across skills. It is a
page meant to be read and changed by hand as well as by asking: each
choice is one line, a name and a value, under a few plain words that say
what it is and what each value means. Each choice is headed by the
question the person was asked at setup, and the page opens by saying how
to change something: ask, or change the word after the colon.

```
## May a short summary go back to the people who make Centered?

It says which skills were used and where one fell short, so they can be
improved. It never holds your records, names or words, and you keep a
copy of anything sent. docs/usage-report.md shows an example.

- on: a summary goes once a month
- off: nothing leaves

telemetry: off
```

What the page says is always honoured. A list is written with commas
between its parts.

| Setting | Values | Meaning |
|---|---|---|
| `telemetry` | `on`, `off` | Whether a usage report goes to the people who make Centered each month: which skills were used, and what checkups put right. Nothing from the records is in one. It is `off` unless the person turns it on. |
| `time_zone` | A time zone's name, such as `Europe/London` | Optional. Where the person's days are, so dates and times come out right on a machine whose clock is set to another zone, such as a cloud session. Centered keeps it without asking once it is plain, and it follows them when they move or travel. Empty: the machine's own clock. |
| `privacy` | `checked`, `attested`, `local` | Not a choice. How it was established that the instance is private: GitHub reports its repository private, the person has said that it is, or it is kept nowhere but this machine. Setup begins only with one of the first two. Centered writes it, and looks again whenever where the instance is kept changes. See [Where the records are kept](#where-the-records-are-kept). |
| `checkup` | `daily`, `weekly`, `monthly`, `off` | Optional. How often a checkup runs by itself, where the person's platform can run things on a schedule. Setup makes it `daily` there without asking, and says so. `off` means the person asked for it to stop. Absent where no platform could. |
| `checkup_on` | A list of platform names | Optional. The platforms that hold a scheduled task for this instance, by the names used in `catalogs/native.json`. |
| `nudges` | `auto`, `off`, `light`, `usual`, `more` | Optional. How much Centered may speak first, for every kind of nudge. `auto`, also when absent: Centered looks after the level, easing off when a nudge grates and coming back lightly after a rest. `off`: no nudge, ever. `light`: about one a fortnight at most. `usual`: about one a week. `more`: one every few days. A fixed value is always honoured as it stands. |
| `nudges_without` | A list of kinds | Optional. Kinds of nudge the person has asked not to get: `centering`, `back`, `slow-down`, `low-energy`, `encouragement`, `set-aside`. |
| `sources` | A list of repositories | Optional, and meant for testing. Where skills come from, in place of `four-corner-circle/centered`. |

Updates are not a choice on this page, which only says where they come
from. Centered is kept apart from the instance: it arrives with the plugin,
when the app's own settings for plugins say, or with the clone, when
the person brings it up to date. The page's own words about this are
written for the plugin, whichever way Centered is kept.

The file records no dates. The git history shows when each choice was made
and changed.

## Used from more than one place

A person may use their instance from a phone, a computer and a task that
runs by itself. Each place has the files to itself, and they meet at the
repository on GitHub, its remote. Two rules keep them in step, and both
are the assistant's to follow, never the person's:

- **Pull first.** Every conversation starts by bringing in what other
  places have saved, before anything is read.
- **Push after every commit.** Nothing is left where only one place can
  see it. The person is never asked whether to commit or to push.

One script does both: `scripts/sync_instance.py`, in the `plain-text-records`
skill.

Git keeps a repository as one thing, so the whole of it is brought in
and sent: the instance, and whatever the person has saved beside it. The
script commits nothing of theirs out there. A note of their own that is
changed and not saved yet is theirs to save: the assistant says so
once, offers, and saves it on a yes. What another place changed waits
until then. The one exception is a folder that a skill keeps for them
there, as `writing` keeps `Writing/`: what they change in it is saved
as that skill says, without asking.

An instance has one line of history, on its main branch, `main`. Some places
start every conversation on a branch of their own, and the script works
the same there: it brings in what the main branch has, and sends what is
here to it, whatever branch the place is on. Setup sends the instance's
first commit the same way, so a new repository on GitHub starts from
`main`. Where a place may send only to its own branch, what was saved
there waits on that branch, safe, every other place brings it in from
there, and it joins the main branch when a place that may write there
next looks. The checkup watches for it.

All of that is for an instance at the top of its repository, which is where
setup makes it. A `.centered` folder put deeper in a repository by hand
is another matter: that repository is not the instance's, it may be shared
with other people, and its branches are not the instance's to bring
together. There the script stands aside and sends nothing.

When two places have each saved something, the script merges them in a
commit of its own, made apart from the files the person has open, and
never rewrites history. When both changed the very same thing:

| What was changed in both places | What happens |
|---|---|
| A log (`.jsonl`) in the instance | Every line from both is kept. |
| A record | One version stays as the record. The other is kept at its end, under "Two versions", until the person says which is right. They are told in one sentence. |
| Anything else of the person's own: a skill or a preference of theirs, or a file beside the instance | The file holds one version, and what the other place had is kept in a file under `set-aside/`, until the person says which is right. |
| Something one place removed and the other changed | It stays removed. Forgetting wins. |
| Something one place renamed, or whose folder it renamed | It has its new name, with what the other place wrote in it under the old one. A record each place renamed its own way is kept under both names, and a record added to a folder the other place renamed is kept in the folder's new place. |
| `manifest.json` | Every skill either place lists is kept. |
| `settings.md`, a list under `catalogs/` | The version on the instance's main branch is taken. |

If the remote cannot be reached, work goes on from what is here, the
person is told once, and it is sent the next time.

An instance whose repository comes to be kept somewhere new is looked at
again before anything is sent there, as at setup. That is so when its
address is changed, when it is given a second place to be sent to, and
when it had none and is given one. The `privacy` setting then records what
was found. Each place the instance is used from also notes, in the
repository's own git folder there, which address was looked at, and sends
nothing to any other. That note is never committed or sent on.

## Where the records are kept

An instance is part of a git repository, and its records go only where git
sends them. Centered is made and tested with that repository kept
**private, on GitHub**, either way Centered is had. GitHub can say that
the repository is private (`checked`), its history is safe if a computer
is lost, and the instance can be used from more than one place.

Records start in a repository that is kept somewhere. In a folder that
is in no repository, or in one kept nowhere but that computer, setup
stops before anything is asked, and the assistant offers to make a
private repository on the person's GitHub, or shows them how.

Anywhere other than GitHub is **not something we take into account as
Centered changes, so it may stop working at any point**:

| Where | What happens |
|---|---|
| A drive the person owns, such as a USB drive or a home server, or a private repository with another host | Setup goes ahead once the person has said, in so many words, that it is private and secure (`attested`). |
| On one computer only, with no remote | Setup does not begin there. An instance that was set up and is later taken off the place it was kept is noted as `local`: it is lost with that computer, and can be used from nowhere else. |

Setup says so once, when such a place is chosen, or when an instance is kept
somewhere new, and offers to keep the instance on GitHub instead. Where it
is kept stays the person's choice, and they are not asked about it
again.

**Never in a sync folder.** A folder that iCloud Drive, Dropbox,
OneDrive or Google Drive keeps in step is no place for an instance. Such a
service copies each file on its own, so when two places change the instance
before it has caught up, git's own files in it can end up mixed, and the
repository broken. And a folder there is easily shared, or linked to,
in ways that Centered cannot see or check. Keep the repository in a
folder outside them, and let git carry it between places, through its
remote.

## What the plugin brings

Where the assistant's app installs Centered as a plugin, the app lists
the plugin's core and method skills: the plugin's entry in
[`.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json)
names them, and `scripts/build_catalog.py` writes that list from the
catalog. Its interest and shared skills come with it too, and each joins
the person's list in `manifest.json` the first time it is wanted, so the
app's list stays short. An app that takes the plugin in the portable
Agent Plugins format reads every folder under `skills/`, so it lists
them all. The plugin brings two hooks, in the format
Claude's apps read and in the portable Agent Plugins format:

- **As a conversation starts**, in a repository that holds a person's
  instance, or in a folder that holds only repositories and has one such
  among them, the first hook brings the instance up to date, points the
  assistant to `AGENTS.md`, in the plugin, and names the skills in use
  that the app does not list: the person's own, with the skill each
  stands in for or adds to, and the interest and shared skills on their
  list. Where the person is trying Centered, it points there too. In an
  empty folder it says only that setup is there if they want it.
  Anywhere else it says nothing, a folder that holds Centered itself
  included.
- **Before each command the assistant runs** in a repository that holds
  an instance, the privacy guard refuses four things, even when the person
  asks: making a repository public, or making one that is public from
  the start, as every fork of Centered is; sending the instance to
  Centered's own repository; putting anything in a gist; and switching
  off the instance's protections. That last is a commit without its settings
  check, another place for its git hooks, a change to its commit check,
  or a change to the `AGENTS.md` or `CLAUDE.md` at the top of the
  repository or to the plugin's own files. It holds back one thing
  more: a plain commit in another repository that the person keeps some
  of their writing in, which goes instead through the check that keeps
  their records out of it.
  The guard reads only the plain shapes of those commands, so it backs up
  the skills and never stands in for them.

`scripts/check_hooks.py` tries both in made-up folders with every change.

## With a clone

A clone of Centered's repository is the same tool without the plugin
round it. The scripts treat its folder as they treat a plugin's, and
the instance it sets up is the same. What differs is what an app does for a
plugin and nothing does for a folder:

- **Nothing is said as a conversation starts.** The first time, the
  person tells their assistant where the clone is: "Read AGENTS.md in
  the centered folder in my home folder, and set me up." Setup writes
  the `AGENTS.md` at the top of their repository, and the script that
  keeps the instance in step notes the clone's folder in that repository's
  own git settings on that machine, as `centered.home`. From then on
  that page leads an assistant there: it asks git for `centered.home`,
  and reads Centered's own `AGENTS.md` in the folder named. Most
  assistants read the `AGENTS.md` at the top of a repository by
  themselves. One that does not is told to, in two words, as a
  conversation begins.
- **No guard checks a command before it runs.** The privacy guard is a
  hook, and hooks come only with a plugin. The skills are what keep an
  instance private, with the guard or without it: it only backs them up.
- **Updates are the person's to bring.** `git pull` in the clone brings
  Centered up to date. The next conversation notes the new versions in
  the instance's `manifest.json`, as it does with the plugin.
- **No app lists the skills.** The assistant reads the name and
  description of each skill in use from the clone, as Centered's
  `AGENTS.md` says. The first time it checks that the instance is in step,
  it notes in `manifest.json` that Centered is a clone, and the repository
  then holds a command for every skill in use: `/centered:circle` in
  Claude Code, and `/circle` in most other apps.
- **Each computer has its own clone.** `centered.home` is kept for one
  machine and is never sent on. On another computer the person clones
  Centered again and says once where it is.
- **The clone holds nothing of the person's.** Setup does not begin in
  a folder that holds Centered itself, and git leaves `.centered/` out
  there.

## What a personal instance is not

- **Not a fork.** A fork of a public repository is public. Setup makes
  a private repository with the person, or uses one they made.
- **Not Centered's own repository, a clone of it or a copy of it.**
  Setup refuses there, and Centered's skills are never kept in a
  person's repository. Earlier in the pre-release, a person could make
  their repository from Centered's with **Use this template**, and it
  held all of Centered beside their records. That way of keeping an instance
  is no longer kept current: `skill-updates` changes nothing in an instance
  whose `manifest.json` names no plugin.
- **Not public.** Everything in `records/` is private. Setup will not write
  records anywhere it cannot establish as private.
- **Not in a sync folder.** See
  [Where the records are kept](#where-the-records-are-kept).
- **Not a place to edit published skills.** They are not in the instance at
  all: the plugin or the clone carries them, and they change only by
  update. A personal variation is a user skill: a small one that adds
  to the original, or the person's own copy of the whole of it. See
  [A person's own copy of a published skill](skills.md#a-persons-own-copy-of-a-published-skill).

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
