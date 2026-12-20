# Centered

Executive-function support for neurodivergent people. You talk to an AI
assistant the way you would jot a note, and it remembers the tasks,
people, plans and interests, privately, in files that stay yours. You
don't have to hold it all in your head.

It is the reference implementation of the Four-Corner Circle System, the
support a person builds for their practice of the Four-Corner Circle
Method, 4C². Your own copy, with your assistant in it, is a cognitive
prosthetic for executive function, which you design, fit and refit for
yourself. Centered was built by a person with AuDHD, developed through
that lens, and shared so anyone can use it.

Centered is in pre-release: things may change, [the terms](docs/at-your-own-risk.md)
are a first draft, and it is meant for adults deciding for themselves.

## What to expect

- **It follows you.** It learns your words, your preferences and what you
  can manage today, and meets you there.
- **It is never work.** You talk to it the way you would jot a note. It
  does the filing.
- **It affirms who you are.** It comes from the neurodivergent community,
  which welcomes difference of every kind: who you are, who you love, how
  you live and how your mind works are never treated as something to fix.
  It assumes nothing about you or the people in your life.
- **No shame, no guilt.** There are no streaks, scores or overdue
  warnings. At most it offers a gentle nudge toward what most needs your
  attention.
- **Your data is private and yours.** Everything is kept as plain text
  that you can read without Centered. Nothing is shared unless you ask.
  What you say to your assistant is still handled by the company that
  provides it, under its own terms.
- **It works with the assistant you choose.** Centered is built from
  skills in the open [Agent Skills](https://agentskills.io/) format, so
  the same skills can work on many assistants. If you move to another
  one, your copy comes with you.

## The method

Centered is how you put 4C², said "four-see-squared", into practice.
Your energy, measured in time and attention, goes into four corners:
Organize, Build, Craft and Recover. The method keeps them in balance,
with Recover level with the rest, because your energy rises from
balance, never from pushing harder. A circle is a place you go with your
assistant: the First Circle settles you into the day, a circle at any
time brings you back to center, and the Last Circle closes out the day.
None of them is ever due, late or missed.

[The 4C² method](docs/the-method.md) explains it in a few minutes, and
[fourcornercircle.com](https://fourcornercircle.com) has the method in
full.

## Get started

### What you need

- An AI assistant that can **read and change files in a folder** and,
  best of all, **run commands** there. Most coding assistants and desktop
  assistant apps can. One that can may need a paid plan.
- **git** and **Python 3.9 or later** on the computer the assistant
  works on. Many already have both, and your assistant can check for
  you.
- A place to keep your copy that is yours alone: your own machine, or a
  **private** repository. A free GitHub account is enough, and you need
  nothing else about GitHub. Not a folder that iCloud Drive, Dropbox,
  OneDrive or Google Drive keeps in step: those can break it.
  [Where the records are kept](docs/personal-copy.md#where-the-records-are-kept)
  says more.

### Three steps

1. **Make your own copy.** Signed in to GitHub, open
   [Centered on GitHub](https://github.com/four-corner-circle/centered):
   - press the green **Use this template** button near the top right,
     then **Create a new repository**;
   - give it whatever name you would like your system to have. It does
     not have to be called Centered;
   - choose **Private**, then press **Create repository**.

   Use **Use this template**, not the Fork button. A fork of Centered is
   public, so it is the wrong place for anything about you, and Centered
   will not set up in one. You can also keep your copy only on your own
   computer: press **Code**, then **Download ZIP**, unzip it, and open
   that folder with your assistant.
2. **Open your copy with your assistant**, the same way you would open
   any folder or repository with it.
3. **Say "Set me up."** If your assistant doesn't seem to know what that
   means, say "Read AGENTS.md first."

### What happens then

Your assistant checks that your copy is somewhere private. Then it tells
you, once and briefly, what you are accepting: it is an AI and not a
doctor, a lawyer or any other professional, it can be wrong, and you use
Centered and keep your copy private at your own risk.
[The terms](docs/at-your-own-risk.md) have all of it, and nothing is set
up unless you say "I agree".

It asks six short things: what to call the system, your full name (it
goes on the note saved with each change), what to call you, what to call
your assistant, whether skills should keep themselves up to date, and
whether anything may be sent back to the people who make Centered. "ok" takes the usual answer for any of them,
and every one can be changed later just by saying so.

After that there is nothing to learn. You talk, and it keeps track.

Where your assistant can run things on a schedule, Centered also looks
itself over once a day: it mends small slips in how things were kept and
never changes what you said. "Check once a week instead" or "stop
checking by yourself" changes that.

### Just looking?

Centered comes with a small set of invented records, in
`records-sample/`, so you can explore before any of it is about you.
When the assistant asks whether you are ready to start, say "just let me
try it". Ask who Dee is, or what is still open with Dee. Nothing you say
while exploring is kept. When you set up for real, the samples go, so
your own records never sit beside invented ones.

### What works where

Centered is designed to work with any AI assistant, on any device. It has
not yet been tried on every one, so not every part can be promised
everywhere.

| Your assistant can | What works |
|---|---|
| Read and change files in your copy, and run commands | Everything. |
| Read and change files, but not run commands | Your records are kept. Updates and the daily checkup are left out, and the assistant tells you so. |
| Only chat, with no way into your copy | Nothing can be kept, so the assistant should say so and stop. |

Some assistants read `AGENTS.md` by themselves at the start of every
conversation and find Centered without being told. If yours does not, it
tells you the one line to begin with.
[The terms](docs/at-your-own-risk.md#which-assistant-and-which-device)
say what this means for you.

### Later

- **Change your mind** about any of the six answers by saying so.
- **Do something differently.** The skills that come with Centered are
  read-only and change only by update. Ask for what you want changed, and
  it is made as a skill of your own that sits on top.
- **Say how you like things done.** "From now on, always…" is kept beside
  the skill it is about, and no update touches it.
- **Use it from more than one place.** Wherever your assistant can open
  your copy, on your computer, your phone or in the daily checkup, all
  of them work on the same copy. You are never asked to
  save, commit or push.
- **Leave.** Your copy is one repository and nothing is installed
  anywhere else. Delete it, and it is gone. If the daily checkup was set
  up, that is one scheduled task in your assistant app: say "stop
  checking by yourself", or remove it there.

## Help make it better

You do not have to be a developer to improve Centered.
[How to help](docs/how-to-help.md) shows how: you learn a few words, and
your assistant does most of the work.

## How it works

Centered is made of skills: small folders of instructions that an
assistant picks up when what you are doing calls for them. Your copy
holds every published skill from the start, and each stays out of the
way until it is needed.
[How Centered works](docs/how-centered-works.md) explains the whole
design for anyone who wants the details.

## License

Code is open source under the Mozilla Public License 2.0. Skill
instructions and documentation are under Creative Commons BY-NC-SA 4.0:
free to use, adapt and share with credit, but **not for commercial use
without permission**.

If you see a commercial opportunity, we would like to hear from you:
**charles@fourcornercircle.com**.

[`LICENSE.md`](LICENSE.md) has the details.

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](LICENSE.md).
