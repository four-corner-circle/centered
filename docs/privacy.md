# Privacy policy

4C² Centered keeps track of your life for you, in plain-text files, in an
instance that is yours. This page says what it keeps, where it keeps it, who
can see it, and every way anything can leave your instance. It covers
Centered, whether you have it as a plugin or as a clone of its
repository: its skills and scripts, and this website.

"We" and "us" mean Four-Corner Circle (4C²), who make Centered. "You" means
the person using an instance of it. This version is dated 30 December 2026.
Centered is in pre-release, and so is this page: like
[the terms](at-your-own-risk.md), it has not yet been reviewed by a
lawyer.

The short version: **what you tell Centered stays in your own instance. We
cannot see it, and nothing is sent to us unless you say so.** What you
say to your assistant is also handled by the company that provides it,
under that company's own privacy policy.

## What Centered keeps

- **What is worth keeping from what you tell your assistant:** your
  tasks, plans and projects, the people in your life, your interests,
  what you write, how your days go, and how you like Centered to work
  for you.
- **Your answers when your instance was set up,** such as what to call you
  and your assistant, in `settings.md` and `manifest.json`.
- **A note with each change,** saved in your instance's history, saying what
  changed and which skill changed it, under the name you gave.

Each is a plain-text file you can read, change or delete, yourself or by
asking your assistant. It is used only to help you: your assistant reads
it to answer, remind and suggest as you ask. Centered keeps no
transcript of your conversations, only what is worth keeping from them.

## Where it is kept

Everything is stored in a private repository of your own.

- **Some of it is hidden.** Your records, and the rest of what makes
  Centered work for you, are in one folder there, `.centered`, which
  most lists of files leave out.
- **Some of it can be seen.** What you will want to open yourself, such
  as your writing, is kept beside that folder, in plain sight.

Hidden means out of your way, and no more than that: whoever can open
the repository can open all of it.

