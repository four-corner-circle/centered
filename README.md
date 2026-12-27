<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/4cc-logo-white-512.png">
  <img width="80" height="80" src="docs/images/4cc-logo-black-512.png" alt="4C²">
</picture>

# 4C² Centered

Executive-function support for neurodivergent people. You talk to an AI
assistant the way you would jot a note, and it remembers the tasks,
people, plans and interests, privately, in files that stay yours. You
don't have to hold it all in your head.

It is the reference implementation of the 4C² System, the support a person
builds for their practice of The 4C² Method. Your own instance, with your
assistant in it, is a cognitive prosthetic for executive function, which
you design, fit and refit for yourself. Centered was built by a person with
AuDHD, developed through that lens, and shared so anyone can use it.

If you would like to use Centered, begin at
[centered.fourcornercircle.com](https://centered.fourcornercircle.com).
This page goes further into how it is set up and what it needs.

Centered is in pre-release: things may change, [the terms](docs/at-your-own-risk.md)
are a first draft, and it is meant for adults deciding for themselves.

[The timeline](https://github.com/orgs/four-corner-circle/projects/1)
shows where Centered is and where it is going. It holds only the big
things, each under Open, Started or Done, with a lane for Centered and
one for its plugin for Obsidian. It is a plan, which can change, and
not a promise.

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
  provides it, under its own terms. [The privacy policy](docs/privacy.md)
  says what is kept, where, and every way anything can leave your instance.
- **It works with the assistant you choose.** Centered is built from
  skills in the open [Agent Skills](https://agentskills.io/) format, so
  the same skills can work on many assistants. Your records are plain
  text in a repository of your own, so if you move to another assistant,
  they come with you.

## The method

Centered is how you put The 4C² Method into practice. 4C² is said
"four-see-squared".
Your energy, measured in time and attention, goes into four corners:
Organize, Build, Craft and Recover. The method keeps them in balance,
with Recover level with the rest, because your energy rises from
balance, never from pushing harder. A circle is a place you go with your
assistant: the First Circle settles you into the day, a circle at any
time brings you back to center, and the Last Circle closes out the day.
None of them is ever due, late or missed.

[The 4C² Method](docs/the-method.md) explains it in a few minutes, and
[fourcornercircle.com](https://fourcornercircle.com) has the method in
full.

## Get started

Centered is the tool, and what it keeps for you is yours. The two are
never in the same place: Centered comes to your assistant, and your
records go in a **private repository of your own**, which is where you
work.

There are two ways to have Centered:

- **The plugin, which we recommend.** Your assistant's app installs
  Centered as a plugin and brings its updates.
- **A clone of this repository,** if you would rather not use the
  plugin, whatever your reason. You clone Centered to your own computer,
  and that clone is the tool. Nothing of yours is ever kept in it.

Either way, what is yours is the same: a private repository of your
own, where everything is stored. Some of it is hidden: one folder,
`.centered`, holds your records and the rest of what makes Centered
work for you. Some of it can be seen: a welcome page for you, a page
for your assistant, and what you will want to open yourself, such as
your writing. Anything else you keep in that repository is your own,
and Centered leaves it alone.
[The two ways](docs/personal-instance.md#the-two-ways) sets them side by
side.

Keep that repository **private, on GitHub**: that is where Centered is
made and tested. Anywhere else, such as a drive or a server of your own,
or another host, is not something we take into account as Centered
changes, so it may stop working at any point. Setup does not begin
where your records would be on one computer and nowhere else, and a
folder that iCloud Drive, Dropbox, OneDrive or Google Drive keeps in
step is no place for them at all.
[Where the records are kept](docs/personal-instance.md#where-the-records-are-kept)
says more.

### What you need

- An AI assistant app that can **run commands** in a folder and, for
  the recommended way, **install plugins**. One that can may need a
  paid plan.
- **git** and **Python 3.9 or later** on the computer the assistant
  works on. Many already have both, and your assistant can check for
  you.
- A free **GitHub** account. You need nothing else about GitHub: your
  assistant makes the private repository for your records, or shows you
  how.

### The recommended way: three steps

1. **Add the plugin to your assistant's app.** It is published from
   this repository, `four-corner-circle/centered`. In Claude Code, for
   example, type these two lines:

   ```
   /plugin marketplace add four-corner-circle/centered
   /plugin install centered@four-corner-circle
   ```

   Then type `/plugin`, open **Marketplaces**, choose
   **four-corner-circle** and turn on auto-update, so that Centered's
   updates arrive by themselves: Claude Code leaves that off for a
   marketplace like this one until you turn it on. If you use Centered
   in more than one app, do this in each. Other apps that take
   plugins have their own way to add one from a GitHub repository and
   keep it up to date, and your assistant can tell you how in yours.
2. **Open a folder with your assistant:** an empty one, or a private
   repository of your own that you would like Centered in.
3. **Say "Set me up."** Your assistant sets up there. If the folder is
   not in a private repository yet, it offers to make one on your
   GitHub first.

### With a clone: three steps

You need the same, apart from the plugins: your assistant reads and
changes files, and runs commands, on the computer the clone is on.

1. **Clone Centered to your computer,** somewhere it can stay:

   ```
   git clone https://github.com/four-corner-circle/centered.git
   ```

   That folder is the tool. Centered will not set up inside it, so
   nothing of yours can end up there.
2. **Open a folder of your own with your assistant:** an empty one, or
   a private repository of yours. This is where you work from now on,
   not the clone.
3. **Say where Centered is, and "set me up":** for example, "Read
   AGENTS.md in the centered folder in my home folder, and set me up."
   Your assistant sets up there, and offers to make a private
   repository on your GitHub first if the folder is not in one.

From then on your own repository says where Centered is. To update
Centered, run `git pull` in the clone, or ask your assistant to.

A clone goes without what only a plugin brings. Your app does not
update Centered for you, and no guard checks each command before your
assistant runs it. The skills keep your records private either way.
[With a clone](docs/personal-instance.md#with-a-clone) has the rest.

### What happens then

Your assistant checks that your instance will be somewhere private. Then it
tells you, once and briefly, what you are accepting: it is an AI and not
a doctor, a lawyer or any other professional, it can be wrong, and you
use Centered and keep your instance private at your own risk.
[The terms](docs/at-your-own-risk.md) have all of it, and nothing is set
up unless you say "I agree".

Then it asks five short things, one at a time: what to call you, your
full name (it goes on the note saved with each change), what to call
the system, what to call your assistant, and whether anything may be
sent back to the people who make Centered. You can leave either name
out, "the usual for the rest" takes the usual answer wherever there is
one, and every one can be changed later just by saying so. Nothing is
decided for you: each is asked, or settled by something you said.

After that there is nothing to learn. You talk, and it keeps track.
Setup leaves a short welcome page, `README.md`, at the top of your
repository, for the day you want a reminder of how.

Where your assistant can run things on a schedule, Centered also looks
itself over once a day: it mends small slips in how things were kept and
never changes what you said. "Check once a week instead" or "stop
checking by yourself" changes that.

### Just looking?

Centered comes with a small set of invented records, in
`records-sample/`, so you can explore before any of it is about you.
Say "just let me try it" in place of "Set me up", or whenever the
assistant asks whether you are ready to start. It takes no repository
and no agreement, only a folder. Ask who Dee is, or what is still open
with Dee. Nothing you say while exploring is kept. When you set up for
real, the samples go, so your own records never sit beside invented
ones.

### What works where

Centered is designed to work with any AI assistant, on any device. It has
not yet been tried on every one, so not every part can be promised
everywhere. [Support](SUPPORT.md) says what help to expect.

| Your assistant can | What works |
|---|---|
| Install plugins, read and change files, and run commands | Everything, the recommended way. |
| Read and change files and run commands, but not install plugins | Everything but what only a plugin brings, with a clone. |
| Run commands, but not send anything to GitHub | What you have can be read, and what is new stays in that folder. The assistant says so before it keeps anything, and which kind of setting to look for. |
| Read Centered's skills and change files in your repository, but not run commands | Your records are kept, by hand. The daily checkup is left out, and the assistant tells you so. |
| Only chat, or open your repository where Centered is not | Nothing can be kept, so the assistant should say so and stop. |

The plugin tells your assistant where to begin, at the start of every
conversation. With a clone, the `AGENTS.md` at the top of your
repository does: most assistants read it by themselves and find
Centered without being told. If yours does not, begin with "Read
AGENTS.md".
[The terms](docs/at-your-own-risk.md#which-assistant-and-which-device)
say what this means for you.

### Later

- **Change your mind** about any of your answers by saying so.
- **Do something differently.** The skills that come with Centered
  change only by update. Ask for what you want changed, and it is made
  as a skill of your own that sits on top.
- **Say how you like things done.** "From now on, always…" is kept beside
  the skill it is about, and no update touches it.
- **Go straight to a skill** by its name, when you like: with the
  plugin, `/centered:circle` for a circle in Claude Code, and `/circle`
  in most other apps. Saying what you want works just as well,
  everywhere.
- **Use it from more than one place.** Wherever your assistant can open
  your repository, on your computer, your phone or in the daily
  checkup, all of them work on the same records, through GitHub.
  Centered has to be in each place too: add the plugin in each app you
  use, or keep a clone on each computer. You are never asked to save,
  commit or push.
- **Keep other things beside it.** Notes, a journal, anything you like
  can live in the same repository. Centered leaves them as they are,
  and saves them when you say so.
- **Open what you write with any app.** Your records are in Centered's
  hidden folder, out of your way. What you write is in plain sight
  beside it, in a folder named `Writing`: one plain file for each
  piece, such as `Writing/Poems/The Kiln.md`. Name the folders another
  way, or keep one kind of writing somewhere else, by saying so.
- **Leave.** What Centered kept for you is in your own repository.
  Delete the repository, and remove the plugin from your app or delete
  the clone, and it is gone. To keep the repository for other things,
  delete its `.centered` folder instead: the repository's history still
  holds your records then. If the daily checkup was set up, that is one
  scheduled task in your assistant app: say "stop checking by
  yourself", or remove it there.

## Help make it better

You do not have to be a developer to improve Centered.
[How to help](docs/how-to-help.md) shows how: you learn a few words, and
your assistant does most of the work.

A fault, or an idea that is ready, goes in an
[issue](https://github.com/four-corner-circle/centered/issues).
A question, or an idea to talk over first, goes in
[Discussions](https://github.com/four-corner-circle/centered/discussions).
[`CONTRIBUTING.md`](CONTRIBUTING.md) says where each thing goes, and
[`SECURITY.md`](SECURITY.md) how to report a security fault privately.
[`ACCESSIBILITY.md`](ACCESSIBILITY.md) says what has been tried with
assistive tools, and how to tell us about a barrier.

You can also support the work on
[Patreon](https://patreon.com/four_corner_circle), or through GitHub
Sponsors, with the Sponsor button on
[Centered's page on GitHub](https://github.com/four-corner-circle/centered).

## How it works

Centered is made of skills: small folders of instructions that an
assistant picks up when what you are doing calls for them. The plugin,
or a clone, carries every published skill, and each stays out of the
way until it is needed.
[How Centered works](docs/how-centered-works.md) explains the whole
design for anyone who wants the details.

## License

Code is open source under the Mozilla Public License 2.0. Skill
instructions and documentation are under Creative Commons BY-NC-SA 4.0:
free to use, adapt and share with credit, but **not for commercial use
without permission**. The 4C² logo is our own, and under
neither license.

If you see a commercial opportunity, we would like to hear from you:
**charles@fourcornercircle.com**.

[`LICENSE.md`](LICENSE.md) has the details.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](LICENSE.md).
