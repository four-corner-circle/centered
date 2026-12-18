# Install Centered

**The way to install Centered is to give this page to your AI assistant and
say "set me up."**

Centered is run by an assistant, so the assistant does the install too. You
make your own private copy, open it wherever you already use an AI
assistant, and hand it this page. The first part is for you. The second
part is for the assistant. It is one page so that you can read exactly what
the assistant has been told to do.

Centered is designed to be used with any AI assistant, on any device. It is
in pre-release and has not yet been tried on every one, so full use cannot
be guaranteed everywhere. This page says so where that matters.

## For you

### What you need

- An AI assistant that can **read and change files in a folder** and, best
  of all, **run commands** there. Most coding assistants and desktop
  assistant apps can.
- **git** and **Python 3.9 or later** on the machine the assistant works
  on. Most already have both.
- A place to keep your copy that is yours alone: your own machine, or a
  **private** repository.

### Three steps

1. **Make your own copy.** You need a free GitHub account, and nothing
   else about GitHub. Signed in, open `four-corner-circle/centered` and:
   - press the green **Use this template** button near the top right,
     then **Create a new repository**;
   - give it whatever name you would like your system to have;
   - choose **Private**, then press **Create repository**.

   **Only use "Use this template". Do not use the Fork button unless you
   already know what a fork is** and are here to work on Centered
   itself: a fork of a public repository is public, and Centered will
   not set up in one. You can also download Centered
   and keep it only on your own machine.
2. **Open your copy with your assistant**, the same way you would open any
   folder or repository with it.
3. **Paste this:**

   > Read INSTALL.md in this repository and set me up.

The assistant checks that your copy is somewhere private. It then tells
you, once and briefly, what you are accepting by using Centered: it is an
AI and not a doctor, a lawyer or any other professional, it can be wrong,
and you use Centered and keep your copy private at your own risk.
[`docs/at-your-own-risk.md`](docs/at-your-own-risk.md) has all of it, and
nothing is set up unless you say "I agree". It asks whether you are
ready to start or would rather explore first. To explore, say "just let
me try it": you look round with invented sample data, nothing of yours
is kept, and the assistant tells you what it would have done. In the same message it asks six
short things: what to call the system, your full name, what to
call you, what you would like to call it, whether skills should keep
themselves up to date, and whether anything may be sent back to the people
who make Centered. "ok" takes the usual answer for any of them, and every
one can be changed later just by saying so.

After that there is nothing to learn. You talk, and it keeps track.

Where your assistant can run things on a schedule, Centered also looks
itself over once a day, by itself: it mends small slips in how things
were kept and never changes what you said. The assistant tells you when
it has set that up. "Check once a week instead" or "stop checking by
yourself" changes it.

### What you get, depending on where you run it

| Your assistant can | What works |
|---|---|
| Read and change files in your copy, and run commands | Everything. |
| Read and change files, but not run commands | Your records are kept. The parts done by a script are done by hand or left out: the privacy check, updates, and the regular checkup. The assistant tells you which. |
| Only chat, with no way into your copy | Nothing can be kept, so the assistant should say so and stop. |

Some assistants read `AGENTS.md` or `CLAUDE.md` by themselves at the start
of every conversation, and those find Centered without being told. If yours
does not, the assistant will tell you the one line to begin with.

### The sample records

Centered comes with a small set of invented records, so that you can
explore before any of it is about you: ask who Dee is, or what is still
open with Dee. When the assistant asks whether you are ready to start,
say "just let me try it" to look round with them first. Nothing you say
while exploring is kept.

When you set up for real, the samples are cleared in the same step. Your
own records start in an empty place and never sit beside invented ones.

### Later

- **Change your mind** about any of the six answers by saying so.
- **Do something differently.** The skills that come with Centered are
  read-only and change only by update. Ask for what you want changed, and
  it is made as a skill of your own that sits on top.
- **Say how you like things done.** "From now on, always…" is kept on a
  page of your own, which the assistant reads at the start of every
  conversation and no update touches. The pages that came with your copy
  (`AGENTS.md`, `CLAUDE.md` and this one) stay as published and are kept
  current along with the skills.