Your assistant works in that repository wherever you use it, and keeps
it in step with its home on GitHub, which is where Centered is made and
tested to be kept. Centered itself is kept apart from your repository,
and nothing of yours is kept with it. When your instance is set up, your
assistant checks that the place is private, and Centered tries to stop
your records going anywhere public. It cannot guarantee that, and
keeping your accounts and devices secure is up to you, as
[the terms](at-your-own-risk.md#privacy-and-security) say.

GitHub keeps your repository under its own terms and its
[privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).

## How long it is kept

For as long as you keep your instance. Its history keeps earlier versions of
each file, so something you change or delete can still be found there.
Deleting your instance, and its repository, removes all of it. We hold none
of it, so there is nothing for us to delete.

## Who can see it

- **You,** and anyone you let into your repository or your devices.
- **Your assistant, while you use it.** It reads and writes your instance to
  do what you ask. What you say to it, and what it reads from your instance,
  is handled by the company that provides it, under that company's
  terms and privacy policy, not ours. If you use Claude, that is
  [Anthropic's privacy policy](https://www.anthropic.com/legal/privacy).
  Read the one that applies to you.
- **Not us.** We cannot see your instance. Centered has no account with us,
  no advertising and no tracking, and it counts how it is used only if you
  say yes to usage reports. We have nothing from your instance but what
  you send us or say may be sent, and we never sell anything of yours.

## Your assistant's own memory

Some assistants keep a memory of their own about you, and your past
chats with them. Centered does not look in either, and copies nothing
from them. It keeps what it needs in your records, and asks your
assistant to put no more in its own memory than a note of where to find a
thing there. What your assistant remembers by itself is up to the company
that provides it, under that company's privacy policy.

Two things are kept in your assistant's app, because only the app can do
them. When you ask to be reminded of something on a day, and the app can
ring a reminder, your assistant sets one there in your own few words for
the thing, and puts nothing else from your records in it. Where a
checkup runs by itself, the app keeps its schedule and the few words
that start each run, which name your repository. The app keeps both
under its company's privacy policy, and may go on keeping them for a
time after you delete them.

## Every way Centered sends anything

Your assistant reads your instance as it works, as said above. Apart from
that, these are the only ways anything goes anywhere. All that is sent
goes to GitHub, but for the last two: a usage report goes to our own
website, and your writing to wherever you keep it.

1. **To your own repository.** When your instance is kept on GitHub, each
   change is saved to your private repository as it is made, and your
   instance is brought up to date from it, so that it is the same wherever
   you use it. That goes for everything Centered keeps for you, hidden
   or in plain sight, and for what you change there yourself, such as a
   piece you are writing. A repository is sent as one thing, so anything
   else of yours that you have saved in it goes there with your instance.
   Centered saves none of that unless you say so.
2. **Updates coming in.** Your assistant's app updates the plugin, or
   you bring a clone of Centered up to date yourself. To keep a skill
   you changed for yourself in step, Centered may also fetch its own
   history from its public repository. None of this sends anything
   about you. GitHub sees the request, as it does any download.
   Where the skills you use work with a tool, such as a notes app, the
   daily checkup also reads what that tool's makers say is new, on their
   own public pages, in the same way: it sends nothing about you, and
   those pages see the request.
3. **What you choose to send us:** a fault, an idea, a change to a skill
   or a skill of your own. Your assistant writes it for strangers to
   read, checks it for anything private, and shows you exactly what will
   be posted. Only your "yes", in your own words, sends it. It is posted
   as an issue on
   [Centered's public repository](https://github.com/four-corner-circle/centered/issues),
   under your GitHub account's name, where anyone can read it, as
   [the terms](at-your-own-risk.md#what-you-send-to-us) say.
4. **Usage reports, if you agree.** When your instance is set up, Centered
   asks whether a short, anonymous summary of how it is used may go back
   to us. The answer is "off" unless you say otherwise. If you say yes,
   one goes once a month to our own website, fourcornercircle.com, and a
   copy of each stays in your instance.
   [What a usage report looks like](usage-report.md) shows all that one
   may hold, and what it never holds: nothing from your records, no
   names, and nothing that says whose it is. We add its numbers to the
   totals of that month and then delete it, usually within a day and
   always within 30 days. Cloudflare, which serves our website for us,
   sees the internet address a report comes from, as it does with any
   visit. We do not look at that address, and keep nothing about it.
5. **To a repository for your writing, if you ask for one.** The words of
   your pieces can be kept apart from your records, in a repository of
   your own. Only those words go there, and a check with every change
   keeps your records out. Your assistant writes there only while it is
   private, unless you asked for it to be public. A piece you say is to be
   published goes on from there to your own site.

The plugin names the places it reaches: `github.com`, `api.github.com`
and `fourcornercircle.com`.

## What Centered will not do

- **Make your records public.** Where the plugin carries Centered, its
  privacy guard refuses, whoever asks, to make a repository public, to
  send your instance to Centered's own repository, to put anything in a
  gist, or to switch off what keeps your instance private. With a clone
  there is no such guard: the skills, which the guard only backs up,
  are what keep your instance private.
- **Send health, school, money or identity records an unsafe way,** such
  as ordinary email, a chat message or anything public. These are
  protected by laws such as HIPAA, FERPA and GLBA in many places. It
  makes you a file to take yourself instead, and names a safe way where
  there is one. Centered is not built to meet the rules for
  organisations that hold such records, and is not for records you keep
  for others in a professional role.
- **Collect anything for us.** It keeps only what serves you, in your
  instance. A usage report is made only if you agree, as above.

## Who Centered is for

Centered is meant for adults deciding for themselves. It is not meant
for anyone under 18.

## This website

This site is hosted on GitHub Pages. It sets no cookies, runs no
analytics and loads nothing from anywhere else. If you choose a light or
dark look, your browser remembers the choice, and it never leaves your
browser. GitHub may log visits, such as the address they come from,
under its
[privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).

## What we hold

- **Totals from usage reports,** such as how many instances have a skill
  and how often it was used. No single report is kept. We may show a
  total in public, but never one that comes from fewer than ten
  instances.
- **What you post to Centered's repository,** such as an issue, a
  comment or a pull request. It is public, under your GitHub account's
  name.
- **A security report you send privately, or an email you write to
  us,** kept only to answer it and put right what it is about.
- **If you support the work on
  [Patreon](https://patreon.com/four_corner_circle),** what Patreon
  shares with the people it pays, under Patreon's own privacy policy.
- **If you support it through GitHub Sponsors,** what GitHub shares
  with the accounts you sponsor, under GitHub's
  [privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).

Nothing else. If something of yours, or about you, is in Centered's
repository and should not be, tell us privately, as
[`SECURITY.md`](../SECURITY.md) says, and we will take it down wherever
GitHub lets us.

## Questions

- **About how Centered treats privacy:** open an issue on
  [Centered's repository](https://github.com/four-corner-circle/centered/issues),
  leaving out anything private, or write to
  **charles@fourcornercircle.com**.
- **A security fault, or something private that became public:**
  [report it privately](https://github.com/four-corner-circle/centered/security/advisories/new),
  as [`SECURITY.md`](../SECURITY.md) says.

## When this page changes

It changes in the open. This page's history in Centered's repository
shows every change. When a change alters what Centered keeps, or what
can leave an instance, the notes for that release say so.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
