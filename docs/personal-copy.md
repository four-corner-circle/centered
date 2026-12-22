# What a personal copy holds

A personal copy of Centered is a private git repository that belongs to one
person, kept on GitHub. It becomes theirs when the `centered-setup` skill
has run. There are two ways to have one:

- **Beside the plugin**, the way we strongly recommend. The assistant's
  app installs Centered as a plugin, which carries Centered's skills and
  brings their updates. The copy holds only what is the person's:
  `records/`, `settings.md`, `manifest.json`, any skills of their own,
  and the folders that skills write for them. See
  [Where a plugin carries the skills](#where-a-plugin-carries-the-skills).
- **A copy of the template.** It starts as a copy of
  `four-corner-circle/centered`, holds Centered's skills itself and keeps
  them up to date itself. It is a full way to use Centered, not an older
  one, for someone with a clear reason to have it so who knows how the
  two differ. It can [move to the plugin](#moving-to-the-plugin) later,
  once.

## The two ways

| | Beside the plugin (recommended) | A copy of the template |
|---|---|---|
| Centered's skills | In the plugin, installed in the assistant's app | In the copy, under `skills/` |
| Updates | The app brings them with the plugin. Its settings for plugins say when. | The copy fetches them itself, if the person chose that at setup |
| What the copy holds | Only the person's own files | All of Centered, and the person's own files |
| Which assistant | One whose app can install the plugin. A copy opened anywhere the plugin is not installed finds none of Centered's skills | Any that can read and change files in a folder, best of all one that can run commands |
| From more than one app | The plugin is added in each | Any assistant that opens the copy |
| The privacy guard before each command | Yes | Only where the plugin is installed too. The skills keep the copy private either way |
| How it starts | Setup, in an empty folder, makes a private repository on GitHub or uses one the person made | "Use this template" on GitHub, set to Private, then setup |
| Setup asks, one at a time | Five things | Six: the sixth is whether skills keep themselves up to date |
| Later | It stays as it is | It can move to the plugin, once, when the person asks |

Either way, the copy is kept in a private repository on GitHub, where
Centered is made and tested. See
[Where the records are kept](#where-the-records-are-kept).

## What a copy holds

The table lists what a copy can hold. A row that says so is only in a
copy of the template.

| Path | What it is | Who changes it |
|---|---|---|
| `AGENTS.md`, `CLAUDE.md` | What an assistant reads at the start of a conversation: whether the copy is set up, and how to find the skills. `CLAUDE.md` only points to `AGENTS.md`. Only in a copy of the template: beside the plugin, the plugin's are read. | Updates only, like a published skill. They are read-only in the copy. |
| `INSTALL.md` | Retired. Setup is in `centered-setup`, and the person's half is the front page of Centered. A copy of the template set up before may still have it: the checkup removes it. | The checkup, once. |
| `AGENTS-user.md` | Retired. A copy of the template set up before may still have it: the checkup moves each line to a preference beside the skill it is about (`plain-text-records-user-pref` for how the person wants to be worked with in general), and removes it. | The checkup, once. |
| `manifest.json` | The skills in use in this copy, the plugin that carries them where there is one, and in a copy of the template the pages that come with it. Together with the privacy line that setup writes in `settings.md`, it marks a copy that has been set up: a file of this name in a folder with no such page is something else's, and is left alone. A copy that loses it, or whose own is damaged, gets it back from its history, at setup. See [The catalog and the manifest](catalog-and-manifest.md). | Setup, and the skills that add, update and remove skills. |
| `settings.md` | The person's choices. | Setup, and the person, by asking. |
| `catalogs/` | `centered.json`, the latest list of published skills this copy has seen. It is how a copy can tell what has been published since. Only in a copy of the template: beside the plugin, the plugin's own list serves. | The `skill-updates` skill. |
| `catalogs/native.json` | A note of what the assistant's own platform offers: its built-in skills, connectors, plug-ins and tools. For each tool the person's skills work with, it also has the newest release seen from that tool's makers. It is how Centered avoids building what is already there. It never leaves the copy. | The `native-skill-discovery` skill. |
| `skills/` | Beside the plugin, only the person's own user skills. In a copy of the template, every published skill from the start as well, and those published since as updates bring them; every skill but a user skill is read-only there. | Updates, and the person's own user skills. |
| `.claude/commands/centered/`, `.agents/skills/` | The commands that call a skill by its name: `/centered:circle` and the like in Claude Code, and in most other apps `/circle`, `$circle` or `@circle`, as the app has it. See [Calling a skill by its name](skills.md#calling-a-skill-by-its-name). Each only says which skill to read and follow. In a copy of the template every skill on the list has one; beside the plugin, which gives the app its core and method skills itself, the interest and shared skills on the list have one, and the person's own. | Written from `manifest.json` by the scripts that change it, and put right by the checkup. Never by hand. |
| `records/` | Everything the person has told Centered. Before setup, git leaves it out, and while the person is trying Centered it holds the invented samples; setup clears them, and from then on git keeps it. | The person, by talking. |
| `set-aside/` | Present only if a published skill, or one of the pages that come with the copy, was changed by hand: one plain file for each such change, showing what was changed, kept when the skill or page was put back as published. A file leaves once the change has become a skill or a standing instruction of the person's own, or they say it does not matter. | The `skill-updates` skill. |
| `outbox/` | Present only while something is queued for the people who make Centered: a fault in a skill, an idea, a comment, or a change the person made to a published skill. One plain file for each, holding exactly what will be posted and nothing from their records. A file is here only once the person has seen it and said yes, and leaves when it is posted. Drafts are in `reports/drafts/`, what went is in `reports/sent/` with where it is, and what they decided against is in `reports/not-sent/`. [`issues.md`](issues.md) has the whole path. | The `outbox` skill, and `skill-updates` for an offered change. |
| `reports/updates/` | Present only for a person who has offered something to Centered, between a scheduled checkup and the next conversation: what the updates changed and what became of their offers, told once and then removed. | The `system-checkup` and `skill-updates` skills. |
| `reports/improvement/` | Improvement reports, if the person agreed to send them: one plain file for each, holding exactly what was or would be sent. [`usage-report.md`](usage-report.md) shows an invented one. | The `improvement-reports` skill. |

The published repositories have none of `manifest.json`, `settings.md`,
`catalogs/`, `reports/` or the commands.

The person has a record of their own in `records/personhood/people/`,
like everyone they know, found by `to_me: [myself]`. It holds the lasting
facts they have given about themself, such as their date of birth and
height, kept once so that any interest can read them. It starts when the
first such fact comes up. No copy comes with one. A copy from before this
kept them in `about-me.md`, and its next checkup moves them across.

## How setup asks

Setup is the one conversation in Centered that follows a script, word
for word. What is asked there, and what happens to the answers, matters
too much to leave to how an assistant reads a page.

One page holds all of it:
[`skills/centered-setup/assets/interview.json`](../skills/centered-setup/assets/interview.json).
It has what the person is accepting, each question in order, the usual
answer where a question has one, and what each reply settles. The setup
script reads it and prints one step at a time, with `setup_copy.py ask`:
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
- **A copy the person named themselves is always asked what to call the
  system.** It is offered their name for it, and told that it is
  Centered otherwise. "The usual for the rest" leaves that one open,
  since only they can say whether the name they gave is the one.
- **Nothing is written while a question is open.** `setup_copy.py start`
  refuses, and names what is still open. "I agree" answers no question.
- **Nothing is written before that either.** The script keeps the
  answers nowhere: the assistant passes them back each time, so a
  person who stops part way has left nothing behind.
- **What setup says at the end is on the page too.** Every sentence is
  there with the fact it is said under: the names and choices, a checkup
  that runs by itself, where the copy is kept, how the assistant is
  found next time. `setup_copy.py hand-over` reads the copy for nearly
  all of those and prints the words, and the assistant says them as
  they are. It tells the script only what the script cannot know, such
  as something the person has already asked to have kept.

`scripts/check_interview.py` walks the interview in a made-up copy of
each shape with every change: one step at a time, nothing written until
every question is settled, and no usual taken that was not chosen. It
also holds the script to the page's words at the end, whatever is true
of the copy.

## Names

Setup asks for four names, and each can be changed later by saying so.
A usual name is used only when the person takes it, and a name is left
out only when they say so.

| Name | Kept in | The usual, or what leaving it out does |
|---|---|---|
| What the person is called | `called` in `settings.md` | No usual. Left out, no name is used |
| The person's full name | `full_name` in `settings.md` | No usual. Left out, no name is used |
| What the person calls the system | `system_name` in `settings.md` | Centered. In a copy they named themselves, it is always asked |
| What the person calls the agent | `assistant_name` in `settings.md` | EF |

The settings page is the only place these are kept. A copy set up
before that kept them in `about-me.md` and the word list, and its next
update moves them across. The person's own record in people carries the
full name too, kept in step with the settings page, which wins.

A person may name the repository itself what they want the system called;
setup then offers that name, written the way a person would write it
(`my-harbor` is "My Harbor"), and says that it is Centered otherwise.
Whatever the system is called, nothing in the copy is renamed: the
folders, files and skills keep their names, and the person's name for
the system is used only in conversation.

Every commit in a personal copy ends with a line naming the person and the
agent, such as `Rowan E. Hale, assisted by EF`. Above it, a `Skill:` line
names each skill that shaped the change. Some platforms have an assistant
add lines of their own to every commit; those come after the names line,
and never in place of either. A commit that lacks a `Skill:` line is left
as it is, since history is never rewritten. A checkup counts such commits
and says nothing, and an improvement report, if the person agreed to
them, gives the count and nothing else.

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
about them. Each is marked `sample: true`. Trying Centered copies them
into `records/`, where the skills read them and git leaves them out.
They are only there until the copy is set up: setup removes
`records-sample/` and every sample in `records/` in the same step,
keeps anything else in `records/` as the person's, and has git keep
`records/` from then on. The history keeps the samples. A person's own
records never sit beside invented ones once the copy is set up. See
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

- on: a summary may be made now and then, kept in your copy until it can be sent
- off: nothing leaves

telemetry: off
```

What the page says is always honoured. A list is written with commas
between its parts.

| Setting | Values | Meaning |
|---|---|---|
| `updates` | `on`, `off` | Only in a copy of the template. Whether newer versions of skills, and skills published since the copy was made, may arrive. `off` freezes the copy as it is. Beside the plugin, the app brings their updates, and the page says so in place of this choice. |
| `telemetry` | `on`, `off` | Whether improvement reports may be made for the people who make Centered: which skills were used, what checkups put right, and what changed in the platform. Nothing from the records is in one. It is `off` unless the person turns it on. |
| `time_zone` | A time zone's name, such as `Europe/London` | Optional. Where the person's days are, so dates and times come out right on a machine whose clock is set to another zone, such as a cloud session. Centered keeps it without asking once it is plain, and it follows them when they move or travel. Empty: the machine's own clock. |
| `privacy` | `local`, `checked`, `attested` | Not a choice. How it was established that the copy is private: it has no remote, GitHub reports it private, or the person has said so. Centered writes it, and looks again whenever where the copy is kept changes. See [Where the records are kept](#where-the-records-are-kept). |
| `checkup` | `daily`, `weekly`, `monthly`, `off` | Optional. How often a checkup runs by itself, where the person's platform can run things on a schedule. Setup makes it `daily` there without asking, and says so. `off` means the person asked for it to stop. Absent where no platform could. |
| `checkup_on` | A list of platform names | Optional. The platforms that hold a scheduled task for this copy, by the names used in `catalogs/native.json`. |
| `nudges` | `auto`, `off`, `light`, `usual`, `more` | Optional. How much Centered may speak first, for every kind of nudge. `auto`, also when absent: Centered looks after the level, easing off when a nudge grates and coming back lightly after a rest. `off`: no nudge, ever. `light`: about one a fortnight at most. `usual`: about one a week. `more`: one every few days. A fixed value is always honoured as it stands. |
| `nudges_without` | A list of kinds | Optional. Kinds of nudge the person has asked not to get: `centering`, `back`, `slow-down`, `low-energy`, `encouragement`, `set-aside`. |
| `sources` | A list of repositories | Optional, and meant for testing. Where skills come from, in place of `four-corner-circle/centered`. |

The file records no dates. The git history shows when each choice was made
and changed.

## Used from more than one place

A person may use their copy from a phone, a computer and a task that
runs by itself. Each place has the files to itself, and they meet at the
copy's repository on GitHub, its remote. Two rules keep them in step, and both are the
assistant's to follow, never the person's:

- **Pull first.** Every conversation starts by bringing in what other
  places have saved, before anything is read.
- **Push after every commit.** Nothing is left where only one place can
  see it. The person is never asked whether to commit or to push.

One script does both: `scripts/sync_copy.py`, in the `plain-text-records`
skill.

A copy has one line of history, on its main branch, `main`. Some places
start every conversation on a branch of their own, and the script works
the same there: it brings in what the main branch has, and sends what is
here to it, whatever branch the place is on. Setup sends the copy's
first commit the same way, so a new repository on GitHub starts from
`main`. Where a place may send only to its own branch, what was saved
there waits on that branch, safe, every other place brings it in from
there, and it joins the main branch when a place that may write there
next looks. The checkup watches for it.

All of that is for a copy that is the whole of its repository. Setup
refuses a folder that is inside a larger one: that repository is not the
copy's, it may be shared with other people, and its branches are not the
copy's to bring together. In a copy that was kept that way from before,
the script stands aside and sends nothing.

When two places have each saved something, the script merges them in a
commit of its own and never rewrites history. When both changed the very
same thing:

| What was changed in both places | What happens |
|---|---|
| A log (`.jsonl`) | Every line from both is kept. |
| A record | One version stays as the record. The other is kept at its end, under "Two versions", until the person says which is right. They are told in one sentence. |
| Something one place removed and the other changed | It stays removed. Forgetting wins. |
| Something one place renamed, or whose folder it renamed | Nothing is removed for that. A record each place renamed its own way is kept under both names, and a record added to a folder the other place renamed is kept in the folder's new place. |
| A published skill, a first page, a list of skills, `settings.md` | The version on the copy's main branch is taken. |

If the remote cannot be reached, work goes on from what is here, the
person is told once, and it is sent the next time.

A copy that was set up on one machine and is later given a remote is
looked at again before anything is sent there, as at setup. The
`privacy` setting then records what was found.

## Where the records are kept

A copy is a git repository, and its records go only where git sends
them. Centered is made and tested with a copy kept in a **private
repository on GitHub**, either way it is had. GitHub can say that the
repository is private (`checked`), the copy's history is safe if a
computer is lost, and the copy can be used from more than one place.

Anywhere else is **not something we take into account as Centered
changes, so it may stop working at any point**:

| Where | What happens |
|---|---|
| On one computer only, with no remote | A copy of the template can be set up there (`local`). Beside the plugin, setup asks for a private repository first. The copy is lost with that computer, and can be used from nowhere else. |
| A drive the person owns, such as a USB drive or a home server, or a private repository with another host | Setup goes ahead once the person has said, in so many words, that it is private and secure (`attested`). |

Setup says so once, when such a place is chosen, or when a copy is kept
somewhere new, and offers to keep the copy on GitHub instead. Where it
is kept stays the person's choice, and they are not asked about it
again.

**Never in a sync folder.** A folder that iCloud Drive, Dropbox,
OneDrive or Google Drive keeps in step is no place for a copy. Such a
service copies each file on its own, so when two places change the copy
before it has caught up, git's own files in it can end up mixed, and the
repository broken. And a folder there is easily shared, or linked to,
in ways that Centered cannot see or check. Keep the copy in a folder of
its own outside them, and let git carry it between places, through its
remote.

## Moving to the plugin

A copy of the template can move, once, to the shape beside a plugin,
when the person asks for it. The assistant runs `skill_sync.py
to-plugin`, from the `skill-updates` skill in the plugin. It takes out
of the copy everything that is Centered's: its skills, `AGENTS.md` and
`CLAUDE.md`, the lists in `catalogs/`, and the pages and scripts the
copy began with. A skill or page that was changed by hand is written to
`set-aside/` first, as an update would. Everything of the person's stays
as it is: `records/`, `outbox/`, `reports/`, `set-aside/`, their own
skills, and any file they changed or added. `manifest.json`
then names the plugin, as [the manifest page](catalog-and-manifest.md#where-a-plugin-carries-the-published-skills)
describes, and `settings.md` says where updates come from in place of
the choice. The move is one commit, and the history keeps everything as
it was.

It goes ahead only where records beside the plugin are kept: a private
repository on GitHub, or, though it is not recommended, another place the
person has said is private and secure. A copy on one computer only is
given a private repository on GitHub first. The move also waits while
anything is not committed, while the place the copy is kept cannot be
reached, and while the plugin the app has is a major version behind a
skill the copy uses.

From then on, the copy works wherever the plugin is installed. A copy
used from more than one place brings the move in at each place with its
next pull, so the plugin is wanted in each app the person uses.

## Where a plugin carries the skills

Where the assistant's app installs Centered as a plugin, the copy holds
only the person's own files. The app lists the plugin's core and method
skills: the plugin's entry in
[`.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json)
names them, and `scripts/build_catalog.py` writes that list from the
catalog. Its interest skills come with it too, and each joins the
person's list in `manifest.json` the first time it is wanted, so the
app's list stays short. An app that takes the plugin in the portable
Agent Plugins format reads every folder under `skills/`, so it lists
them all. The plugin brings two hooks, in the format
Claude's apps read and in the portable Agent Plugins format:

- **As a conversation starts**, in the person's copy, or in a folder that
  holds only repositories and has it among them, the first hook
  brings the copy up to date, points the assistant to `AGENTS.md`, in
  the plugin, and names the skills in use that the app does not list:
  the person's own, with the skill each stands in for or adds to, and
  the interest skills on their list. Where the person is trying
  Centered, it points there too. In a copy of the template, it says
  that the copy's own skills are the ones in use, even where the app
  offers the plugin's as well, and where to read about moving, should
  the person ask. In an empty folder it says only that setup is there
  if they want it, and anywhere else it says nothing.
- **Before each command the assistant runs** in a copy, the privacy guard
  refuses four things, even when the person asks: making a repository
  public, or making one that is public from the start, as every fork of
  Centered is; sending the copy to Centered's own repository; putting
  anything in a gist; and switching off the copy's protections. That last is a
  commit without its settings check, another place for its git hooks, a
  change to its commit check, or a change to `AGENTS.md`, `CLAUDE.md`, a
  published skill or the plugin's own files. It holds back one thing
  more: a plain commit in a repository the person keeps their writing in,
  which goes instead through the check that keeps their records out of it.
  The guard reads only the plain shapes of those commands, so it backs up
  the skills and never stands in for them.

`scripts/check_hooks.py` tries both in made-up folders with every change.

## What a personal copy is not

- **Not a fork.** A fork of a public repository is public. Beside the
  plugin, setup makes a private repository; a copy of the template is
  made on GitHub with "Use this template", set to Private.
- **Not public.** Everything in `records/` is private. Setup will not write
  records anywhere it cannot establish as private.
- **Not in a sync folder.** See
  [Where the records are kept](#where-the-records-are-kept).
- **Not a place to edit published skills.** Beside the plugin, they are
  not in the copy at all. In a copy of the template, published skills,
  of every kind but `user`, are read-only and change only by update.
  Setup and every update take write permission away from their files, so
  that a slip cannot change one. If a change is forced into one anyway, the next update keeps what
  was changed in `set-aside/`, puts the skill back as published, and the
  person is asked what they wanted and offered a skill of their own that
  does it. A personal variation is a user skill: a small one that adds
  to the original, or the person's own copy of the whole of it. See
  [A person's own copy of a published skill](skills.md#a-persons-own-copy-of-a-published-skill).

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
