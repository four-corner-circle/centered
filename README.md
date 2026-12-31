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
you design, fit and refit for yourself. 4C² Centered was built by a person
with AuDHD (autism and ADHD together), developed through that lens, and
shared so anyone can use it.

If you would like to use 4C² Centered, begin at
[centered.fourcornercircle.com](https://centered.fourcornercircle.com).
This page goes further into how it is set up and what it needs.

4C² Centered is in pre-release: things may change,
[the terms](docs/at-your-own-risk.md) are a first draft, and it is meant for
adults deciding for themselves.

[The timeline](https://github.com/orgs/four-corner-circle/projects/1)
shows where 4C² Centered is and where it is going. It holds only the big
things, each under Open, Started or Done, with a lane for 4C² Centered
and one for its plugin for Obsidian. It is a plan, which can change, and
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
  warnings. At most there is a gentle nudge.
- **Your data is private and yours.** Everything is kept as plain text
  that you can read without 4C² Centered. Nothing is shared unless you
  ask for it or say yes to it. What you say to your assistant is still
  handled by the company that provides it, under its own terms. [The
  privacy policy](docs/privacy.md) says what is kept, where, and the ways
  anything can leave your instance.
- **It is not tied to one assistant.** 4C² Centered is built from
  skills in the open [Agent Skills](https://agentskills.io/) format, so
  the same skills can work on many assistants. Your records are plain
  text in a repository of your own, so if you move to another assistant,
  they come with you.

## The method

4C² Centered is how you put The 4C² Method into practice. 4C² is said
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

4C² Centered is the tool, and what it keeps for you is yours. The two
are never in the same place: 4C² Centered comes to your assistant, and
your records go in a **private repository of your own**, which is where
you work.

There is one way to have 4C² Centered: **the plugin**. Your assistant's
app installs 4C² Centered as a plugin and brings its updates, one with
each [release](https://github.com/four-corner-circle/centered/releases),
whose notes say what changed.
[The plugin](docs/personal-instance.md#the-plugin) sets out how it
works.

What is yours is a private repository of your own, where everything is
stored, but for a little that your app keeps, such as a reminder you
asked for. Some of it is hidden: one folder, `.centered`, holds your
records, your settings and any skills of your own, and the commands that
call a skill by its name go in two hidden folders beside it, where apps
look for them. Some of it can be seen: a welcome page for you and a page
for your assistant, where you had none of your own, and what you will
want to open yourself, such as your writing. Anything else you keep in
that repository is your own, and 4C² Centered leaves it alone, but for
lines it adds to a `.gitignore` there.

Where your app runs the plugin's hooks, small programs that start by
themselves, your assistant will not do a few things there, even when you
ask: change the pages at the top of that repository that an assistant
reads first, such as `AGENTS.md`, make a repository public, make a gist,
which is a note on GitHub that anyone with its link can read, or switch
off what keeps your instance private.
[What the plugin brings](docs/personal-instance.md#what-the-plugin-brings)
lists all of them, and you can still do any of them yourself.

Keep that repository **private, on GitHub**: that is where 4C² Centered is
made and tested. You do not need that to begin:
[What happens then](#what-happens-then) says where your records are until
it is there. Anywhere else, such as a drive or a server of your own,
or another host, is not something we take into account as 4C² Centered
changes, so it may stop working at any point. Keep the repository out
of any folder that iCloud Drive, Dropbox, OneDrive or Google Drive keeps
in step: 4C² Centered does not look for one, and such a service can
break the repository.
[Where the records are kept](docs/personal-instance.md#where-the-records-are-kept)
says more.

### What you need

To begin:

- An AI assistant app that can **install plugins** and **run commands**
  in a folder. One that can may need a paid plan.
- **git** and **Python 3.9 or later** on the computer the assistant
  works on. Many already have both, and your assistant can check for
  you.

To keep what you have, you also need a free **GitHub** account, and one
private repository there. That is the home that lets your records be
there in your next conversation, and on your other devices. Your
assistant offers that step once you have started, and is with you for it.
Until then, come back to the same chat, or the same folder, each time:
[it is all in that one place](#what-happens-then).

### Three steps

1. **Add the plugin to your assistant's app.** It is published from
   this repository, `four-corner-circle/centered`. If your app keeps
   plugins in the account you sign in with, add it there, so that your
   phone can have it too. In Claude, for example, on the web or in its
   desktop app: open **Plugins**, which may be under **Customize**,
   choose **Add**, then **Add marketplace**, and enter
   `four-corner-circle/centered`. Then add 4C² Centered from the plugins
   it shows, and turn on **Sync automatically** for that marketplace, so
   that 4C² Centered's updates arrive by themselves. Claude Code then
   has it as well, wherever you sign in to it with that account.

   Or add it on one computer only. In Claude Code, for example, type
   these two lines:

   ```
   /plugin marketplace add four-corner-circle/centered
   /plugin install centered@four-corner-circle
   ```

   Then type `/plugin`, open **Marketplaces**, choose
   **four-corner-circle** and turn on auto-update, which Claude Code
   leaves off for a marketplace like this one until you turn it on.
   4C² Centered is then on that computer, and not on your phone or in
   the cloud.

   Other apps that take plugins have their own way to add one from a
   GitHub repository and keep it up to date, and your assistant can tell
   you how in yours. If yours asks for a branch, give it `release`,
   which is where each release goes.
2. **Start a conversation with your assistant.** Anywhere will do. If
   you want 4C² Centered in a private repository you have, start it
   there.
3. **Say "Set me up."**

If you set 4C² Centered up earlier from a clone of this repository,
4C² Centered now comes as a plugin: step 1 adds it, and your records
stay exactly as they are.

### What happens then

Where you already use 4C² Centered, nothing is asked: you go on from
there. Elsewhere your assistant welcomes you and tells you, once and
briefly, what you are accepting: it is an AI and not a doctor, a lawyer
or any other professional, it can be wrong, and you use 4C² Centered and
keep your instance private at your own risk.
[The terms](docs/at-your-own-risk.md) have all of it, and nothing is set
up unless you agree.

Then it asks five short things, one at a time: what to call you, your
full name (it goes on the note saved with each change, and on your own
record among the people in your life), what to call the system, what
to call your assistant, and whether anything may be sent back to the
people who make 4C² Centered. You can leave either name out, "the usual
for the rest" takes the usual answer wherever there is one (what to
call the system is still asked in an empty repository you named
yourself), and every one can be changed later just by saying so. Each
of the five is asked, or settled by something you said. If two replies
leave one open, your assistant goes with the usual, or leaves the name
out, and says so. A few more choices start without a question and are
on your settings page, such as how much 4C² Centered speaks first, the
daily checkup and your time zone.

Then you are set up, right where you are, and you start using it. One
step is still to come, whenever you are ready: a private home for your
records on GitHub. **Until your GitHub sync is up and running, all of it
is in one place:** only in that one chat, in an app whose chats each have
a machine of their own, or only in a folder on your own computer. So come
back to that same chat, or start in that same folder, until then.

Your assistant offers that step once a few things are kept, or when you
are about to go. It takes a free GitHub account. Your assistant makes
the private repository, named after what you called the system, or gives
you a link with everything filled in, and you press one button. If you
have one already that only you can open, say so: it goes there, beside
what is in it. "Not now" is fine, and it is brought up again when it
helps.

If you began in a private repository of your own that is already kept
somewhere, such as on GitHub, it is used, and, where it holds other
things, only if you say so. A public one is never used. Where your
assistant cannot see that yours is private, it asks you to check, and to
say that it is, and that only you can open it.

After that there is nothing to learn. You talk, and it keeps track.
Where your repository has never had a `README.md`, setup leaves a
short welcome page of that name at its top, for the day you want a
reminder of how. One you already have stays as it is.

Where your assistant can run things on a schedule, and 4C² Centered is
there when they run, 4C² Centered also looks itself over once a day: it
mends small slips in how things were kept and never changes what you
said. "Check once a week instead" or "stop checking by yourself" changes
that.

### Just looking?

4C² Centered comes with a small set of invented records, in
`records-sample/`, so you can explore before any of it is about you.
Say "just let me try it" in place of "Set me up", or at any point before
you are set up. It takes no repository and no agreement, only a folder.
Ask who Dee is, or what is still open with Dee. Nothing you say while
exploring is kept. When you set up for real, the samples go, so your own
records never sit beside invented ones.

### What works where

4C² Centered is designed to work with any AI assistant whose app can
install a plugin, on any device. It has not yet been tried on every one,
so not every part can be promised everywhere. [Support](SUPPORT.md) says
what help to expect.

| Your assistant can | What works |
|---|---|
| Install plugins and run their hooks, read and change files, and run commands | Everything, with the daily checkup where the app can also run things on a schedule and 4C² Centered is there when they run. |
| Do all of that but run a plugin's hooks, as in some chats | Your records are kept the same way. The plugin runs nothing by itself there: your assistant looks up for itself what it is otherwise told as a conversation begins, and its instructions alone keep your instance private. |
| Read and change files and run commands, but not install plugins | 4C² Centered is not offered there yet. |
| Run commands, but not send anything to GitHub | You can begin there too: what you keep is only in that one chat, or in the folder on your own computer, and the setting that is in the way comes up with the step on GitHub. Where your records are on GitHub already, what you have can be read, and what is new stays in that folder. Where your app makes a new folder for each conversation, it is gone when the conversation ends. The assistant says so before it keeps anything, and which kind of setting to look for. |
| Read 4C² Centered's skills and change files in your repository, but not run commands | Your records are kept, by hand. The daily checkup is left out, and the assistant tells you so. |
| Only chat, or open your repository where 4C² Centered is not | Nothing can be kept, so the assistant should say so. |

Once you are set up, the plugin tells your assistant where to begin as
each conversation in your repository starts, where your app runs a
plugin's hooks. The `AGENTS.md` that setup puts at the top of your
repository does too, where you had none of your own: most assistants
read it by themselves and find 4C² Centered without being told, where
you have added the plugin. If yours does not, begin with "Read
AGENTS.md".
[The terms](docs/at-your-own-risk.md#which-assistant-and-which-device)
say what this means for you.

### What it runs, and what it sends

4C² Centered is skills, which your assistant reads, and small programs
in Python, which it runs to keep your records. Git runs one of them by
itself, in each place you use your instance: it checks your settings
page before a commit that changes it. Where your app runs a plugin's
hooks, two more run by themselves:

- **As a conversation begins,** one brings your instance up to date with
  its repository, sends on what was saved and had not gone yet, and
  tells your assistant where things are.
- **Before each thing your assistant does with a tool,** a command, a
  change to a file or a call to a connected app, one refuses the few
  that would undo what keeps your instance private.

What is sent, in short:

- **Your records** go to your own private repository on GitHub, or
  wherever you chose, as each change is made. Until it has that home,
  they stay where you began.
- **A usage report,** numbers on which skills were used, goes to us once
  a month, and only if you say yes. Nothing from your records is in it.
- **A fault, an idea or a skill** goes to this public repository, only
  when you say to send it.
- **What you ask for,** such as a message to someone, goes where you
  say, by your app's own tools.

4C² Centered needs no key, and no account to begin. The only one it
takes, to keep what you have, is yours on GitHub.
[The privacy policy](docs/privacy.md) has the whole list, and
[What a usage report looks like](docs/usage-report.md) shows one.

### Later

- **Change your mind** about any of your answers by saying so.
- **Do something differently.** The skills that come with 4C² Centered
  change only by update. Ask for what you want changed, and it is made
  as a skill of your own that sits on top. The five skills that keep
  your instance private and in step are the exception: they are only
  ever used as published.
- **Say how you like things done.** "From now on, always…" is kept beside
  the skill it is about, and an update never writes over it. If
  4C² Centered comes to do the same by itself, the checkup puts your line
  away.
- **Go straight to a skill** by its name, when you like:
  `/centered:circle` for a circle in Claude Code. Other apps that offer
  commands have their own way to call a plugin's skill by its name, and
  your assistant can tell you how in yours. A skill you have only just
  begun to use may not be in your app's list until your next
  conversation. Saying what you want works just as well, everywhere.
- **Use it from more than one place,** once your records are on GitHub.
  Wherever your assistant can open your repository, on your computer,
  your phone or in the daily checkup, all of them work on the same
  records, through GitHub.
  4C² Centered has to be in each place too. Added to the account you
  sign in with, it can go with you wherever you sign in to your app.
  Added on one computer, it is on that computer only:
  [step 1](#three-steps) says how to add it to your account. Where your
  app keeps no plugins in an account, add it on each device. You are
  never asked to save, commit or push.
- **On your phone or in the cloud,** a new conversation may begin with
  nothing of yours open. Ask for your repository by name first, the
  place your records are in: until it is open, nothing is kept. If it is
  not on GitHub yet, go back to the chat or the folder you began in.
- **Keep other things beside it.** Notes, a journal, anything you like
  can live in the same repository. 4C² Centered leaves them as they are,
  and saves them when you say so. Where one that is changed and not
  saved yet holds up what you changed in another place, your assistant
  says so and offers to save it.
- **Open what you write with any app.** Your records are in
  4C² Centered's hidden folder, out of your way. What you write is in
  plain sight beside it, in a folder named `Writing`: one plain file for
  each piece, such as `Writing/Poems/The Kiln.md`. Name the folders
  another way, or keep one kind of writing somewhere else, by saying so.
- **Leave.** What 4C² Centered kept for you is in your own repository:
  where it is kept, on GitHub, and whole in the folder in each place
  you used it from. Delete it on GitHub and in each of those folders,
  and remove the plugin wherever you added it, and it is gone, but for
  anything you asked to have kept somewhere else: a repository for your
  writing, or your days on a calendar. To keep the repository for other
  things, delete its `.centered` folder instead, and then the
  `AGENTS.md` that 4C² Centered wrote at its top, which tells an assistant
  that your instance is there.
  [What a person's repository holds](docs/personal-instance.md#what-a-persons-repository-holds)
  lists what else 4C² Centered wrote beside it. The repository's history
  still holds your records then. If the daily checkup was set up, that
  is one scheduled task in each assistant app that runs one: say "stop
  checking by yourself" in each, or remove it there. What you said to
  your assistant is still handled by the company that provides it, a
  reminder you asked for stays in your app until you remove it, and
  anything you posted to 4C² Centered stays there, where anyone can read
  it.

## Help make it better

You do not have to be a developer to improve 4C² Centered.
[How to help](docs/how-to-help.md) shows how: you learn a few words, and
your assistant does most of the work.

A fault, or an idea that is ready, goes in an
[issue](https://github.com/four-corner-circle/centered/issues).
A question, or an idea to talk over first, goes in
[Discussions](https://github.com/four-corner-circle/centered/discussions),
where anyone can read it: leave out anything from your records.
[`CONTRIBUTING.md`](CONTRIBUTING.md) says where each thing goes, and
[`SECURITY.md`](SECURITY.md) how to report a security fault privately.
[`ACCESSIBILITY.md`](ACCESSIBILITY.md) says that nothing has been tested
formally with assistive tools yet, what is known to get in the way, and
how to tell us about a barrier.

You can also support the work on
[Patreon](https://patreon.com/four_corner_circle), or through GitHub
Sponsors, with the Sponsor button on
[4C² Centered's page on GitHub](https://github.com/four-corner-circle/centered).

## How it works

4C² Centered is made of skills: small folders of instructions that an
assistant picks up when what you are doing calls for them. The plugin
carries every published skill, and each stays out of the way until it
is needed.
[How 4C² Centered works](docs/how-centered-works.md) explains the whole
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
