# What a personal copy holds

A personal copy of Centered is a private git repository that belongs to one
person. It becomes theirs when the `centered-setup` skill has run, and it
has one of two shapes:

- **A copy of the template.** It starts as a copy of
  `four-corner-circle/centered`, holds Centered's skills itself and keeps
  them up to date itself. Any assistant that can read its files can use
  it.
- **A copy beside a plugin.** Where the assistant's app installs Centered
  as a plugin, the plugin carries Centered's skills and the app brings
  their updates. The copy holds only what is the person's: `records/`,
  `settings.md`, `manifest.json`, any skills of their own, and the folders
  that skills write for them. See
  [Where a plugin carries the skills](#where-a-plugin-carries-the-skills).

A copy of the template can [move to the plugin](#moving-to-the-plugin)
later, once. The table is of a copy of the template; beside a plugin, the
rows that say so do not apply.

| Path | What it is | Who changes it |
|---|---|---|
| `AGENTS.md`, `CLAUDE.md` | What an assistant reads at the start of a conversation: whether the copy is set up, and how to find the skills. `CLAUDE.md` only points to `AGENTS.md`. Not in a copy beside a plugin: the plugin's are read. | Updates only, like a published skill. They are read-only in the copy. |
| `INSTALL.md` | Retired. Setup is in `centered-setup`, and the person's half is the front page of Centered. A copy set up before may still have it: the checkup removes it. | The checkup, once. |
| `AGENTS-user.md` | Retired. A copy set up before may still have it: the checkup moves each line to a preference beside the skill it is about (`plain-text-records-user-pref` for how the person wants to be worked with in general), and removes it. | The checkup, once. |
| `manifest.json` | The skills installed in this copy, and the pages that come with it. Its presence marks a copy that has been set up. A copy that loses it gets it back from its history, at setup. See [The catalog and the manifest](catalog-and-manifest.md). | Setup, and the skills that add, update and remove skills. |
| `settings.md` | The person's choices. | Setup, and the person, by asking. |
| `catalogs/` | `centered.json`, the latest list of published skills this copy has seen. It is how a copy can tell what has been published since. Not beside a plugin: the plugin's own list serves. | The `skill-updates` skill. |
| `catalogs/native.json` | A note of what the assistant's own platform offers: its built-in skills, connectors, plug-ins and tools. It is how Centered avoids building what is already there. It never leaves the copy. | The `native-skill-discovery` skill. |
| `skills/` | The skills themselves: every published skill from the start, those published since as updates bring them, and the person's own user skills. Every skill but a user skill is read-only. Beside a plugin, only the person's own. | Updates, and the person's own user skills. |
| `records/` | Everything the person has told Centered. Before setup, git leaves it out, and while the person is trying Centered it holds the invented samples; setup clears them, and from then on git keeps it. | The person, by talking. |
| `set-aside/` | Present only if a published skill, or one of the pages that come with the copy, was changed by hand: one plain file for each such change, showing what was changed, kept when the skill or page was put back as published. A file leaves once the change has become a skill or a standing instruction of the person's own, or they say it does not matter. | The `skill-updates` skill. |
| `outbox/` | Present only while something is queued for the people who make Centered: a fault in a skill, an idea, a comment, or a change the person made to a published skill. One plain file for each, holding exactly what will be posted and nothing from their records. A file is here only once the person has seen it and said yes, and leaves when it is posted. Drafts are in `reports/drafts/`, what went is in `reports/sent/` with where it is, and what they decided against is in `reports/not-sent/`. [`issues.md`](issues.md) has the whole path. | The `outbox` skill, and `skill-updates` for an offered change. |
| `reports/updates/` | Present only for a person who has offered something to Centered, between a scheduled checkup and the next conversation: what the updates changed and what became of their offers, told once and then removed. | The `system-checkup` and `skill-updates` skills. |
| `reports/improvement/` | Improvement reports, if the person agreed to send them: one plain file for each, holding exactly what was or would be sent. [`usage-report.md`](usage-report.md) shows an invented one. | The `improvement-reports` skill. |

The published repositories have none of `manifest.json`, `settings.md`,
`catalogs/` or `reports/`.

The person has a record of their own in `records/personhood/people/`,
like everyone they know, found by `to_me: [myself]`. It holds the lasting
facts they have given about themself, such as their date of birth and
height, kept once so that any interest can read them. It starts when the
first such fact comes up. No copy comes with one. A copy from before this
kept them in `about-me.md`, and its next checkup moves them across.

## Names

Setup asks for four names, and each can be changed later by saying so.

| Name | Kept in | When none is given |
|---|---|---|
| What the person calls the system | `system_name` in `settings.md` | Centered |
| The person's full name | `full_name` in `settings.md` | No name is used |
| What the person is called | `called` in `settings.md` | No name is used |
| What the person calls the agent | `assistant_name` in `settings.md` | EF |

The settings page is the only place these are kept. A copy set up
before that kept them in `about-me.md` and the word list, and its next
update moves them across. The person's own record in people carries the
full name too, kept in step with the settings page, which wins.

A person may name the repository itself what they want the system called;
setup then offers that name and does not ask from scratch. Whatever the
system is called, nothing in the copy is renamed: the folders, files and
skills keep their names, and the person's name for the system is used
only in conversation.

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
## Shall skills keep themselves up to date?

Skills are the small sets of instructions Centered works from. They get
better over time, and new ones are published.

- on: improvements and new skills arrive by themselves, quietly
- off: this copy stays exactly as it is until you say otherwise

updates: on
```

What the page says is always honoured. A list is written with commas
between its parts.

| Setting | Values | Meaning |
|---|---|---|
| `updates` | `on`, `off` | Whether newer versions of skills, and skills published since the copy was made, may arrive. `off` freezes the copy as it is. Not written where a plugin carries the skills: the app brings their updates, and the page says so in place of this choice. |
| `telemetry` | `on`, `off` | Whether improvement reports may be made for the people who make Centered: which skills were used, what checkups put right, and what changed in the platform. Nothing from the records is in one. It is `off` unless the person turns it on. |
| `time_zone` | A time zone's name, such as `Europe/London` | Optional. Where the person's days are, so dates and times come out right on a machine whose clock is set to another zone, such as a cloud session. Centered keeps it without asking once it is plain, and it follows them when they move or travel. Empty: the machine's own clock. |
| `privacy` | `local`, `checked`, `attested` | Not a choice. How it was established that the copy is private: it has no remote, GitHub reports it private, or the person has said so. Centered writes it, and looks again whenever where the copy is kept changes. |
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
copy's remote. Two rules keep them in step, and both are the
assistant's to follow, never the person's:

- **Pull first.** Every conversation starts by bringing in what other
  places have saved, before anything is read.
- **Push after every commit.** Nothing is left where only one place can
  see it. The person is never asked whether to commit or to push.

One script does both: `scripts/sync_copy.py`, in the `plain-text-records`
skill.
When two places have each saved something, it merges them in a commit of
its own and never rewrites history. When both changed the very same
thing:

| What was changed in both places | What happens |
|---|---|
| A log (`.jsonl`) | Every line from both is kept. |
| A record | One version stays as the record. The other is kept at its end, under "Two versions", until the person says which is right. They are told in one sentence. |
| Something one place removed | It stays removed. Forgetting wins. |
| A published skill, a first page, a list of skills, `settings.md` | The version already at the remote is taken. |

If the remote cannot be reached, work goes on from what is here, the
person is told once, and it is sent the next time.

A copy that was set up on one machine and is later given a remote is
looked at again before anything is sent there, as at setup. The
`privacy` setting then records what was found.

## Where the records are kept

A copy is a git repository, and its records go only where git sends
them. It can be kept in three places:

| Where | A copy of the template | A copy beside a plugin | How Centered knows it is private |
|---|---|---|---|
| On one computer only, with no remote | Yes | No: beside a plugin, records start in a private repository | There is nowhere else for them to go (`local`) |
| A private repository on GitHub | Yes | Yes | GitHub says so (`checked`) |
| A drive the person owns, such as a USB drive or a home server, or a private repository somewhere other than GitHub | Yes | Yes | The person says it is private and secure (`attested`) |

A copy on one computer only is lost with that computer, and can be used
from nowhere else. One that is kept somewhere private as well can be
used from more than one place, as above, and its history is safe if a
computer is not.

**Not in a sync folder.** A folder that iCloud Drive, Dropbox, OneDrive
or Google Drive keeps in step is no place for a copy. Such a service
copies each file on its own, so when two places change the copy before
it has caught up, git's own files in it can end up mixed, and the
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
as it is: `records/`, `outbox/`, `reports/`, `set-aside/`, `settings.md`,
their own skills, and any file they changed or added. `manifest.json`
then names the plugin, as [the manifest page](catalog-and-manifest.md#where-a-plugin-carries-the-published-skills)
describes, and `settings.md` says where updates come from in place of
the choice. The move is one commit, and the history keeps everything as
it was.

It goes ahead only where records beside a plugin are kept: a private
repository, or a place the person has said is private and secure. A
copy on one computer only is given a private repository first. The move
also waits while anything is not committed, and while the plugin the app
has is a major version behind a skill the copy uses.

From then on, the copy works wherever the plugin is installed. A copy
used from more than one place brings the move in at each place with its
next pull, so the plugin is wanted in each app the person uses.

## Where a plugin carries the skills

Where the assistant's app installs Centered as a plugin, the copy holds
only the person's own files. The app lists the plugin's core and method
skills. Its interest skills come with it too, and each joins the
person's list in `manifest.json` the first time it is wanted, so the
app's list stays short. The plugin brings two hooks, in the format
Claude's apps read and in the portable Agent Plugins format:

- **As a conversation starts**, in the person's copy, the first hook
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
  published skill or the plugin's own files. The guard reads only the
  plain shapes of those commands, so it backs up the skills and never
  stands in for them.

`scripts/check_hooks.py` tries both in made-up folders with every change.

## What a personal copy is not

- **Not a fork.** A fork of a public repository is public. Make a copy
  instead: on GitHub, "Use this template", set to Private.
- **Not public.** Everything in `records/` is private. Setup will not write
  records anywhere it cannot establish as private.
- **Not in a sync folder.** See
  [Where the records are kept](#where-the-records-are-kept).
- **Not a place to edit published skills.** Published skills, of every
  kind but `user`, are read-only and change only by update. Setup and
  every update take write permission away from their files, so that a slip
  cannot change one. If a change is forced into one anyway, the next update keeps what
  was changed in `set-aside/`, puts the skill back as published, and the
  person is asked what they wanted and offered a skill of their own that
  does it. A personal variation is a user skill: a small one that adds
  to the original, or the person's own copy of the whole of it. See
  [A person's own copy of a published skill](skills.md#a-persons-own-copy-of-a-published-skill).

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