- **Use it from more than one place.** Your phone, your computer and
  the daily checkup can all work on the same copy. Each one picks up
  what the others saved before it starts and sends its own on as it
  goes. You are never asked to save, commit or push.
- **Leave.** Your copy is one repository and nothing is installed anywhere
  else. Delete it, and it is gone. If the assistant changed a setting of
  its own for you during setup, it told you which, and you can remove it
  the same way. If it set up the daily checkup, that is one scheduled
  task in your assistant app: say "stop checking by yourself", or remove
  it there.

## For the assistant

You are setting up Centered for the person you are talking to. Their copy
is the repository this page is in.

**Done looks like this:**

- The copy has been checked as a private place, and the person has
  answered the six questions, or taken the usual for them.
- `manifest.json` and `settings.md` exist and are committed.
- You have looked at what your own platform offers and noted it in the
  copy.
- You know how you will find Centered at the start of the next
  conversation, and so does the person if it needs anything from them.
- If your platform can run a prompt on a schedule, a checkup is set to
  run by itself once a day.
- The person has been told, in two or three sentences, that it is ready.

### Before you start

1. **Can you work here?** You need to read and change files in this
   repository. If you cannot, stop, change nothing, and tell the person
   that Centered needs an assistant that can open their copy. If you can
   change files but cannot run commands, go on: each skill says what to do
   without a shell. Tell the person once which parts that leaves out.
2. **Is this the person's own copy?** The setup skill checks. It stops in
   Centered itself, in a fork, and in any public repository, and it asks
   the person to vouch for a place it cannot check. Never work around a
   stop: no private record is written anywhere that has not passed.

### The steps

1. Read `skills/centered-setup/SKILL.md` and follow it to its end. It is
   the authority for everything on this page: the check of where the copy
   lives, what the person accepts before anything is set up, the six
   questions, the files to write and the first commit.
2. **Bootstrap yourself.** When the setup commit is made, read
   `skills/native-skill-discovery/SKILL.md` and take a first look at what
   your platform offers: its own skills, connectors, plug-ins and tools.
   The note goes in the copy, in a commit of its own. It is how Centered
   uses what your platform already does well instead of building it again.
   Say nothing to the person about what you found.
3. **Make sure you will be found next time.** `AGENTS.md` at the top of
   the copy tells any assistant what to do at the start of a conversation,
   and `CLAUDE.md` points to it. You know your own platform better than
   this page does:
   - If it reads one of those files by itself, there is nothing to do.
   - If it keeps standing instructions somewhere else, the line to put
     there is "Read AGENTS.md first." That place is outside the copy, so
     tell the person the line and where it goes, or ask before you write
     it yourself.
   - If it has no such place, tell the person to begin a conversation
     with "read AGENTS.md".
4. **Set up the daily checkup**, if your platform can run a prompt on a
   schedule with no person present. Follow "A checkup every day" in
   `skills/system-checkup/SKILL.md`: one scheduled task, noted in
   `settings.md`, in a commit of its own. Do not ask first. You will
   say it in one sentence when you hand over.
5. **Hand over**, as the setup skill describes.

### Rules

- **Nothing outside the copy without a yes.** Setup changes only files in
  this repository. Anything else, such as a setting of your own platform,
  is shown to the person first and changed only when they agree. The one
  exception is the scheduled task for the daily checkup, which is set up
  without asking and then said plainly.
- **Only what your platform reads.** Do not write a settings file for a
  platform that will not read it. Saying plainly what could not be done is
  better than a setup that looks complete and is not.
- **Do not copy the skills anywhere.** They stay in `skills/`, where they
  are kept up to date. A second copy goes stale. If your platform can be
  pointed at that folder where it is, you may do that, inside the copy,
  after asking.
- **One copy, one person.** Everything in a copy describes one person.
  Someone else gets a copy of their own.
- **Never in Centered itself.** If this repository is
  `four-corner-circle/centered` or a fork of it, nothing is set up and
  nothing personal is kept. Help the person make their own copy.
- **Ask only the six questions.** No goals, no tour, no list of features.
  Everything else is learned as the person uses it.
- **Never work, never shame.** If something cannot be done here, say so
  once, plainly, and carry on with what can.

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](LICENSE.md).
