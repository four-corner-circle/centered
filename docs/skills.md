# Skill conventions

Every skill in 4C² Centered follows these conventions, whoever writes it and
whatever kind it is.

## The standard

A 4C² Centered skill is a valid
[Agent Skill](https://agentskills.io/specification). Where this page and the
Agent Skills specification disagree, the specification wins and this page gets
fixed.

Skills are written and tested with the process in Anthropic's
[skill-creator](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/skill-creator/skills/skill-creator):
draft the skill, run realistic test prompts with and without it, review the
results, and revise.

Both the specification and skill-creator change over time. Every change
to 4C² Centered is checked with the reference validator, at the version
`.github/workflows/checks.yml` names. Raising that version, and reading
skill-creator again, is done by hand.

## When a skill should exist

Add a skill only when nothing existing does the job. Before writing one,
check:

1. **Does the assistant already do this well without any skill?** Test it. If
   the result is as good without the skill, the skill is not needed.
2. **Does a native skill already cover it?** 4C² Centered does not duplicate
   what a platform provides. A small skill that teaches a native skill how to
   work with 4C² Centered is better than a replacement.
3. **Would this fit better inside an existing skill, or as a later step that
   an existing skill leads to?** Prefer several focused skills that are
   brought in as needed over one skill that tries to hold everything.
4. **Do existing skills already do it between them?** Skills here follow
   the idea behind the Unix command line: each does one thing well, they
   are made to work together, and plain text is what passes between
   them. The records are that plain text. Two small skills used together
   are better than a third that repeats them.

### As little as possible

A skill does as little as it can: one thing, done well. What a tool
already does is left to the tool, and used to the full. A skill that
works with a tool is only the thin piece between the two, and repeats
nothing the tool does or its documentation says.

- **Look before you write, and again before you change it.** Read the
  tool's documentation as it is today, and see what its makers offer: a
  skill, a connector, a plugin, a setting. Where one of those does the
  job, use it. Never build it again, and never copy its instructions.
- **Rest only on what the tool's own makers make.** Something built on a
  tool by somebody else may be good, and a person may well use it, but it
  can go quiet while the tool moves on. No skill here stops working when
  that happens.
- **Keep looking.** Tools change by the month: what was worth building in
  October may come with the tool by December. The checkup that runs by
  itself looks out for it, as `native-skill-discovery` describes. When a
  tool takes over part of what a skill does, the skill is cut down to the
  rest, and one with nothing left is taken out.

Skills are original work. A skill found elsewhere is not added until someone
in the 4C² organization has reviewed its license and its
contents.

## Folder layout

One folder per skill, directly inside `skills/`:

```
skills/
└── skill-name/
    ├── SKILL.md        Required. Metadata and instructions.
    ├── references/     Optional. Detail the assistant reads when needed.
    ├── scripts/        Optional. Python the assistant can run.
    ├── assets/         Optional. Templates and other files used in output.
    └── evals/          Optional. Test prompts for the skill.
```

All kinds of skill sit side by side in `skills/`. A skill's kind is recorded
in its metadata, not in its path.

### Drafts

A skill that is still being worked out may be kept in a `drafts/` folder
beside `skills/`, laid out the same way. A draft:

- is not in the catalog, so it cannot join a person's list;
- has a version below `0.1.0` and says in its first lines that it is a
  draft;
- says what is settled and what is still open;
- moves into `skills/` at `0.1.0` once it is finished and tested.

## Plain text only

Every file is plain text that standard tools can read and git can diff:

- Markdown (`.md`), with YAML frontmatter where needed
- JSON (`.json`) and JSON Lines (`.jsonl`)
- Python (`.py`)
- YAML (`.yml`) and the owners list (`CODEOWNERS`), only for the settings
  GitHub reads from `.github/`, and never in a skill or a record
- git's own `.gitignore`, for what is never committed, and
  `.gitattributes`, for how lines end

No binary files: no databases, spreadsheets, word-processor documents,
images or archives. The one exception is the 4C² logo, so that
4C² Centered's pages and its plugin show where it is from: its images in
`docs/images/` and the plugin's icon, `.claude-plugin/icon.png`. A skill or
a record never holds an image. `scripts/check_files.py` checks every file
git keeps.

## Say "the person", never "user"

4C² Centered supports a person. Every page, skill and script message
says "the person", or speaks to them as "you". Nobody is called a
"user".

The one place the word belongs is the kind of skill that is a person's
own: a user skill, `centered-type: user`, a name ending in `-user`, and
`AGENTS-user.md`, the retired page of standing instructions. `scripts/check_words.py` checks every change for any
other use.

## The assistant is EF

The assistant starts out as EF, there to support the person's executive
function, and keeps that name until the person gives it another. So a
commit in a personal instance ends `<their name>, assisted by EF` until
then, never "assisted by the assistant", and no example or eval writes
that: an example on a skill's page ends `assisted by <your name>` or
`assisted by EF`, and a test says EF unless its made-up person gave
another name. `scripts/check_words.py` checks every change for the form
that is never written.

## What things are called

| Name | What it is |
|---|---|
| **4C²** | The company that makes the method and the tools. Said "four-see-squared", typed 4CC when that is easier |
| **The 4C² Method** | The method. Its "The" has a capital T wherever it stands |
| **4C² System** | The support a person builds for their practice of the method |
| **4C² Centered** | What is in this repository: the reference implementation of a 4C² System, running on an AI platform's chat tool |
| **4C² Centered for Obsidian** | The community plugin for Obsidian. Inside Obsidian it is called Centered |

**The name stands in full wherever people read it,** every time and not
only the first: on a page, in what setup says, in the form for a change,
and in the `description` of a skill, which an app shows. "Centered" by
itself is the usual name of a person's own system, once it is set up: "My
name is EF and this system is called Centered." What a skill says to the
assistant alone, and what is inside a program, may say it too. The
heading of our websites has the logo between "4C²" and the rest.

These have capitals too: the First Circle and the Last Circle, the
Headline, the Gain and the Drain of a day, and the four corners,
Organize, Build, Craft and Recover. Any other circle, gain or drain is
written small.

The company's name in full stands only where 4C² would not work: in the
domain name, in a name that a computer reads, such as
`four-corner-circle`, and in the notice at the top of a program. Each
legal text gives it once as well, to say who 4C² is.
`scripts/check_words.py` checks every change for these names.

## A person's own 4C² Centered is an instance

A person's own 4C² Centered is called their instance, on every page, in
what every script says and in the names of things: `setup_instance.py`,
`sync_instance.py`, the label `from-an-instance`. A copy is something
else: a clone, or a person's changed copy of a published skill.
`scripts/check_words.py` checks every change for the names that went.
A few older names stayed in the scripts, such as `--copy`, the switch
that says where an instance is, and `copy`, the key under which some of
them print its folder.

## What is known is in the records

A skill goes by the person's records. It never has the assistant look in
the platform's own memory of the person, or in past chats: those are
between the person and the platform, and a directory of plugins can
refuse a plugin that reads them. What the platform shows the assistant by
itself is at most a lead, as [`AGENTS.md`](../AGENTS.md) says.
`scripts/check_words.py` checks every change for it.

## Names

A skill's name:

- uses lowercase letters, numbers and hyphens only, up to 64 characters, and
  is the same as its folder name;
- is unique across every kind of skill;
- says what the skill is for, in plain words, and is specific enough not to
  be mistaken for a native skill.

A published skill that overrides or enhances another does not have to
share its name. Where it otherwise would, add its own kind to the end:
`-shared`, `-interest` or `-method`.

A skill of a person's own always ends in `-user`, or in `-user-pref`
when it holds their preferences, so that it is seen at a glance to be
theirs and can never clash with a skill published later. No
published skill has a name that ends in `-user` or `-user-pref`. The name
also says which of three things it is:

| Name | What it is |
|---|---|
| `tasks-user` | Their changed copy of the published skill `tasks`, used in its place. See [A person's own copy of a published skill](#a-persons-own-copy-of-a-published-skill). |
| `tasks-user-pref` | Their preferences for `tasks`: a small skill that enhances it. |
| `sourdough-bakes-user-pref` | Their preferences for a skill of their own, `sourdough-bakes-user`: which of its options they use. The skill itself stays the same for everyone. |
| `sourdough-bakes-user` | A skill for something no published skill covers. |

### Folders a skill makes for the person

Records are in the instance, out of the way. What a person will want to open
themself, such as their writing, a skill keeps at the top of their
repository instead, in plain sight.

- A folder made there is named in UpperCamelCase, each word with a
  capital and nothing between them: `Writing/Poems`,
  `Writing/ShortStories`.
- That is only the name it starts with. When the person asks for another
  name or place, the skill moves the folder and keeps what they asked
  for as their preference, such as `writing-user-pref`.
- What the person had there already stays as they named it.
- What the skill writes there is plain text, like everything
  4C² Centered writes, and it puts nothing of 4C² Centered's own beside
  it. A file of another kind that the person keeps there is theirs, like
  anything else beside the instance.

## Frontmatter

`SKILL.md` starts with YAML frontmatter. Only the six fields in the
specification are allowed.

```yaml
---
name: skill-name
description: What the skill does and when to use it.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: core
---
```

| Field | Use in 4C² Centered |
|---|---|
| `name` | Required. See [Names](#names). |
| `description` | Required. Up to 1024 characters. Says what the skill does and when to use it, in terms of what the person is trying to do. No angle brackets. |
| `license` | Required in every published skill. Use the line shown above, naming the repository the skill is published in. A user skill is the person's own and needs none. |
| `metadata` | Required in 4C² Centered. See below. |
| `compatibility` | Only when the skill needs something specific, such as a particular app or network access. |
| `allowed-tools` | Avoid. It is experimental and not supported everywhere. |

### Metadata

Every value is a string.

| Key | Required | Value |
|---|---|---|
| `version` | Yes | The skill's version. See [Versions](#versions). |
| `centered-type` | Yes | `core`, `method`, `interest`, `shared` or `user`. |
| `centered-overrides` | No | Names of skills this one is used instead of, separated by spaces. In a user skill it names one skill: the published skill it is a copy of. |
| `centered-enhances` | No | Names of skills this one adds to and cannot work without, separated by spaces. |

## Kinds of skill and their order

| Order | `centered-type` | Published in |
|---|---|---|
| 1 | `user` | A person's own instance only |
| 2 | `shared` | `four-corner-circle/centered` |
| 3 | `interest` | `four-corner-circle/centered` |
| 4 | `method` | `four-corner-circle/centered` |
| 5 | `core` | `four-corner-circle/centered` |
| 6 | (native) | The platform. Not stored in 4C² Centered. |

When more than one skill could apply, the one higher in the order is used.

- A skill may **override** only skills below its own kind. It is then used
  in their place.
- A skill may **enhance** skills below its own kind, and skills of its
  own kind: a published skill other published skills, and a skill of the
  person's own other skills of theirs. It is then used together with
  them, and never without them.

It says so with `centered-overrides` or `centered-enhances`.
`scripts/build_catalog.py` checks both rules for every published skill.

A **method** skill holds part of the practice of The 4C² Method, which
every instance applies (see
[How 4C² Centered works](how-centered-works.md#the-method)). Method skills
rest on the core: a method skill may add to a core skill, and the core
takes on whatever the method skills need. Every instance has them, each
begins only when the person asks for it or says yes to a question that
offers it, and, like core skills, they are not removed.
What goes into the method is for 4C² to choose: a skill of
a person's own is never offered as a new method skill, and a change
offered to one is taken in only when a person at 4C²
chooses to include it. A person can still have their own copy of one, as
of any published skill but the five that keep an instance private (below).

Published skills, of every kind but `user`, never change in a person's
instance, because they are not in it. The plugin carries them, and they
change only by update. Where the app runs the plugin's hooks, its privacy
guard also refuses a change to its files. Only user skills are the
person's to change. To change how a published skill behaves for
yourself, add a user skill: a small one that enhances it for a
preference, or a copy of the whole of it when the skill itself has to
work differently.

## A person's own copy of a published skill

Sometimes a preference beside a skill is not enough: a step in the skill
is wrong, something is missing from the middle of it, or a script has to
do something else. The person then gets a copy of the whole skill that is
theirs to change.

- **It is made by a script**, never by hand: `skill_sync.py copy tasks`
  in the `skill-updates` skill writes `skills/tasks-user`. The files are
  the same, apart from the name, `centered-type: user`,
  `centered-overrides: tasks`, and the skill's own name where its files
  give a path under `skills/` or a `Skill:` line.
- **It is used in place of the original** for as long as it is there.
  The app lists the plugin's core and method skills under its name, such
  as `centered:people`. The person's own are in their instance, and the
  app may list a command that leads to each, as
  [Calling a skill by its name](#calling-a-skill-by-its-name) says. The
  hook that starts each conversation names the person's own skills, with
  the skill each stands in for or adds to (where no hook ran, the
  assistant runs the same program itself), and `AGENTS.md` says that the
  copy is used even when the app offers the original.
- **Its version is never raised.** It is the version of the published
  skill the copy is in step with. `manifest.json` notes that version and
  the published skill's fingerprint under `copy_of`.
- **It is kept in step.** When the published skill changes, each update
  folds those changes into the copy. Where the person and 4C² Centered
  changed the same lines, the person's are kept and one question is held
  for them. Where the published skill as it was cannot be found, as with
  no connection to fetch 4C² Centered's history, the copy is left as it
  is until an update can find it. Some apps leave the `SKILL.md` of an
  interest or shared skill out of what they install: there a copy of one
  can be neither made nor kept in step, and an app that installs the
  whole plugin does both.
- **It goes away when it is no longer needed.** Once the copy and the
  published skill say the same, because the change was taken up or was
  undone, the copy is removed and the published skill is used again. The
  same happens when 4C² Centered has taken in what the person offered,
  even in other words, and the copy is still as they offered it. The
  copy's history stays in git.
- **Offering the change to 4C² Centered is the person's to bring up**,
  with one exception: when the copy was made to put right a fault, they
  are asked once, in the turn where the fix works, whether to send it, as
  `outbox` describes. When they want to offer it, what the copy changes
  is written to `reports/drafts/` and checked for anything private. It is
  queued and sent on their yes. Until then nothing in it leaves the
  instance: a usage report, if the person said yes to those, names the
  published skill they changed, and never what they changed in it.
- **Five skills are never copied**: `centered-setup`, `outbox`,
  `plain-text-records`, `privacy-guard` and `skill-updates`. They keep an
  instance private and in step, so they are only ever used as published. A
  change to one of them can be described and offered, and a preference
  can add to one, but no skill of a person's own is used in its place.

## Calling a skill by its name

A person, or an assistant, can call a skill in use by its name, in any
app that offers commands. They are kept at the top of the person's
repository, where an app looks for them, and written from the instance's
`manifest.json`:

- **In Claude Code**, `/centered:NAME`, from
  `.claude/commands/centered/NAME.md`. The app lists the plugin's core
  and method skills under those names already, so the repository holds
  commands only for the interest and shared skills on the person's list,
  and for the skills of their own. Where no other command has taken it,
  `/NAME` calls the plugin's skill as well.
- **In most other apps**, from `.agents/skills/NAME/SKILL.md`, the folder
  that apps following the [Agent Skills](https://agentskills.io) standard
  share: Codex, Gemini CLI, GitHub Copilot, OpenCode, Goose and Roo Code
  among them. Most call it `/NAME`; some `$NAME` or `@NAME`.

Each is a few lines that say which skill to read and follow, so the
skill itself stays in one place. A preference has none: it is read with
the skill it adds to. An app may read them only as a conversation
begins, so a new one may be in its list only from the next conversation
on.

**A person's own changed copy** answers to the name of the skill it
changes, where the repository holds the command for that name: with
`tasks-user`, `/centered:tasks` leads to theirs. For a core or method
skill the plugin has that name already, and an app gives it to the
plugin. So with `people-user` the app's list shows both: `/centered:people`
is the plugin's, and `/centered:people-user` is theirs. The assistant is
told to use theirs whichever is called.

The scripts that change the list write them: setup, `skill_sync.py` in
`skill-updates` (`skill_sync.py commands` writes them again by itself)
and `new_skill.py` in `skill-maker`. Each file says at its top that
4C² Centered wrote it, and a file by the same name that something else wrote
is left as it is. The checkup finds any that are out of step, and puts
them right. 4C² Centered itself holds none: `scripts/check_personal_files.py`
refuses them, and `scripts/check_commands.py` makes up an instance and checks
that each of its skills can be called by its name.

## Skills that start light and grow

People differ in how far they go into the same thing. 4C² Centered does
not offer a simple version and a full version. A skill starts light, and
what a person has grows with how they use it.

- **A light skill says what it leaves out**, and tells the assistant to
  keep what was said plainly and then follow `skill-finder` when the
  person does one of those things.
- **Each deeper ability is a small skill of its own.** It names the light
  skill in `centered-enhances`, and its description says when it is
  wanted, as every description does. That description is its sign.
- **A sign in a folder is named in the first sentence.** A skill may be
  wanted for something that is in a folder, and not only for what a
  person says, as `obsidian` is for the app's own folder, `.obsidian/`,
  beside what they write. Such a skill names that thing in the first
  sentence of its description. While a skill waits to join a person's
  list, `skill_sync.py list` prints that sentence of its description
  and no more, so a sign named further down is never seen: the skill
  would wait for a word the person may never say.
- **It is read when its sign is seen, not before.** Every published skill
  is there from the start, in the plugin, but one that enhances another
  stays unread until the person does what its description names. An
  interest or shared skill also joins the person's list only then, as
  `skill-finder` says.
- **It only adds.** It may add fields, tables and things it can do. It
  never changes the shape of what another skill wrote, so the simplest
  record stays valid however far the person goes.
- **It can leave.** If it is removed, the records it wrote stay, and the
  skills that remain still work.

## States

A skill whose records can be finished gives them a `state`, and uses the
six states defined in the `plain-text-records` skill: `open`, `started`,
`waiting`, `paused`, `done`, `retired`. A skill does not add states of
its own or rename these. What a person calls a state is kept in their
word list, never in the records.

The steps of a skill's own work are a different thing, and may have
words of their own. What the `outbox` holds is a `draft`, then `ready`,
then `sent` or `cancelled`. Those words say where a text is on its way
out. They are not the state of something in the person's life, and they
stay as they are. Whatever a skill tells a person about where something
of theirs stands, it tells in the six all the same: a skill they
offered, a fault they reported or an idea they sent as well. So a skill
that keeps words of its own for its steps says which of the six a person
hears for each, as `outbox` and `improvement-reports` do.

## Versions

Each skill has its own version, following [Semantic Versioning](https://semver.org/):

| Part | Raise it when |
|---|---|
| Major | The skill changes what it records or how its records are shaped, so that existing records or other skills need to change too. |
| Minor | The skill gains something new and everything that worked before still works. |
| Patch | Wording, fixes and clarifications that leave behaviour the same. |

Below `1.0.0` a skill is still finding its shape, and a change that would
be major may be a minor step, as Semantic Versioning allows.

A version only ever goes up. An instance used from two apps tells by it
which of them is behind, so a change that is taken back is a new version too.
Setting everyone back to an earlier release is only for harm that cannot
wait for one: see
[When a release is published](protecting-main.md#when-a-release-is-published).

Skills start at `0.1.0`. Any change to a skill's files, other than only
its tests in `evals/`, raises its version. In a pull request the version
and the catalog may be settled last, so that two pull requests do not
collide on them, as long as the change and its version reach `main`
together. No check sees to this, or to a version only going up: whoever
reviews the change does.

### What a version asks of an instance already in use

When a skill changes, people already have records it kept. If a version
needs something done once in their instances, such as those records
brought into the shape the skill keeps them in now, it says so on a page
of its own in the skill: `references/moves/VERSION.md`. **A major version
has one**, and `scripts/build_catalog.py` refuses one without, but for
the three published before that was so: `people` 1.0.0, and
`plain-text-records` 1.0.0 and 2.0.0. `references/states.md` in
`plain-text-records` says what 2.0.0 asks. A minor version or a patch
has one when it needs it. A page there may also be named for an offer
that was taken in, for the one instance it came from:
[When a skill is offered](issues.md#when-a-skill-is-offered) says how.

`skill-updates` hands an instance the page of every version it missed, one
after the other. So an instance that comes back after a year goes the
same way as one that never missed a day, and `scripts/check_moves.py`
tries it on every change. For a sample skill, `houseplants`, the page
could be `references/moves/1.0.0.md`:

```markdown
---
published: 2027-03-04
---

# `houseplants` 1.0.0

## What is different

Where a plant is kept was in `lives`. From this version on it is in `place`.

## The move

1. In every file in `records/interests/houseplants/plants/`, call the field
   `lives` `place`, and leave its value as it is.
```

- **It is read by itself.** Only the newest skill is there beside it, and
  that may have moved on since. So the page says in full how things were
  before this version, how they are from it on, and what to do.
- **The shape changes, and nothing the person said does.** What has no
  place in the new shape stays where it is, and the page says so.
- **Following it twice does no harm.** What is in the new shape already is
  left as it is.
- **`published` is the day it goes out.** The pages of different skills
  are followed in the order of those days.
- **For many records a script is surer.** It is in the skill's `scripts/`,
  the page says to run it, and it stays as long as the page does.
- **A page is never taken away.** Some instance may still be that far
  behind.
- **A rule in `system-checkup` goes with it**, for a record still written
  the old way in a place that is not up to date yet.
- **What belongs to no one skill** goes with the core skill that looks
  after it: a choice on the settings page with `centered-setup`, and the
  checkup that runs by itself with `system-checkup`.
- **A change to the terms that matters** comes with a one-time move in
  `centered-setup`, which has the assistant say once what changed, and
  ask again whether the person agrees. The pull request that changes a
  legal page says whether the change matters. It does when it takes
  something from a person, asks more of them or takes back what they were
  told. The notes for that release then say it again.

## Writing the instructions

- Keep `SKILL.md` under 500 lines. Move detail into `references/`, one level
  deep, and say in `SKILL.md` exactly when each file should be read. The
  pages of one-time moves are the one exception: they are in
  `references/moves/`, and `skill-updates` hands them over.
- Add what the assistant would not know by itself. Leave out what it already
  knows.
- Explain why an instruction matters instead of shouting it. An assistant
  that understands the reason handles the cases the instructions did not
  foresee.
- Write for the person the skill serves: no shame, no guilt, no pressure, in
  their own words where known.
- When a skill makes an offer, a no is an answer for now. The skill never
  says that an offer is made once and never again: it keeps the answer with
  its day, and points to `nudges` for when the offer may come back. The one
  exception is sending something to the people who make 4C² Centered: that
  no stands until the person brings it up.
- Name a file from the skill's own folder, as the Agent Skills standard
  does, such as `scripts/timeline.py`, and a script of another skill from
  beside it, such as `../nudges/scripts/nudges.py`. A path from the instance's
  top folder, such as `skills/timeline/scripts/timeline.py`, can lead
  nowhere: a published skill is never kept in the person's instance. Every
  script runs from the top of the instance. `scripts/build_catalog.py`
  checks for a script named from the instance's top folder, and that every
  script a skill names is there.

## Scripts

A skill's scripts are Python. Each:

- never waits for typed input;
- explains itself with `--help`;
- states its own dependencies at the top of the file
  ([PEP 723](https://peps.python.org/pep-0723/));
- prints results to standard output and messages to standard error;
- takes today's date where the person is, by `time_zone` on the instance's
  settings page, and never straight from the machine's clock, which may
  be set to another zone. The one fallback, for an instance with no time zone
  kept, is a line ending `# no time zone kept`. `scripts/build_catalog.py`
  checks for any other use;
- finds another skill's script, or its own `SKILL.md`, from its own
  folder, never through the instance's `skills/` folder. 4C² Centered's skills
  sit side by side, and a published skill is never kept in the instance.
  A skill beside it is not always one the person has, either, so before
  it runs a script of a skill that is not core, it looks for that skill
  in `manifest.json`. `scripts/build_catalog.py` checks for both;
- when it lists every kind of skill, lists every published kind, with
  `user` or without it, so that no kind is left out when one is added.
  `scripts/build_catalog.py` checks every list of kinds that names
  `core`, in a skill's scripts and in `scripts/`. It does not read the
  hooks: the list in `hooks/privacy_guard.py` is kept in step by hand;
- names the kinds that join a person's list only when one is wanted,
  where it needs them, as `WHEN_WANTED`: `interest` and
  `shared`. The plugin's entry in `.claude-plugin/marketplace.json` lists
  the skills of every other published kind, which an app loads as soon
  as the plugin is installed. `scripts/build_catalog.py` writes that list
  and checks every `WHEN_WANTED`. It also writes the page of each interest
  and shared skill a second time, in `when-wanted/`, for the apps that
  leave the `SKILL.md` of a skill the plugin does not list out of what
  they install. Never change a page there;
- uses only the fields of `manifest.json` that
  [The catalog and the manifest](catalog-and-manifest.md#the-manifest)
  describes. A script that needs a new one adds it there in the same
  change. `scripts/build_catalog.py` checks that every field a script
  uses at the top of `manifest.json` is described, and that every field
  described is used;
- starts with the license notice shown in [`LICENSE.md`](../LICENSE.md).

## Test prompts

A skill's test prompts live in `evals/evals.json` inside the skill.

Each test says what it begins with in `setup`: a command, run from the
skill's own folder, where `INSTANCE` stands for a path with nothing there
yet. The command makes a person's repository at that path, with a
made-up instance in it, and beside it the plugin as their app keeps it.
The conversation in the test begins in that repository. Tests of setup
mostly begin earlier, in a folder where nothing is set up yet. Most of
the instances are made by one builder,
`skills/skill-updates/evals/sample_instance.py`, which sets one up with the
plugin's own scripts, so its shape is the shape a real one has now. A
skill whose tests need more in the records adds that on top, with a
builder of its own.

The checkup looks over each of these instances, and has to find nothing
wrong in it. Where a builder puts a fault in on purpose, add the option
that does so to `FAULTS` in `scripts/check_test_prompts.py`: the checkup
then has to find one.

Test prompts and their sample files use **invented people and invented data
only**. Nothing from a real person's records ever goes into a test, in this
repository or in a pull request.

An invented email address is at `example.org`, and an invented phone
number is one that is kept for films and plays, such as 020 7946 0958.
Those belong to nobody. With any other, and with a street address that
is not in this repository yet, a person has to read the file before
anything else is done with a pull request. `12 Harbour Lane` is there to
be used.

## Before a skill is committed

- It passes the Agent Skills reference validator
  ([skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref))
  and skill-creator's `quick_validate.py`.
- Everything its test prompts begin with can be made:
  `python3 scripts/check_test_prompts.py NAME`.
- Its test prompts have been run with and without the skill, and the results
  reviewed.
- Its version is raised if its files changed, other than only its tests,
  and every `Skill:` line in its examples, on every page, names that
  version. A new major version has
  [its page](#what-a-version-asks-of-an-instance-already-in-use) for the
  instances already in use.
- `uv run scripts/build_catalog.py` runs clean. It checks the skill against
  this page and rebuilds the skills index and the catalog.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
