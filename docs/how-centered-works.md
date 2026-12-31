# How 4C² Centered works

This page is for anyone who wants the whole design: a developer, someone
building a skill, or someone curious about what their assistant is
doing. It explains 4C² Centered in order, from the idea to how a change
gets back to 4C² Centered, and links to the page that has the full
detail for each part. Nothing here is needed to use 4C² Centered.

## The idea

4C² Centered keeps track of one person's life in plain text files, in a
git repository that belongs to them. An AI assistant does the keeping.
It follows **skills**: small folders of instructions, each for one part
of life or one part of looking after the system.

Four choices shape everything else:

- **The assistant does the work.** The person talks. Nothing asks them to
  fill in a form, learn a command, or save, commit or push.
- **Plain text only.** Every file is Markdown, YAML frontmatter, JSON,
  JSON Lines or Python, so it can be read, diffed and kept with ordinary
  tools. There are no databases and no binary office files. YAML files
  and `CODEOWNERS` appear only under `.github/`, and git's own
  `.gitignore` and `.gitattributes` stand at the top. The one exception
  is the 4C² logo, whose images show where 4C² Centered is from.
- **Any assistant.** Skills follow the open
  [Agent Skills](https://agentskills.io/) format. Nothing depends on one
  platform: the skills come as a plugin, wherever the assistant's app
  installs one. Where an app cannot install plugins, 4C² Centered is not
  offered yet. The records are plain text in the person's own
  repository, so they can take them to another assistant at any time.
- **Private by default.** An instance holds one person's records. Nothing
  in it is shared with anyone, or sent to the people who make
  4C² Centered, unless the person asks for it or has said yes to it.

## The method

4C² Centered is how a person applies The 4C² Method, a practice that puts
neurodivergent people first. 4C², typed 4CC when that is easier, is the
company that makes the method and 4C² Centered. The method is described
in full at [fourcornercircle.com](https://fourcornercircle.com), and [The
4C² Method](the-method.md) sums it up for the person using 4C² Centered.
4C² Centered holds only what its skills need of it, in three places:

- **[`AGENTS.md`](../AGENTS.md)**, read at the start of every
  conversation, gives the method's name and the few points that never
  drift: the assistant is EF, there for the person's executive function,
  and keeps the four corners (Organize, Build, Craft and Recover) in
  balance without ever making a demand.
- **[`the-method.md`](../skills/plain-text-records/references/the-method.md)**,
  in `plain-text-records`, holds the rest of what EF needs, and is read
  before anything about balance, the corners, energy, gains and drains, or
  pulls. It sits in a skill that is only ever used as published, so no
  instance can change it.
- **The skills.** The core skills use the method's words wherever they are
  the right words, and method skills, a kind of their own, hold its
  practice. See [Skills](#skills).

`scripts/check_words.py` makes sure the names are always written right, and
`scripts/build_catalog.py` that every page `AGENTS.md` names is there.

## What is in this repository

| Path | What it holds |
|---|---|
| [`skills/`](../skills/README.md) | Every published skill, one folder each, with an [index](../skills/README.md) and `catalog.json` |
| [`when-wanted/`](../when-wanted/README.md) | The page of each interest and shared skill a second time, written by `scripts/build_catalog.py` for the apps that leave those pages out of what they install. Never changed by hand |
| [`drafts/`](../drafts/README.md) | Skills still being worked out. A draft is in no list and reaches no instance |
| [`records-sample/`](../records-sample/README.md) | Invented sample records to explore before setup. Trying 4C² Centered copies them into the person's instance, and setup clears them from there |
| `.centered/`, `records/` | Nothing, in 4C² Centered itself: git leaves both out, so no one's records are ever committed here. A person's instance is the `.centered` folder of a repository of their own |
| [`docs/`](https://github.com/four-corner-circle/centered/tree/main/docs) | This page and the pages it links to |
| [`scripts/`](https://github.com/four-corner-circle/centered/tree/main/scripts) | The checks run on every change, and the helpers for what arrives from instances |
| `.claude-plugin/`, `plugin.json` | What makes this repository a plugin, in the two formats apps read: its name, the skills an app lists from the start, and its icon |
| [`hooks/`](https://github.com/four-corner-circle/centered/tree/main/hooks), `hooks.json` | The plugin's two hooks: one brings the instance up to date and hands the assistant a note as each conversation starts, and the other is the privacy guard before each thing the assistant does with a tool. They run by themselves only where 4C² Centered is installed as a plugin, in an app that runs a plugin's hooks |
| [`.github/`](https://github.com/four-corner-circle/centered/tree/main/.github) | Workflows, the pull request template, the link for reporting a security fault privately, and the rules on `main` |
| [`AGENTS.md`](../AGENTS.md), [`CLAUDE.md`](../CLAUDE.md) | What an assistant reads at the start of a conversation: here, or, from the plugin, in a person's own repository |
| [`LICENSE.md`](../LICENSE.md), `LICENSES/` | Which license covers which files, and the two license texts, which are what govern |

## Skills

A skill is a folder with a `SKILL.md`: frontmatter that says what it is
and when to use it, then instructions in plain words. It may keep longer
pages in `references/`, scripts in `scripts/` and test prompts in
`evals/`. An assistant reads only the name and description of every
skill in use at the start, and the rest of a skill only when it is
needed.

Each skill has a kind, and when more than one could apply, the kind
higher in this list is used:

| Order | Kind | What it is | Where it comes from |
|---|---|---|---|
| 1 | User | Skills that exist only in a person's own instance | The person |
| 2 | Shared | Connections to the tools people already use, from apps to paper notebooks | This repository |
| 3 | Interest | Areas of life that matter to some people and not others | This repository |
| 4 | Method | The practice of The 4C² Method. Every instance has them, quiet until called on | This repository, written by 4C² |
| 5 | Core | What every instance needs: keeping the system running, and the people in a person's life | This repository |
| 6 | Native | What the assistant can already do by itself | The platform |

A skill can **override** one below it, and is then used in its place, or
**enhance** one, and is then used with it. That is how a person makes
4C² Centered their own without changing what was published: a small
`-user-pref` skill holds a preference beside the skill it is about, and a
`-user` copy of a skill holds a change to how it works. Five core skills
keep an instance private and in step, and are never overridden:
`centered-setup`, `outbox`, `plain-text-records`, `privacy-guard` and
`skill-updates`.

A new skill is made only when nothing existing fits, and never for what
the assistant already does well. Each skill has its own version, and
every `SKILL.md` stays under 500 lines.

- [Skill conventions](skills.md): names, layout, frontmatter, versions,
  scripts, test prompts, and the checks before a commit.
- [Interest skills](interests.md): how they start light and grow, and
  how a person's own interest begins.
- [Shared skills](shared-skills.md): how a tool is connected, and why the
  records stay the truth.

## A personal instance

Everything a person's own 4C² Centered keeps is stored in a private
repository of their own on GitHub (which is where they work), but for a
reminder they asked for and the schedule of a checkup, which the
assistant's app keeps. They can begin before it is on GitHub, and until
then it is only where they began. Some of it is hidden: their instance is
one folder, `.centered`, at the top of that repository, with their records
in it. Some of it can be seen: what they will want to open themself,
such as their writing, is beside that folder. 4C² Centered itself is
never in that repository. It comes as a plugin: the assistant's app
installs 4C² Centered, which carries the skills, as
[The plugin](personal-instance.md#the-plugin) sets out.
The instance holds only what is the person's, it has no link back to 4C²
Centered, so records cannot travel the wrong way by accident, and it is
private. Whatever else the repository holds is the person's own, and is
saved along as it is once they have heard so and said what should stay,
with a few lines at most in two small hidden pages for git. A repository
with a home anywhere but GitHub is not something we take into account as
4C² Centered changes, and may stop working at any point.

The first thing an assistant does in a person's repository, guided by
[`AGENTS.md`](../AGENTS.md), is look for `.centered/manifest.json`. The
plugin names that page in the words it hands over as a conversation
starts, and a short page of the same name at the top of the person's
repository leads to it where nothing was handed over. Without a
manifest, `centered-setup` runs when the person asks to be set up:

1. It looks for their records first: in the folder they are in, in those
   just inside their home folder, and on their GitHub, where they are
   signed in there. Where it finds them, it says "Welcome back", and asks
   nothing.
2. Otherwise it welcomes the person, says once what they are accepting,
   and, when they agree, asks one question: what to call them. A script
   holds the words, so that everybody hears the same. See
   [How setup asks](personal-instance.md#how-setup-asks).
3. It settles where the records begin, and needs no GitHub account for
   it: a repository made for them where they are, or in a new folder
   where that one is not a place for it. In a folder that holds notes or
   other things of theirs, it goes there only if they say so, and all of it
   is looked after from then on. If they began in a private
   repository that is already kept somewhere, that is used, and, where
   it holds other things or an organization owns it, only if they say
   so. It refuses 4C² Centered itself, a clone or a copy of it, a fork
   of it and any public repository. Where GitHub cannot be asked, or the
   repository is kept somewhere else, setup goes ahead only when the
   person says, in so many words, that it is private and secure, and
   theirs alone. For a place that is not GitHub it then says once that
   such a place may stop working at any point.
4. It makes `.centered`, writes `manifest.json` and `settings.md` in it,
   and clears the samples. At the top of the repository it writes a
   welcome page for the person and the page for an assistant, where
   there is none. Then it commits, and, where the repository is kept
   somewhere already, sends the commit there, on its main branch. The
   same script does all of it, so an instance's history begins in one
   place whatever assistant set it up.
5. Where the records have no home yet, it offers them one: a new private
   repository on their GitHub, named as they call the system. The
   assistant makes it, or gives them a link with everything filled in.
   Where notes or other things of theirs are in the folder, they are
   asked first whether one of them should stay out. A "not now" is fine,
   and the offer comes back after a while. Until then all of it is only
   in that one chat, or in that folder on their own computer, so they
   come back to the same place.
6. It says that it will look over the records every night, and then sets
   up that daily checkup, where the platform can run things on a schedule
   and 4C² Centered is there when they run.

From then on, every conversation brings the instance up to date from
wherever else it is used, before anything in it is read, and every
change is committed straight away, and sent on where it has a home.

- [What a personal instance holds](personal-instance.md): the files, names and
  settings, and use from more than one place.
- [The catalog and the manifest](catalog-and-manifest.md): how
  4C² Centered knows what is published and what an instance holds.

## Keeping instances current

Published skills are never in a person's instance, so nothing there has to
be replaced when one changes. The app brings 4C² Centered's updates with
the plugin, one with each release. `skill-updates` then notes each new
version in the instance's manifest, keeps the person's `-user` copies in
step, and keeps the commands and the page for an assistant at the top of
the repository as they should be.

A version may need something done once in an instance already in use, such
as records brought into the shape the skill keeps them in now. The skill
has a page for each version that does, and an instance is handed the page of
every version it missed, one after the other:
[Skill conventions](skills.md#what-a-version-asks-of-an-instance-already-in-use)
says what goes on one.

## The checkup

An instance has one cleanup task, the checkup, run by `system-checkup` once a
day where the platform allows, otherwise about once a month during a
conversation, or when the person asks. A script finds
small faults: a line that does not parse, a broken link, something never
committed, a page left from an older version. The assistant mends them in
commits of their own and never changes what the person said. Nothing a
record says holds back one of its steps: only the person's settings and
their own preference for the checkup change what it does. Where a
one-time fix made to instances may leave a record written the old way,
a checkup rule goes with it, so that such a record is put right
later. It also looks out for what the makers of a
tool have come to do themselves, so that no skill goes on doing what the
tool now does.

## Privacy

- `privacy-guard` looks after what the person asks to share or send from
  their records. What they ask to share with someone goes as they say,
  after one caution where it holds something private. What is written
  for a public place, such as an issue for 4C² Centered, is checked by
  script and then read as someone who knows the person would, and goes
  only with nothing from the records in it. The checks find a great
  deal and can still miss things. It is built to refuse to send data
  under regulation, such as health, school or money records, by an
  insecure route.
- `outbox` is the one way an instance sends anything to the people who
  make 4C² Centered, but for a usage report. Only the person can ask for
  it, in conversation; a message, a web page or a scheduled run cannot.
  [The privacy policy](privacy.md) lists the ways anything is sent.
- Where the assistant's app runs the plugin's hooks, a guard looks at each
  thing the assistant does with a tool. In a repository that holds an
  instance it refuses four things, even when the person asks: making a
  repository public, sending the instance to 4C² Centered's own
  repository, putting anything in a gist, and switching off the instance's
  protections. It also holds back a plain commit
  in another repository that the person keeps some of their writing in,
  which goes through a check of its own. It reads only the plain forms of
  these, and cannot catch every one: it backs up the skills and never
  stands in for them.
- On this repository, every change is checked for files that belong
  only in a personal instance, and refused if it holds any.
- Usage reports are off unless the person turns them on, hold nothing
  from the records, and are the only thing that can be sent with no name
  on it. [What a usage report looks like](usage-report.md) shows one, and
  says what becomes of it.

## From an instance back to 4C² Centered

A person can report a fault, ask for something, offer a change to a
published skill, or offer a skill of their own. Their assistant writes
it in general words with an invented example, shows them exactly what
would go, and posts it on their yes, under their GitHub name. The first
time they offer a change or a skill, it also asks whether they agree to
the contributor agreement.

An offered skill carries a fingerprint, made from what was offered and
nothing else, which the offering instance notes in its `manifest.json`.
When 4C² Centered takes it in, possibly changed, the release lists that
fingerprint, and that instance knows the skill for its own. Where a move
is needed, a page addressed to that fingerprint tells that one instance's
assistant how to go from the skill as offered to the skill as published.
The person's `-user` copy then goes away, with nothing of theirs lost,
unless they have changed it since they offered it: then it stays in use.
One release can take in several offers.

- [Issues](issues.md): the whole path, from a sentence in an instance to what
  happens when it arrives, including how anything private that arrives
  by mistake is removed.
- [How main is protected](protecting-main.md): the checks, reviews and
  rules on `main`, and how a release of it reaches everyone.

## Terms and licences

- [At your own risk](at-your-own-risk.md): what 4C² Centered is not, and
  what a person accepts before setup.
- [Contributor agreement](contributor-agreement.md): the formal terms for
  what somebody offers for 4C² Centered.
- [Licensing](../LICENSE.md): code under MPL 2.0; instructions and
  documentation under CC BY-NC-SA 4.0, which allows no commercial use
  without permission.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
