# Skill conventions

Every skill in Centered follows these conventions, whoever writes it. They
apply equally to `centered`, `centered-interests` and `centered-shared`.

## The standard

A Centered skill is a valid [Agent Skill](https://agentskills.io/specification).
Where this page and the Agent Skills specification disagree, the
specification wins and this page gets fixed.

Skills are written and tested with the process in Anthropic's
[skill-creator](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/skill-creator/skills/skill-creator):
draft the skill, run realistic test prompts with and without it, review the
results, and revise.

Both the specification and skill-creator change over time. Skills are
re-checked against the current versions periodically.

## When a skill should exist

Add a skill only when nothing existing does the job. Before writing one,
check:

1. **Does the assistant already do this well without any skill?** Test it. If
   the result is as good without the skill, the skill is not needed.
2. **Does a native skill already cover it?** Centered does not duplicate what
   a platform provides. A small skill that teaches a native skill how to work
   with Centered is better than a replacement.
3. **Would this fit better inside an existing skill, or as a later step that
   an existing skill leads to?** Prefer several focused skills that are
   brought in as needed over one skill that tries to hold everything.

Skills are original work. A skill found elsewhere is not added until someone
in the Four-Corner Circle organization has reviewed its license and its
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

## Plain text only

Every file is plain text that standard tools can read and git can diff:

- Markdown (`.md`), with YAML frontmatter where needed
- JSON (`.json`) and JSON Lines (`.jsonl`)
- Python (`.py`)

No binary files: no databases, spreadsheets, word-processor documents,
images or archives.

## Names

A skill's name:

- uses lowercase letters, numbers and hyphens only, up to 64 characters, and
  is the same as its folder name;
- is unique across every kind of skill;
- says what the skill is for, in plain words, and is specific enough not to
  be mistaken for a native skill.

A skill that overrides or enhances another does not have to share its name.
Where it otherwise would, add its own kind to the end: `-user`, `-shared`
or `-interest`. For example, a personal variation of a skill named
`reading-list` would be `reading-list-user`.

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

| Field | Use in Centered |
|---|---|
| `name` | Required. See [Names](#names). |
| `description` | Required. Up to 1024 characters. Says what the skill does and when to use it, in terms of what the person is trying to do. No angle brackets. |
| `license` | Required in every published skill. Use the line shown above, naming the repository the skill is published in. A user skill is the person's own and needs none. |
| `metadata` | Required in Centered. See below. |
| `compatibility` | Only when the skill needs something specific, such as a particular app or network access. |
| `allowed-tools` | Avoid. It is experimental and not supported everywhere. |

### Metadata

Every value is a string.

| Key | Required | Value |
|---|---|---|
| `version` | Yes | The skill's version. See [Versions](#versions). |
| `centered-type` | Yes | `core`, `interest`, `shared` or `user`. |
| `centered-overrides` | No | Names of skills this one is used instead of, separated by spaces. |
| `centered-enhances` | No | Names of skills this one adds to, separated by spaces. |

## Kinds of skill and their order

| Order | `centered-type` | Published in |
|---|---|---|
| 1 | `user` | A person's own copy only |
| 2 | `shared` | `four-corner-circle/centered-shared` |
| 3 | `interest` | `four-corner-circle/centered-interests` |
| 4 | `core` | `four-corner-circle/centered` |
| 5 | (native) | The platform. Not stored in Centered. |

When more than one skill could apply, the one higher in the order is used. A
skill may override or enhance only skills below its own kind, and says so with
`centered-overrides` or `centered-enhances`.

In a personal copy, core, interest and shared skills are not edited in
place. They change only by taking an update from the repository they were
published in. To change how one behaves for yourself, add a user skill that
overrides or enhances it.

## Versions

Each skill has its own version, following [Semantic Versioning](https://semver.org/):

| Part | Raise it when |
|---|---|
| Major | The skill changes what it records or how its records are shaped, so that existing records or other skills need to change too. |
| Minor | The skill gains something new and everything that worked before still works. |
| Patch | Wording, fixes and clarifications that leave behaviour the same. |

Skills start at `0.1.0`. Any change to a skill's files raises its version in
the same commit.

## Writing the instructions

- Keep `SKILL.md` under 500 lines. Move detail into `references/`, one level
  deep, and say in `SKILL.md` exactly when each file should be read.
- Add what the assistant would not know by itself. Leave out what it already
  knows.
- Explain why an instruction matters instead of shouting it. An assistant
  that understands the reason handles the cases the instructions did not
  foresee.
- Write for the person the skill serves: no shame, no guilt, no pressure, in
  their own words where known.

## Scripts

Scripts are Python. A script:

- never waits for typed input;
- explains itself with `--help`;
- states its own dependencies at the top of the file
  ([PEP 723](https://peps.python.org/pep-0723/));
- prints results to standard output and messages to standard error;
- starts with the license notice shown in [`LICENSE.md`](../LICENSE.md).

## Test prompts

A skill's test prompts live in `evals/evals.json` inside the skill.

Test prompts and their sample files use **invented people and invented data
only**. Nothing from a real person's records ever goes into a test, in this
repository or in a pull request.

## Before a skill is committed

- It passes the Agent Skills reference validator
  ([skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref))
  and skill-creator's `quick_validate.py`.
- Its test prompts have been run with and without the skill, and the results
  reviewed.
- Its version is raised if its files changed.
- `uv run scripts/build_catalog.py` runs clean. It checks the skill against
  this page and rebuilds the skills index and the catalog.

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
