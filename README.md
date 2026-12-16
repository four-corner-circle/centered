# Centered

Centered is the reference implementation of the Four-Corner Circle System,
made to be used with the Four-Corner Circle Method.

It is a cognitive prosthetic: support for executive function, built by a
person with AuDHD and developed through that lens, and shared so anyone can
use it. It keeps track of a person and the world around them, so that they
don't have to hold it all in their head.

Centered is a starting point. You take a copy, and it grows into your own
system as you use it.

## What to expect from it

- **It follows you.** It learns your words, your preferences and what you can
  manage today, and meets you there.
- **It is never work.** You talk to it the way you would jot a note. It does
  the filing.
- **No shame, no guilt.** There are no streaks, scores or overdue warnings.
  At most it offers a gentle nudge toward what most needs your attention.
- **Your data is private and yours.** Everything is kept as plain text that
  you can read without Centered. Nothing is shared unless you ask.

## How it works

Centered is made of **skills**: small folders of instructions that an AI
assistant picks up when a task calls for them. Every skill follows the open
[Agent Skills](https://agentskills.io/) format, so the same skills can work
on many assistants.

You don't browse or install skills. As you bring something new to Centered,
the skill that fits is brought in for you.

### Kinds of skill

When more than one skill could apply, the one higher in this list is used
first. A higher skill can override or enhance a lower one.

| Order | Kind | What it is | Where it comes from |
|---|---|---|---|
| 1 | User | Skills that exist only in your own copy | You |
| 2 | Shared | Connections to the tools you already use, from apps to paper notebooks | [`centered-shared`](https://github.com/four-corner-circle/centered-shared) |
| 3 | Interest | Areas of life that matter to some people and not others | [`centered-interests`](https://github.com/four-corner-circle/centered-interests) |
| 4 | Core | What every copy needs: keeping the system running, and the people in your life | This repository |
| 5 | Native | What your AI assistant can already do by itself | Your assistant |

Centered does not rebuild what an assistant already does well. A new skill is
added only when nothing existing fits.

### What is in this repository

| Path | What it holds |
|---|---|
| [`skills/`](skills/) | The core skills, one folder each, with an index |
| [`records/`](records/) | Invented sample records to try things on. In your own copy, this is where your records live |
| [`docs/skills.md`](docs/skills.md) | How skills are named, versioned and checked |
| [`docs/catalog-and-manifest.md`](docs/catalog-and-manifest.md) | How Centered knows which skills exist and which are installed |
| [`docs/personal-copy.md`](docs/personal-copy.md) | What a personal copy holds, and the choices it records |
| [`scripts/build_catalog.py`](scripts/build_catalog.py) | Builds the skills index and catalog, and checks each skill against the conventions |
| [`LICENSE.md`](LICENSE.md) | Which license covers which files |

## Using Centered

Centered is in pre-release. Full setup instructions will be added here with
the first release. This much is settled:

1. **Make your own copy.** On GitHub, choose "Use this template", then
   "Create a new repository", and set it to Private. Give the repository
   whatever name you would like your system to have. It does not have to be
   called Centered.
2. **Say hello.** The first time you talk to it, it asks six short things:
   what to call the system, your full name, what to call you, what you would
   like to call it, whether skills should keep themselves up to date, and
   whether anything may be sent back to the people who make Centered. Any of
   them can be changed later, just by saying so.

Three things hold from the start:

- **Copy, don't fork.** Your own Centered lives in a copy of this repository.
  A fork stays linked to this public one, so it is the wrong place for
  anything personal.
- **Keep your copy private.** It will hold private information about you and
  the people in your life. Keep it on your own device, or in a private
  repository.
- **The skills that arrive are read-only.** They change only by update. What
  you want done differently goes in a skill of your own, which sits on top.

You choose whether your copy takes updates from this repository, and you can
change your mind at any time.

## Improving Centered

Improvements are welcome. Fork this repository, make your change, and open a
pull request. Read [`docs/skills.md`](docs/skills.md) first: every skill has
to meet it.

Please keep private data and personal skills out of forks and pull requests.

## License

Code is open source under the Mozilla Public License 2.0. Skill instructions
and documentation are under Creative Commons BY-NC-SA 4.0: free to use, adapt
and share with credit, but **not for commercial use without permission**.

If you see a commercial opportunity, we would like to hear from you:
**charles@fourcornercircle.com**.

[`LICENSE.md`](LICENSE.md) has the details.

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](LICENSE.md).
