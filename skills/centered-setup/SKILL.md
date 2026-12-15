---
name: centered-setup
description: Sets up a person's own private copy of Centered the first time, and checks that it is a safe place to keep private records. Use this skill when there is no manifest.json at the top of the repository, when the person says they have just copied, downloaded or installed Centered or asks how to get started, when another skill reports that the copy is not set up, or when they want to change their choices about updates or about sending usage information back. Also use it whenever there is doubt about whether the copy is private, such as after the repository has been moved, renamed, pushed somewhere new or made public.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.1"
  centered-type: core
---

# Centered setup

A fresh copy of Centered becomes someone's own in three steps: make sure it
is a safe place for private records, ask the two things only the person can
decide, and write the two files that mark the copy as theirs. It should
take a minute and feel like nothing.

Until setup is finished, write no records. Nothing private goes into a
place that has not been checked. The sample records that come with
Centered can be read and talked about before then; they are invented.

## 1. Look at where the copy lives

```bash
python3 skills/centered-setup/scripts/setup_copy.py look
```

It prints what kind of place this is. Act on `kind`:

| `kind` | What it means | What to do |
|---|---|---|
| `local-only` | The copy is only on this machine. | Go on. |
| `private` | A private repository on GitHub. | Go on. |
| `reference` | This is Centered itself, not a copy. | Stop. Explain how to make a copy (below). |
| `fork` | A fork of Centered. A fork of a public repository is public and cannot be made private. | Stop. Explain how to make a copy instead. |
| `public` | A public repository. Records written here could be read by anyone. | Stop. Ask them to make it private, or to make a private copy, then look again. |
| `unknown` | It is kept somewhere whose privacy could not be checked. | Stop and ask them to check. See below. |

**When you stop**, say so calmly in two or three sentences: what you found,
that nothing has been saved, and the one thing to do next. No alarm and no
blame. Forking is what most people would try first.

**Making a copy.** On GitHub, open `four-corner-circle/centered`, choose
"Use this template", then "Create a new repository", and set it to
Private. Or download it and keep it on their own machine. Either gives a
copy that is theirs alone.

**When the kind is `unknown`.** Tell the person plainly that you cannot
tell whether this repository is private, and that their private
information could be exposed if it is not. Ask them to check and to tell
you that it is private and secure. Go on only when they have said so in so
many words. "Probably", "I think so" or silence is not a yes. Their word
is recorded, so that it is clear later how privacy was established.

**Without a shell**, read the repository's details through the platform's
GitHub connection: whether it is a fork, and whether it is private. If
there is no way to find out, the kind is `unknown`.

## 2. Ask two things, once

Ask both in one short message, each with one sentence on what it means.
Say that a plain "ok" keeps skills up to date and sends nothing back.

- **Updates.** *On:* skills improve by themselves, quietly, and a new one
  arrives when something comes up that needs it. *Off:* this copy stays
  exactly as it is, and nothing arrives until they say otherwise.
- **Sending anything back.** *On:* now and then a short summary goes to the
  people who make Centered, saying which skills were used and where one
  fell short. It never contains records, names or the person's words, and
  a copy of everything sent is kept in their repository for them to read.
  *Off:* nothing leaves.

Use plain words: no file names, no git, no "manifest". Ask nothing else.
No name, no goals, no tour. Everything else is learned
as they use it, and each extra question is a reason to put this off.

If the person has already answered in what they said, do not ask again.

When you do have to ask, the two questions are the whole reply. Leave the
hand-over in step 4 until they have answered; a message that asks and
also explains what comes next is twice as long as it needs to be.

## 3. Write the copy's two files

If the folder is not a git repository yet, run `git init -b main` first.

```bash
python3 skills/centered-setup/scripts/setup_copy.py start --updates on --telemetry off
```

Add `--attested` only when the kind was `unknown` and the person has said
it is private and secure. The script looks again before writing and
refuses, with exit code 4, anywhere that is not safe.

It writes:

- `manifest.json`: the skills installed in this copy, with versions.
- `settings.json`: the person's choices.

It also moves `skills/catalog.json` to `catalogs/centered.json`, where a
personal copy keeps its lists of available skills.

| Setting | Values |
|---|---|
| `updates` | `on` or `off` |
| `telemetry` | `on` or `off` |
| `privacy` | How privacy was established: `local`, `checked` (GitHub says private) or `attested` (the person said so). |

Commit all of it together:

```
copy: set up

Skill: centered-setup 0.1.1
```

Push only if there is a remote and it is private.

## 4. Hand over

Tell the person, in two or three sentences, that it is ready and that from
here they just talk: mention what they did, ate, noticed or need to
remember, and it will be kept. Give one small example. Do not list skills
or features.

> You're set up: updates on, nothing sent back. From here you just talk.
> Say something like "had lunch with Sam, she's moving in March" and
> it's kept.

If the person has already told you something to keep, that is the example.
Keep it, say so in a line, and leave out the rest:

> You're set up: updates on, nothing sent back. And I've got Maya's
> birthday.

If the `native-skill-discovery` skill is installed, follow it next.

## Changing a choice later

"Stop updating things", "you can send usage info after all": change the
value in `settings.json`, commit it (`copy: turn updates off`), and confirm
in a line. Do not ask whether they are sure, and do not argue for the other
choice.

## Looking again

Privacy can change after setup: a repository is made public, or pushed
somewhere new. When there is any sign of that, run `look` again. If the
place is no longer safe, stop writing records and tell the person plainly
what you found and what would fix it.

## Gotchas

- **A copy that is already set up.** If `manifest.json` exists, do not run
  `start`. Go straight to what the person asked for.
- **A private fork is still a fork.** Updates to Centered would arrive as
  pull requests from a public project into private records, and a slip
  could send records the other way. A copy has no such link.
- **Someone setting up for another person.** The choices belong to the
  person whose records these will be. If it is not clear that they are the
  one answering, ask.
