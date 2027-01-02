# What a personal instance holds

Everything 4C² Centered keeps for a person is stored in a private git
repository of their own, kept on GitHub or, at their own choice,
somewhere else they vouch for. They can begin before it has that home:
[Where the records are kept](#where-the-records-are-kept) says where it
is until then. Some of it is hidden: their instance of 4C² Centered is
one folder, `.centered`, at the top of that repository, with their
records in it. Some of it can be seen: what they will want to open
themself, such as their writing, is beside that folder,
in plain sight. The instance becomes theirs when the
`centered-setup` skill has run. 4C² Centered itself is never in that
repository. It reaches the person's assistant as a plugin: the
assistant's app installs 4C² Centered, which carries its skills, and
brings their updates. The person works in their own repository.

Two small things are kept in the assistant's app instead, because only
the app can do them: a reminder the person asked for, and the schedule
of a checkup that runs by itself. The [privacy policy](privacy.md) says
what each holds.

## The plugin

| | With the plugin |
|---|---|
| 4C² Centered's skills | In the plugin, installed in the assistant's app |
| Updates | The app brings them with the plugin. Its settings for plugins say when. |
| What the person's repository holds | Only what is theirs |
| Which assistant | One whose app can install the plugin. In an app that cannot install plugins, 4C² Centered is not offered yet |
| How an assistant finds 4C² Centered | The plugin says, as each conversation starts. Where it said nothing, `AGENTS.md` at the top of the person's repository leads there |
| From more than one place | The plugin is added in each app. Added on one computer, it is on that computer only. Where the app can keep a plugin in the account the person signs in with, it is added there, and can then go with them wherever they sign in |
| The privacy guard before each thing the assistant does with a tool | Yes, where the app runs a plugin's hooks |
| Commands that call a skill by its name | The app lists the core and method skills, and the repository holds the rest |
| How it starts | "Set me up", in any conversation |

The repository is kept private, on GitHub, where 4C² Centered is made
and tested. See
[Where the records are kept](#where-the-records-are-kept).

A repository opened where 4C² Centered is not finds none of
4C² Centered's skills: in an app without the plugin, or on a phone or in
the cloud when the plugin was added on one computer only. The
`AGENTS.md` at its top has the assistant say so, offer to say how to add
it there, and keep nothing until 4C² Centered is found. Where the person
already had a page of that name, it stays theirs, and the assistant is
told none of this. The same goes for an app that does not read such a
page by itself.

## What a person's repository holds

At the top of the repository:

| Path | What it is | Who changes it |
|---|---|---|
| `README.md` | A welcome page for the person: how to use what is here, in a few lines. 4C² Centered writes it once, where the repository has never had a README. From then on it is theirs: 4C² Centered never writes it again, and never puts it back if they remove it. | Setup, or the first update in a repository that never had one. Then the person. |
| `AGENTS.md` | A short page for an assistant that was handed nothing: it says that this repository holds a person's instance, and how to find 4C² Centered on this machine. It is not 4C² Centered's own `AGENTS.md`, which stays in the plugin. 4C² Centered keeps it current, and puts it back if it goes. A page of that name the person already had is theirs, and stays as it is. Where the privacy guard runs, it refuses an assistant's change to a page called `AGENTS.md` or `CLAUDE.md` at the top of the repository, the person's own included, even when they ask: the person changes those by hand. | Setup and `skill-updates`. One of the person's own: the person. |
| `.gitignore` | Names of files for git to leave out: what a computer or Python leaves in a folder by itself, such as `.DS_Store`. Where a rule of the person's own would leave out `.centered` itself, two more lines let git save it. Any other line in it is the person's, and stays as it is. | Setup and the checkup, each adding lines that are missing, and the person. |
| `.claude/commands/centered/`, `.agents/skills/` | The commands that call a skill by its name: `/centered:birdwatching` and the like in Claude Code, and in most other apps `/birdwatching`, `$birdwatching` or `@birdwatching`, as the app has it. See [Calling a skill by its name](skills.md#calling-a-skill-by-its-name). Each only says which skill to read and follow. The interest and shared skills on the person's list have one, and their own skills. | Written from `manifest.json` by the scripts that change it, and put right by the checkup. Never by hand. |
| `.centered/` | The instance: the person's records and the rest of what makes 4C² Centered work for them, in the next table. Its name begins with a dot, so most file listings leave it out. It is the person's, and they can look inside whenever they like. | See the next table. |
| `.git/` | Git's own folder. In each place the instance is used from, 4C² Centered keeps a few things of its own there, never committed or sent on: the check that runs before a commit that changes `settings.md`, and notes for itself, such as where 4C² Centered is on that machine, which address was looked at and may be sent to, and what setup found, kept for what it says at the end. Where git had been told no name to put on a commit, it is given the person's there, or the system's where they gave none, and no address. That name goes along when theirs changes on the settings page, and one they gave git themselves is never changed. | Git, and in each place `plain-text-records` and setup. |
| `Writing/` | Present once the person writes with 4C² Centered: what they write, in plain sight, where any tool of theirs can open it. A folder for each kind, such as `Writing/Poems`, and one plain file for each piece, named by its title. The `writing` skill makes the folders and saves what is in them, the person's own changes included. What 4C² Centered keeps about a piece, such as how far along it is and the notes on it, stays in the records. | The person, in any tool they like, and the `writing` skill. |
| Anything else | The person's own: notes, a journal, another project. 4C² Centered leaves it as it is, and commits none of it unless the person says so. | The person. |

A folder that a skill makes at the top, for something the person will
want to open themself, is named in UpperCamelCase: each word with a
capital, and nothing between them. That is only the name it starts
with. When the person asks for another name or place, such as
`writing/poems`, the skill moves it and keeps what they asked for as
their preference, beside the skill.

Inside `.centered`:

| Path | What it is | Who changes it |
|---|---|---|
| `manifest.json` | The skills in use in this instance, and what carries them. Together with the privacy line that setup writes in `settings.md`, it marks an instance that has been set up. An instance that loses it, or whose own is damaged, gets it back from its history: `centered-setup` puts it back, and asks none of its questions again. See [The catalog and the manifest](catalog-and-manifest.md). | Setup, and the skills that add, update and remove skills. |
| `settings.md` | The person's choices. | Setup, the person, by asking or by hand, and 4C² Centered itself for the lines nobody is asked about. |
| `records/` | Everything the person has told 4C² Centered. While they are trying 4C² Centered it holds the invented samples, which setup clears. | The person, by talking. |
| `.gitignore` | A few lines for git, which say that it saves every record and what is in `catalogs/`, `outbox/`, `reports/` and `set-aside/`, whatever a rule of the person's own, or one for their whole computer, leaves out. | Setup, and the checkup in an instance that does not have it yet. |
| `skills/` | The person's own user skills, and nothing else: a published skill is never in an instance. | The person, by asking, through `skill-maker` and `skill-updates`. |
| `catalogs/native.json` | A note of what the assistant's own platform offers: its built-in skills, connectors, plug-ins and tools. For each tool the person's skills work with, it also has the newest release seen from that tool's makers. It is how 4C² Centered avoids building what is already there. Once the person has been told that an app does not run the privacy guard, that is noted there too. It never leaves the instance. | The `native-skill-discovery` skill. |
| `trying.md` | Present only while the person is trying 4C² Centered with the sample records, before agreeing to anything: a short page that says so. Setup removes it. | Setup. |
| `set-aside/` | Present only when something of the person's own that is not a record, such as a skill of theirs or a note beside the instance, was changed in two places before they were brought together: one plain file for each, showing what the other place had. A file leaves once the person has said which is right. | `plain-text-records`, as it brings two places together. |
| `outbox/` | Present only while something is queued for the people who make 4C² Centered: a fault in a skill, an idea, a comment, a change the person made to a published skill, or a skill of their own that they offer. One plain file for each, holding exactly what will be posted and nothing from their records. A file is here only once the person has seen it and said yes, and leaves when it is posted. Drafts are in `reports/drafts/`, what went is in `reports/sent/` with where it is, and what they decided against, or what was theirs to send in private, is in `reports/not-sent/`. [`issues.md`](issues.md) has the whole path. | The `outbox` skill, and `skill-updates` for an offered change. |
| `reports/updates/` | Present only for a person who has had something of theirs written up for the people who make 4C² Centered, or asked to hear more about updates, between a scheduled checkup and the next conversation: what the updates changed and what became of their offers, told once and then removed. | The `system-checkup` and `skill-updates` skills. |
| `reports/improvement/` | Usage reports, if the person said yes to them: one plain file for each month, holding exactly what was sent. [`usage-report.md`](usage-report.md) shows an invented one. | The `improvement-reports` skill. |
| `AGENTS-user.md` | Retired. An instance set up long ago may still have it: the checkup moves each line to a preference beside the skill it is about (`plain-text-records-user-pref` for how the person wants to be worked with in general), and removes it. | The checkup, once. |

Every script finds the instance from anywhere in the repository, and names
each file from the top of the instance: `records/`, `settings.md`. A file
beside the instance is named with `../` in front, as `../AGENTS.md`.

4C² Centered's own repository holds none of this: no `.centered` folder
and no commands. Git leaves that folder out there, and
`scripts/check_personal_files.py` refuses a change that brings any of
it in.

The person has a record of their own in `records/personhood/people/`,
like everyone they know, found by `to_me: [myself]`. It holds the lasting
facts they have given about themself, such as their date of birth and
height, kept once so that any interest can read them. Setup makes it
when the person gives a name, with that name and no other fact, and the
facts join it as they come up. Where no name was given, it starts with
the first such fact. An instance from before this
kept them in `about-me.md`, and its next checkup moves them across.

## How setup asks

Setup is the one conversation in 4C² Centered that a program leads, word
for word. What is asked there, and what happens to the answers, matters
too much to leave to how an assistant reads a page.

One page holds all of it:
[`skills/centered-setup/assets/interview.json`](../skills/centered-setup/assets/interview.json).
It has the welcome, what the person is accepting, each question in order,
the usual answer where a question has one, the place for their records,
the step on GitHub, and what each reply settles. The setup script reads
it and prints one step at a time, with `setup_instance.py ask`: what to say
now, and which options each reply adds. The assistant says it, waits,
and runs the script again with what the person answered. An assistant
that cannot run the script reads the same page and does the same by hand.

- **It looks first.** Where they already use 4C² Centered, it asks
  nothing.
- **Then it welcomes them, and says what they are accepting.** Nothing
  is asked until the person agrees in so many words.
- **Then one question in each message,** with a few words on it, and
  nothing after that. What they have already said is never asked again.
- **A question is settled in one of three ways:** the
  person answered it; they took the usual, where it has one; or they
  said to leave it out, which their full name and what to call them
  allow. "The usual for the rest" takes the usual wherever there is one.
  The one exception is a question that two tries did not settle: a
  reply that settles nothing brings the question once more, worded
  another way, and if that settles nothing either, setup goes with the
  usual, or without the name, and says so in a few words. It is not
  asked a third time.
- **In an empty repository that they named themselves, what to call the
  system is always asked.** "The usual for the rest" leaves that one
  open, since only they can say whether the name they gave is the one.
- **Nobody needs GitHub, or a repository, to be set up.** Where they
  began with neither, nothing is asked about a place: setup makes the
  repository for them, where they are. In a private one of their own
  that is already kept somewhere, nothing is asked either. Where that
  holds other things, they choose: there, in one hidden folder beside
  them, or a new one. There, their assistant looks after the whole
  repository from then on, and keeps all of it on its one main branch.
  When they stop, it is theirs to look after again. Where an organization
  owns it, setup says that
  other people may be able to open it, and they choose as well. Where
  setup cannot see that one is private, it asks them to check, and to
  say that it is, and that only they can open it.
- **Nothing is written while a question or the place is open.**
  `setup_instance.py start` refuses, and says what is still open. "I
  agree" answers no question.
- **Nothing is written before that either.** The script keeps the
  answers nowhere: the assistant passes them back each time, so a
  person who stops part way has left nothing behind but, at most, a
  new folder, with nothing in it.
- **What setup says at the end is on the page too.** Every sentence is
  there with the fact it is said under: the names and choices, a checkup
  that runs by itself, where the instance is kept, how the assistant is
  found next time. `setup_instance.py hand-over` reads the instance for nearly
  all of those and prints the words, and the assistant says them as
  they are. It tells the script only what the script cannot know, such
  as something the person has already asked to have kept.
- **The step on GitHub comes last,** once they are using it, where their
  records have no home yet. The assistant offers it when a few things
  are kept, or when they are about to go: a new private repository on
  their GitHub, named after what they called the system. The assistant
  makes it, or gives them a link with everything filled in, and they
  press one button. If they have one already that only they can open, it
  goes there: the two histories are joined, and a page that both had
  stays theirs. A "not now" is fine, and it is brought up again when it
  helps. `setup_instance.py home` prints the words, one message at a
  time, and writes nothing.

`scripts/check_interview.py` walks the interview in made-up
repositories with every change: one step at a time, nothing written
until every question and the place are settled, and no usual taken that
was not chosen, but for a question that two tries did not settle. It
also holds the script to the page's words at the end, whatever is true
of the instance.

## Names

Setup asks for four names, and each can be changed later by saying so.
A usual name is used only when the person takes it, and a name is left
out only when they say so, but for a question that two tries did not
settle, as [How setup asks](#how-setup-asks) says.

| Name | Kept in | The usual, or what leaving it out does |
|---|---|---|
| What the person is called | `called` in `settings.md` | No usual. Left out, no name is used |
| The person's full name | `full_name` in `settings.md` | No usual. Left out, what they are called stands in its place on the line that ends every commit; with neither, no name is used |
| What the person calls the system | `system_name` in `settings.md` | Centered |
| What the person calls the agent | `assistant_name` in `settings.md` | EF |

The settings page is where these are kept and read. An instance set up
before that kept them in `about-me.md` and the word list. No update
moves them across now; the commit that brings two places together
still reads them there for its names line. The person's own record in
people carries the full name too, or what they are called where that is
all they gave. Where that record has another name, the settings page wins.

A person may name the repository itself what they want the system called.
Where it holds nothing else, setup offers that name, written the way a
person would write it (`my-harbor` is "My Harbor"), and says that it is
Centered otherwise. Whatever the system is called, nothing is renamed:
the folders, files and skills keep their names, `.centered` among them,
and the person's name for the system is used only in conversation, for a
new folder or repository that setup makes, and as the name git puts on
each change where it has no other.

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
there and asks one, once, when its subject comes up. A question that
offers the person something, such as a tool their app could add, rests
after a no, or no answer, and may come back as the `nudges` skill says,
while a question about a slip in the records is asked at most one time.

`records/personhood/nudges/` holds a small record for each thing that
was helping the person and has gone quiet, and for each thing they
wanted to do and set aside for a quiet day, and
`records/personhood/nudges.jsonl` has one line for each nudge that was
said, for each change in how much 4C² Centered speaks first while the
setting `nudges` is `auto`, with why, and for when the person said they
were worn out or better. The `nudges` skill keeps both, and works out
from them when a nudge may be said again.

## Sample records

4C² Centered comes with a small set of invented records in
`records-sample/`, so that a person can explore before any of it is
about them. Each is marked `sample: true`. Trying 4C² Centered makes the
instance's folder, writes `trying.md` in it, and copies the samples into its
`records/`, where the skills read them, with their dates moved so that the
newest day is yesterday. The assistant commits none of the samples
there. They are only there until the instance is set up: setup clears every
sample from `records/` in the same step, committed or not, and keeps
anything else there as the person's. A person's own records never sit
beside invented ones once the instance is set up. See
[`records-sample/README.md`](../records-sample/README.md).

## Settings

`settings.md` holds the person's choices that cut across skills. It is a
page meant to be read and changed by hand as well as by asking: each
choice is one line, a name and a value, under a few plain words that say
what it is and what each value means. Each choice is headed by a
question, of which setup asks only those about the four names and the
summary below. The page opens by saying how to change something: ask, or
change the word after the colon.

```
## May a short summary go back to the people who make 4C² Centered?

It says which parts of 4C² Centered were used and which didn't work
well, so they can be improved. It never holds your records, names or
words, and you keep a copy of anything sent.
See https://centered.fourcornercircle.com/docs/usage-report.html for an
example.

- on: a summary goes once a month
- off: no summary goes

telemetry: off
```

What the page says is honoured wherever it can be understood. A value
that cannot be is put back to what it was, and the person is told once.
So is a change to `privacy`, which is not a choice. A yes to sending
something counts only by itself: with anything else there, it is `off`.
Whatever else the person wrote stays on the page. A list is written with
commas between its parts.

| Setting | Values | Meaning |
|---|---|---|
| `telemetry` | `on`, `off` | Whether a usage report goes to the people who make 4C² Centered each month: which skills were used, and what checkups put right. Nothing from the records is in one. It is `off` unless the person turns it on. |
| `contributing` | `on`, `off` | Whether the person has agreed to the [contributor agreement](contributor-agreement.md), so that a change, a skill or words they offer for 4C² Centered may be taken in. `off` until they agree, which they are asked the first time they offer a change or a skill. While it is `off`, the `outbox` skill queues and posts neither. A fault, an idea or a comment goes on their yes to its text, whatever this says. A usage report goes by `telemetry`, not by this. |
| `time_zone` | A time zone's name, such as `Europe/London` | Optional. Where the person's days are, so dates and times come out right on a machine whose clock is set to another zone, such as a cloud session. 4C² Centered keeps it without asking once it is plain, and it follows them when they move or travel. Empty: the machine's own clock. |
| `privacy` | `checked`, `attested`, `local` | Not a choice. How it was established that the instance is private: GitHub reports its repository private, the person has said that it is or their assistant saw on GitHub that it is, or it is kept nowhere but this machine. It is `local` from setup on where the repository has no home yet, and one of the first two once it has. 4C² Centered writes it, and looks again whenever where the instance is kept changes. See [Where the records are kept](#where-the-records-are-kept). |
| `checkup` | `daily`, `weekly`, `monthly`, `off` | Optional. How often a checkup runs by itself, where the person's platform can run things on a schedule and 4C² Centered is there when they run. Setup makes it `daily` there without asking, and says so. `off` means the person asked for it to stop, or no longer agrees to the terms: then there is a checkup only when they ask for one, or when something turns out to be broken. Absent where no platform could: then there is one about once a month, while they talk. |
| `checkup_on` | A list of platform names | Optional. The platforms that hold a scheduled task for this instance, by the names used in `catalogs/native.json`. |
| `nudges` | `auto`, `off`, `light`, `usual`, `more` | Optional. How much 4C² Centered may speak first, for every kind of nudge. `auto`, also when absent: 4C² Centered looks after the level, easing off when a nudge grates and coming back lightly after a rest. `off`: no nudge, ever. `light`: about one a fortnight at most. `usual`: about one a week. `more`: one every few days. A fixed value is always honoured as it stands. |
| `nudges_without` | A list of kinds | Optional. Kinds of nudge the person has asked not to get: `centering`, `back`, `slow-down`, `low-energy`, `encouragement`, `set-aside`. |
| `update_news` | `quiet`, `open` | Optional. How much the person is told about updates: only what they would notice (`quiet`), or what changed and what became of their offers (`open`). Absent: `quiet` until something of theirs has been written up for the people who make 4C² Centered, and `open` from then on. |
| `sources` | A list of repositories | Optional, and meant for testing. Where a published skill as it once was is looked for, in place of `four-corner-circle/centered`, to keep a person's own copy of it in step. |

Updates are not a choice on this page, which only says where they come
from. 4C² Centered is kept apart from the instance: it arrives with the
plugin, when the app's own settings for plugins say.

The file records no dates. The git history shows when each choice was made
and changed.

## Used from more than one place

A person may use their instance from a phone, a computer and a task that
runs by itself. Each place has the files to itself, and they meet at the
repository on GitHub, its remote. Two rules keep them in step, and both
are the assistant's to follow, never the person's:

- **Pull first.** What other places have saved is brought in before
  anything in the instance is read: as a conversation starts, or when
  the instance is brought into one.
- **Push after every commit.** Nothing is left where only one place can
  see it. The person is never asked whether to commit or to push.

One script does both: `scripts/sync_instance.py`, in the `plain-text-records`
skill.

4C² Centered has to be in each place too, as [The plugin](#the-plugin)
says. Nothing in the repository brings it there, the commands kept there
included. On a phone or in the cloud, a conversation may also begin with
no repository in it, and nothing is kept until the person's is open.

Git keeps a repository as one thing, so the whole of it is brought in
and sent: the instance, and whatever the person has saved beside it. The
script commits nothing of theirs out there. A note of their own that is
changed and not saved yet is theirs to save: the assistant says so
once, offers, and saves it on a yes. What another place changed waits
until then. The one exception is a folder that a skill keeps for them
there, as `writing` keeps `Writing/`: what they change in it is saved
as that skill says, without asking.

An instance has one line of history, on its main branch: `main`, or,
where the place it is kept has branches and none of that name, the
branch that place starts from. Some places start every conversation on
a branch of their own, and the script works the same there: it brings
in what the main branch has, and sends what is here to it, whatever
branch the place is on. Setup sends the instance's first commit the
same way, so a new repository on GitHub starts from `main`, or from the
name that account has for a first branch. Where a place may send only
to its own branch, what was saved there waits on that branch, safe,
every other place brings it in from there, and it joins the main branch
when a place that may write there next looks. The checkup watches for
it.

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
| A log (`.jsonl`) in the instance | Every line either place added is kept, and a line either took out stays out. |
| A record | One version stays as the record. The other is kept at its end, under "Two versions", until it is settled. Where both can be true, the record is written to hold both. Where they cannot, the person is told in one sentence, and says which is right. Where one has a name that someone has left behind, the new name stands, and nobody is asked. |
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
nothing to any other. That note is never committed or sent on. A
repository that is made public keeps its address, so what is saved goes
on being sent there until that is noticed: each checkup looks, as far as
it can from where it runs. Once it is noticed, nothing more is kept or
sent until the repository is private again.

## Where the records are kept

An instance is part of a git repository, and its records are kept where git
sends them. 4C² Centered is made and tested with that repository kept
**private, on GitHub**. GitHub can say that the repository is private
(`checked`), its history is safe if a computer is lost, and the instance
can be used from more than one place.

Nobody needs that to begin. Where the person began in a folder that is in
no repository, or in one kept nowhere else, setup makes the instance
there, in a repository of their own on that machine (`local`). Where that
folder holds other things of theirs, it is a new folder instead. Until
their GitHub sync is up and running, everything is in that one place:

- **In an app whose chats each have a machine of their own,** it is only
  in that one chat, since the machine may go when the conversation does.
  They come back to the same chat until then.
- **On their own computer,** it is only in that folder, and lost if the
  computer is. They start their conversation there until then.

Setup says so at the end, and [How setup asks](#how-setup-asks) says when
the step on GitHub is offered. Once the repository is there, it is looked
at as any new place is, and everything kept so far is sent to it.

Anywhere other than GitHub is **not something we take into account as
4C² Centered changes, so it may stop working at any point**:

| Where | What happens |
|---|---|
| A drive the person owns, such as a USB drive or a home server, or a private repository with another host | Setup goes ahead once the person has said, in so many words, that it is private and secure (`attested`). |
| On one computer only, with no remote | It is noted as `local`, as every instance is that has no home yet, or was taken off the one it had: it is lost with that computer, and can be used from nowhere else. |

Setup says so once, when such a place is chosen, or when an instance is kept
somewhere new, and says that it can be kept on GitHub instead whenever
the person likes. Where it is kept stays their choice.

**Never in a sync folder.** A folder that iCloud Drive, Dropbox,
OneDrive or Google Drive keeps in step is no place for an instance. On
many computers that is so of Documents and the Desktop. Such a service
copies each file on its own, so when two places change the instance
before it has caught up, git's own files in it can end up mixed, and the
repository broken. And a folder there is easily shared, or linked to,
in ways that 4C² Centered cannot see or check. Nothing in 4C² Centered
looks for such a folder, so this is the person's to see to: keep the
repository in a folder outside them, and let git carry it between
places, through its remote.

## What the plugin brings

The assistant's app installs 4C² Centered as a plugin, and lists the
plugin's core and method skills: the plugin's entry in
[`.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json)
names them, and `scripts/build_catalog.py` writes that list from the
catalog. Its interest and shared skills come with it too, and each joins
the person's list in `manifest.json` the first time it is wanted, so the
app's list stays short. An app that takes the plugin in the portable
Agent Plugins format reads every folder under `skills/`, so it lists
them all. The plugin brings two hooks, small programs that the app runs
by itself, in the format Claude's apps read and in the portable Agent
Plugins format:

- **As a conversation starts**, in a repository that holds a person's
  instance, or in a folder that holds only repositories and has one such
  among them, the first hook brings the instance up to date, sends on
  what was saved and had not gone yet, points the assistant to
  `AGENTS.md`, in the plugin, and names the skills in use that an app
  may not list: the person's own, with the skill each stands in for or
  adds to, and the interest and shared skills on their list. Where the
  person is trying 4C² Centered, it points there too. In an
  empty folder it says only that setup is there if they want it, and
  what to run if an instance is brought in later. Where an instance has
  lost its list of skills, it says to put that back first. Anywhere else
  it says nothing, a folder that holds 4C² Centered itself included.
  Where an instance is brought in after a conversation has begun, or the
  app does not run a plugin's hooks, the assistant runs the same program
  itself, as `AGENTS.md` says, and gets the same words. When a
  conversation is picked up again, cleared or made shorter, the hook
  also looks just inside the folder it began in, if that is in no
  repository and holds 200 things at most, and says where an instance is
  if it finds exactly one.
- **Before each thing the assistant does with a tool,** a command, a
  change to a file or a call to a connected app, the privacy guard looks
  at it. In a repository that holds an instance, brought in later or
  there from the start, it refuses four things, even when the person
  asks: making a repository public, or making one that is public from
  the start, as every fork of 4C² Centered is; sending the instance to
  4C² Centered's own repository; putting anything in a gist; and
  switching off the instance's protections. That last is a commit made
  without the check of the settings page that runs before it, another
  place for its git hooks, a change to that check, a change written
  straight into the repository's own git settings file, or a change to a
  page called `AGENTS.md` or `CLAUDE.md` at the top of the repository,
  whoever wrote it, or to the plugin's own files. It holds back one
  thing more: a plain commit in another repository that the person keeps
  some of their writing in, which goes instead through the check that
  looks for anything from their records first.
  The guard reads only the plain shapes of these things, so it backs up
  the skills and never stands in for them.

`scripts/check_hooks.py` tries both in made-up folders with every change.

## What a personal instance is not

- **Not a fork.** A fork of a public repository is public. Setup makes
  a private repository with the person, or uses one they made.
- **Not 4C² Centered's own repository, a clone of it or a copy of it.**
  Setup writes nothing there, and 4C² Centered's skills are never kept in a
  person's repository. Earlier in the pre-release, a person could make
  their repository from 4C² Centered's with **Use this template**, and it
  held all of 4C² Centered beside their records. That way of keeping an
  instance is no longer kept current: `skill-updates` changes nothing in an
  instance whose `manifest.json` names no plugin. To go on with such an
  instance, make a private repository of its own, copy `records/` into
  `.centered/records/` there, and say "set me up": setup keeps the
  records that are already there, and asks its few questions again.
  Skills of the person's own, and the history, do not come with them
  this way.
- **Not public.** Everything in `records/` is private. Setup will not write
  records anywhere it cannot establish as private.
- **Not in a sync folder.** See
  [Where the records are kept](#where-the-records-are-kept).
- **Not a place to edit published skills.** They are not in the instance at
  all: the plugin carries them, and they change only by update. A
  personal variation is a user skill: a small one that adds to the
  original, or the person's own copy of the whole of it. See
  [A person's own copy of a published skill](skills.md#a-persons-own-copy-of-a-published-skill).

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
