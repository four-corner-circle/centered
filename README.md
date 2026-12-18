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
- **It affirms who you are.** It comes from the neurodivergent community,
  which welcomes difference of every kind: who you are, who you love, how
  you live and how your mind works are never treated as something to fix.
  It assumes nothing about you or the people in your life.
- **No shame, no guilt.** There are no streaks, scores or overdue warnings.
  At most it offers a gentle nudge toward what most needs your attention.
- **Your data is private and yours.** Everything is kept as plain text that
  you can read without Centered. Nothing is shared unless you ask.

## How it works

Centered is made of **skills**: small folders of instructions that an AI
assistant picks up when a task calls for them. Every skill follows the open
[Agent Skills](https://agentskills.io/) format, so the same skills can work
on many assistants.

Centered is designed to be used with any AI assistant that can read and
change files in your copy, on any device. It cannot promise that every part
works everywhere: assistants differ in what they can do, and they change.
[`INSTALL.md`](INSTALL.md) says what you get depending on where you run it,
and [the terms](docs/at-your-own-risk.md#which-assistant-and-which-device)
say what that means for you.

You don't browse or install skills. Your copy holds every published skill
from the start, and each one stays out of the way until what you are doing
calls for it.

### Kinds of skill

When more than one skill could apply, the one higher in this list is used
first. A higher skill can override or enhance a lower one.

| Order | Kind | What it is | Where it comes from |
|---|---|---|---|
| 1 | User | Skills that exist only in your own copy | You |
| 2 | Shared | Connections to the tools you already use, from apps to paper notebooks | This repository |
| 3 | Interest | Areas of life that matter to some people and not others | This repository |
| 4 | Core | What every copy needs: keeping the system running, and the people in your life | This repository |
| 5 | Native | What your AI assistant can already do by itself | Your assistant |

Centered does not rebuild what an assistant already does well. A new skill is
added only when nothing existing fits.

### What is in this repository

| Path | What it holds |
|---|---|
| [`skills/`](skills/) | Every published skill, one folder each, with an index |
| [`drafts/`](drafts/) | Skills still being worked out. A draft is in no list and reaches no copy |
| [`records/`](records/) | Invented sample records to explore before you set up. Setup clears them, and your own records then live here |
| [`docs/how-to-help.md`](docs/how-to-help.md) | How to help without being a developer: the few words to learn, and how a skill gets made |
| [`docs/at-your-own-risk.md`](docs/at-your-own-risk.md) | What Centered is not: a doctor, a lawyer or any other professional. What you accept before your copy is set up |
| [`docs/contributor-agreement.md`](docs/contributor-agreement.md) | The formal agreement for anything sent to Centered, adapted from the Apache contributor agreement |
| [`docs/usage-report.md`](docs/usage-report.md) | An example of the usage report a person may agree to share, and what is never in one |
| [`docs/issues.md`](docs/issues.md) | How a fault or an idea gets from someone's copy to the people who make Centered, and what happens when it arrives |
| [`docs/skills.md`](docs/skills.md) | How skills are named, versioned and checked |
| [`docs/interests.md`](docs/interests.md) | What is particular to interest skills, which start light and grow |
| [`docs/shared-skills.md`](docs/shared-skills.md) | What is particular to shared skills, which connect the tools you already use |
| [`docs/catalog-and-manifest.md`](docs/catalog-and-manifest.md) | How Centered knows which skills are published and which a copy holds |
| [`docs/personal-copy.md`](docs/personal-copy.md) | What a personal copy holds, and the choices it records |
| [`scripts/build_catalog.py`](scripts/build_catalog.py) | Builds the skills index and catalog, and checks each skill against the conventions |
| [`INSTALL.md`](INSTALL.md) | How to install Centered: one page for you and for your AI assistant |
| [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md) | What an assistant reads at the start of a conversation in this repository or a copy of it |
| [`LICENSE.md`](LICENSE.md) | Which license covers which files |

## Using Centered

Centered is in pre-release.

**[`INSTALL.md`](INSTALL.md) is the way in.** It is one page for you and for
your AI assistant: make your own private copy, open it with your assistant,
and tell it to read that page and set you up. In short:

1. **Make your own copy.** You need a free GitHub account, and nothing
   else about GitHub. Signed in, on this page:
   - press the green **Use this template** button near the top right,
     then **Create a new repository**;
   - give it whatever name you would like your system to have. It does
     not have to be called Centered;
   - choose **Private**, then press **Create repository**.

   **Only use "Use this template". Do not use the Fork button unless you
   already know what a fork is.** Fork is for people who want to help
   build Centered, and a fork is public.
2. **Hand it to your assistant.** Open your copy with it and say: "Read
   INSTALL.md in this repository and set me up." It tells you once what you
   are accepting by using Centered, which
   [`docs/at-your-own-risk.md`](docs/at-your-own-risk.md) sets out in full,
   and asks whether you are ready to start or would rather explore
   with sample data first. To explore, say "just let me try it".
   The six things are:
   what to call the system, your full name, what to call you, what you would
   like to call it, whether skills should keep themselves up to date, and
   whether anything may be sent back to the people who make Centered. Any of
   them can be changed later, just by saying so.
3. **Start for real whenever you are ready.** If you chose to explore
   first, say "set me up" when you have seen enough. The sample records
   are cleared at that moment, so your own start in an empty place.

Three things hold from the start:

- **Use the template button, not Fork.** Your own Centered lives in a copy
  of this repository. A fork stays linked to this public one and is public
  itself, so it is the wrong place for anything personal. Fork only if you
  know GitHub and are here to work on Centered.
- **Keep your copy private.** It will hold private information about you and
  the people in your life. Keep it on your own device, or in a private
  repository.
- **The skills that come with it are read-only.** They change only by
  update. What you want done differently goes in a skill of your own, which
  sits on top.

You choose whether your copy takes updates from this repository, and you can
change your mind at any time.

## Improving Centered

Improvements are welcome, and you do not have to be a developer to make
one. [`docs/how-to-help.md`](docs/how-to-help.md) says how: you learn a few
words, and your assistant does most of the work.

If you are comfortable with GitHub, fork this repository, make your change,
and open a pull request. Read [`docs/skills.md`](docs/skills.md) first:
every skill has to meet it.

Please keep private data and personal skills out of forks and pull requests.

Anything you send, as an issue or a pull request, becomes part of Centered
under its licences, with credit through this repository. Contributions
are given freely. To keep the project sustainable, Four-Corner Circle may
earn money from Centered, whole or in part, and contributing does not come
with a share of that.
[The terms](docs/at-your-own-risk.md#what-you-send-to-us) say this in full,
and the [contributor agreement](docs/contributor-agreement.md) is the
formal text, adapted from Apache's.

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
