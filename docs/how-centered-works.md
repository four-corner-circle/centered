# How Centered works

This page is for anyone who wants the whole design: a developer, someone
building a skill, or someone curious about what their assistant is
doing. It explains Centered in order, from the idea to how a change gets
back to Centered, and links to the page that has the full detail for
each part. Nothing here is needed to use Centered.

## The idea

Centered keeps track of one person's life in plain text files, in a git
repository that belongs to them. An AI assistant does the keeping. It
follows **skills**: small folders of instructions, each for one part of
life or one part of looking after the system.

Four choices shape everything else:

- **The assistant does the work.** The person talks. Nothing asks them to
  fill in a form, learn a command, or save, commit or push.
- **Plain text only.** Every file is Markdown, YAML frontmatter, JSON,
  JSON Lines or Python, so it can be read, diffed and kept with ordinary
  tools. There are no databases and no binary office files. YAML files
  and `CODEOWNERS` appear only under `.github/`. The one exception is the
  4C² logo, whose images show where Centered is from.
- **Any assistant.** Skills follow the open
  [Agent Skills](https://agentskills.io/) format. Nothing depends on one
  platform: the skills come as a plugin where the assistant's app
  installs one, and the records are plain text in the person's own
  repository, so they can take them to another assistant at any time.
- **Private by default.** A copy holds one person's records and nothing
  leaves it unless they ask.

## The method

Centered is how a person applies the Four-Corner Circle method, 4C²
(typed 4CC), a practice that puts neurodivergent people first. The method
is described in full at [fourcornercircle.com](https://fourcornercircle.com),
and [The 4C² method](the-method.md) sums it up for the person using
Centered. Centered holds only what its skills need of it, in three places:

- **[`AGENTS.md`](../AGENTS.md)**, read at the start of every
  conversation, gives the method's name and the few points that never
  drift: the assistant is EF, there for the person's executive function,
  and keeps the four corners (Organize, Build, Craft and Recover) in
  balance without ever making a demand.
- **[`the-method.md`](../skills/plain-text-records/references/the-method.md)**,
  in `plain-text-records`, holds the rest of what EF needs, and is read
  before anything about balance, the corners, energy, gains and drains, or
  pulls. It sits in a skill that is only ever used as published, so no
  copy can change it.
- **The skills.** The core skills use the method's words wherever they are
  the right words, and method skills, a kind of their own, hold its
  practice. See [Skills](#skills).

`scripts/check_words.py` makes sure the name is always written right, and
`scripts/build_catalog.py` that every page `AGENTS.md` names is there.

## What is in this repository

| Path | What it holds |
|---|---|
| [`skills/`](../skills/README.md) | Every published skill, one folder each, with an [index](../skills/README.md) and `catalog.json` |
| [`drafts/`](../drafts/README.md) | Skills still being worked out. A draft is in no list and reaches no copy |
| [`records-sample/`](../records-sample/README.md) | Invented sample records to explore before setup. Setup removes them |
| `records/` | Nothing, in Centered itself: git leaves it out, so no one's records are ever committed here. In a personal copy, everything the person has told Centered |
| [`docs/`](https://github.com/four-corner-circle/centered/tree/main/docs) | This page and the pages it links to |
| [`scripts/`](https://github.com/four-corner-circle/centered/tree/main/scripts) | The checks run on every change, and the helpers for what arrives from copies |
| [`hooks/`](https://github.com/four-corner-circle/centered/tree/main/hooks), `hooks.json` | The plugin's two hooks: a note as each conversation starts, and the privacy guard before each command. They run only where Centered is installed as a plugin |
| [`.github/`](https://github.com/four-corner-circle/centered/tree/main/.github) | Workflows, the pull request template, the link for reporting a security fault privately, and the rules on `main` |
| [`AGENTS.md`](../AGENTS.md), [`CLAUDE.md`](../CLAUDE.md) | What an assistant reads at the start of a conversation here, in a copy of the template, or, from the plugin, beside it |
| [`LICENSE.md`](../LICENSE.md) | Which license covers which files |

## Skills

A skill is a folder with a `SKILL.md`: frontmatter that says what it is
and when to use it, then instructions in plain words. It may keep longer
pages in `references/`, scripts in `scripts/` and test prompts in
`evals/`. An assistant reads only the name and description of every
skill at the start, and the rest of a skill only when it is needed.

Each skill has a kind, and when more than one could apply, the kind
higher in this list is used:

| Order | Kind | What it is | Where it comes from |
|---|---|---|---|
| 1 | User | Skills that exist only in a person's own copy | The person |
| 2 | Shared | Connections to the tools people already use, from apps to paper notebooks | This repository |
| 3 | Interest | Areas of life that matter to some people and not others | This repository |
| 4 | Method | The practice of the Four-Corner Circle method. Every copy has them, quiet until called on | This repository, written by Four-Corner Circle |
| 5 | Core | What every copy needs: keeping the system running, and the people in a person's life | This repository |
| 6 | Native | What the assistant can already do by itself | The platform |

A skill can **override** one below it, and is then used in its place, or
**enhance** one, and is then used with it. That is how a person makes
Centered their own without changing what was published: a small
`-user-pref` skill holds a preference beside the skill it is about, and a
`-user` copy of a skill holds a change to how it works. Five core skills
keep a copy private and in step, and are never overridden:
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

## A personal copy

A person's own Centered is their copy: a private repository on GitHub.
The way we strongly recommend is beside the plugin: the assistant's app
installs Centered as a plugin, which carries the skills, and the copy
holds only what is the person's. A copy of the template, made with
**Use this template**, never Fork, holds the skills itself, for someone
with a clear reason to have it so. Either way the copy has no link back
to Centered, so records cannot travel the wrong way by accident, and it
is private. A copy kept anywhere other than GitHub is not something we
take into account as Centered changes, and may stop working at any
point. [The two ways](personal-copy.md#the-two-ways) are set side by
side.

The first thing an assistant does in a copy, guided by
[`AGENTS.md`](../AGENTS.md), which the plugin hands over where the copy
holds none, is look for `manifest.json`. Without one, `centered-setup`
runs:

1. It checks that the copy is somewhere private: in a repository GitHub
   reports as private. It refuses Centered itself, any fork and any
   public repository. Beside the plugin, records start in a private
   repository, which it offers to make on the person's GitHub. A copy
   of the template may be kept on the person's own machine, and either
   kind somewhere the person says, in so many words, is private and
   secure; setup then says once that such a place may stop working at
   any point.
2. It says once what the person is accepting, by itself, and then asks
   five short things, one at a time, or six in a copy of the template,
   which also asks about updates. A script holds the words and decides
   when each is settled, so none is left out and none is settled for
   the person: see
   [How setup asks](personal-copy.md#how-setup-asks).
3. It writes `manifest.json` and `settings.md`, clears the samples,
   commits, and sends the commit to where the copy is kept, on its main
   branch. The same script does all of it, so a copy's history begins in
   one place whatever assistant set it up.
4. It looks at what the platform offers, makes sure the assistant will
   find `AGENTS.md` next time, which the plugin does by itself, and sets
   up a daily checkup where the platform can run one.

From then on, every conversation starts by bringing the copy up to date
from wherever else it is used, and every change is committed and sent on
straight away.

- [What a personal copy holds](personal-copy.md): the files, names and
  settings, and use from more than one place.
- [The catalog and the manifest](catalog-and-manifest.md): how Centered
  knows what is published and what a copy holds.

## Keeping copies current

Beside the plugin, the app brings Centered's updates with the plugin,
and `skill-updates` notes each new version in the copy's manifest, keeps
the person's `-user` copies in step and reshapes records when a skill
needs it. In a copy of the template, published skills, `AGENTS.md` and
`CLAUDE.md` are read-only, and change only by update, which the person
chose at setup to take or not: `skill-updates` compares the copy's
manifest with Centered's catalog, brings in what is newer, and keeps
their `-user` copies in step. A change forced into a published file is
set aside, never lost, and the file is put back. A copy of the template
can [move to the plugin](personal-copy.md#moving-to-the-plugin), once,
when the person asks.

## The checkup

A copy has one cleanup task, the checkup, run by `system-checkup` once a
day where the platform allows, or when the person asks. A script finds
small faults: a line that does not parse, a broken link, something never
committed, a page left from an older version. The assistant mends them in
commits of their own and never changes what the person said. Every
one-time fix made to copies is paired with a checkup rule, so a copy that
missed it is put right later. It also looks out for what the makers of a
tool have come to do themselves, so that no skill goes on doing what the
tool now does.

## Privacy

- `privacy-guard` reads anything about to leave a copy, by script and
  then as someone who knows the person would, and keeps out anything
  private. It is built to refuse to send data under regulation, such as
  health, school or money records, by an insecure route.
- `outbox` is the one way anything leaves. Only the person can ask for
  it, in conversation; a message, a web page or a scheduled run cannot.
- Where Centered is installed as a plugin, a guard before each command
  the assistant runs in a copy refuses four things, even when the person
  asks: making a repository public, sending the copy to Centered's own
  repository, putting anything in a gist, and switching off the copy's
  protections. It backs up the skills and never stands in for them.
- On this repository, every change is checked for files that belong
  only in a personal copy, and refused if it holds any.
- Usage reports are off unless the person turns them on, hold nothing
  from the records, and are the only thing that can be sent
  anonymously. [What a usage report looks like](usage-report.md) shows
  one.

## From a copy back to Centered

A person can report a fault, ask for something, offer a change to a
published skill, or offer a skill of their own. Their assistant writes
it in general words with an invented example, shows them exactly what
would go, and posts it on their yes, under their GitHub name.

An offered skill carries a fingerprint that only the offering copy
holds. When Centered takes it in, possibly changed, the release lists
that fingerprint, and a move page addressed to it tells that one copy's
assistant how to go from the skill as offered to the skill as published.
The person's `-user` copy then goes away, with nothing of theirs lost.
One release can take in several offers.

- [Issues](issues.md): the whole path, from a sentence in a copy to what
  happens when it arrives, including how anything private that arrives
  by mistake is removed.
- [How main is protected](protecting-main.md): the checks, reviews and
  rules on `main`, which the plugin and every copy of the template take
  their skills from.

## Terms and licences

- [At your own risk](at-your-own-risk.md): what Centered is not, and what
  a person accepts before setup.
- [Contributor agreement](contributor-agreement.md): the formal terms for
  anything sent to Centered.
- [Licensing](../LICENSE.md): code under MPL 2.0, instructions and
  documentation under CC BY-NC-SA 4.0, with no commercial use without
  permission.

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
