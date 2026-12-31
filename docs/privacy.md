# Privacy policy

4C² Centered keeps track of your life for you, in plain-text files, in an
instance that is yours. This page says what it keeps, where it keeps it, who
can see it, and every way 4C² Centered sends anything. It covers
4C² Centered, which comes as a plugin for your assistant's app: its skills
and scripts, and this website.

"We" and "us" mean Four-Corner Circle (4C²), who make 4C² Centered. "You"
means the person using an instance of it. This version is dated 2
January 2027.

The short version: **what you tell 4C² Centered is kept in your own
instance. We have no access to it, and nothing from it is sent to us
unless you say so.** What you say to your assistant, and what it reads in
your records, is also handled by the company that provides it, under that
company's own privacy policy.

## What 4C² Centered keeps

- **What is worth keeping from what you tell your assistant,** such as
  your tasks, plans and projects, the people in your life and how to
  reach them, your health, what you eat, where you go, what you say of
  school, work or money, your interests, what you write, how your days
  go, and how you like 4C² Centered to work for you.
- **Your answers when your instance was set up,** such as what to call you
  and your assistant, in `settings.md` and `manifest.json`.
- **What your assistant works out for itself,** such as its own reading
  of what gave or took your energy, kept beside your words and never in
  place of them, and what it shows you as a guess, marked as one until
  you put it right.
- **What 4C² Centered notes so that it can work for you,** such as what
  your assistant's app can do and what you have connected to it, each
  nudge it gave you, and what was written to send to us, whether it
  went or not.
- **A note with each change,** saved in your instance's history, saying what
  changed and which skill changed it, under the name you gave. Git, which
  keeps that history, adds the time, and whatever name and email address
  it is set up with where your assistant works, and some apps add lines
  of their own.

All but the last are plain-text files you can read, change or delete,
yourself or by asking your assistant. The notes with each change are in
the history, which you can read, and which your assistant never
rewrites. All of it is used to help you: your assistant reads it to
answer, to remind and, now and then, to suggest. If you say yes to
usage reports, some of it is also counted for those. 4C² Centered keeps
no transcript of your conversations, only what is worth keeping from
them.

## Where it is kept

Everything is stored in a private repository of your own, but for the
few things named further down this page.

- **Some of it is hidden.** Your records, and nearly all the rest of
  what makes 4C² Centered work for you, are in one folder there,
  `.centered`, which most lists of files leave out. Two more hidden
  folders may come beside it, `.claude` and `.agents`, with the commands
  that call a skill by its name, your own skills included, each with a
  line on what that skill is for.
- **Some of it can be seen.** What you will want to open yourself, such
  as your writing, is kept beside that folder, in plain sight.

Hidden means out of your way, and no more than that: whoever can open
the repository can open all of it.

Your assistant works in that repository wherever you use it, and keeps
it in step with its home on GitHub, where 4C² Centered is made and
tested to keep it. Until it has that home, it is only where you began:
in that one chat, or in a folder on your own computer. 4C² Centered
itself is kept apart from your repository, and nothing of yours is kept
with it. When your instance is set up, your assistant checks that the
place is private, and 4C² Centered tries to stop your records going
anywhere public. It cannot guarantee that, and keeping your accounts and
devices secure is up to you, as
[the terms](at-your-own-risk.md#privacy-and-security) say.

GitHub keeps your repository under its own terms and its
[privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).

## How long it is kept

For as long as you keep your instance. Its history keeps earlier versions of
each file, so something you change or delete can still be found there.
When you ask for something to be forgotten, your assistant takes it out
of your records and tells you that the history still holds it. It does
not clear the history, even when asked, since that could lose the rest:
clearing it is yours to do.

Deleting your repository, where it is kept and in each place you used
it from, removes what 4C² Centered kept in it, though GitHub or your app
may hold on to it for a time. Deleting only the `.centered` folder leaves
your records in the repository's history. We hold none of it, so there is
nothing for us to delete.

What was put somewhere else is not removed by that: your chats, a
reminder you asked for, or the daily checkup, in your assistant's app;
your days on a calendar, if you asked for that; a repository for your
writing; and anything you sent or published.
[Stopping, and leaving](leaving.md) goes through it step by step.

## Who can see it

- **You,** and anyone you let into your repository or your devices.
- **Your assistant, while you use it, and by itself where your app can
  run a checkup on a schedule.** That checkup runs once a day unless
  you change how often. It is set up without asking, and you are told
  in a sentence; "stop checking by yourself" ends it. Either way your
  assistant reads and writes your instance to do what you ask and to
  keep it in order. What you say to it, and what it reads from your instance,
  and from your other things beside it, is handled by the company that
  provides it, under that company's terms and privacy policy, not ours. If
  you use Claude, that is
  [Anthropic's privacy policy](https://www.anthropic.com/legal/privacy).
  Read the one that applies to you.
- **Whoever hosts your repository.** GitHub keeps it under its own
  terms, as said above.
- **Not us.** We have no access to your instance, unless you yourself let
  one of us into your repository. 4C² Centered has no account with us, no
  advertising and no tracking, and it counts how it is used only if you
  say yes to usage reports. We have nothing from your instance but what
  you send us or say may be sent, and we never sell what we hold about
  you, for money or for anything else. A change, a skill or words that
  you offer for 4C² Centered may be part of what we offer commercially,
  as [the terms](at-your-own-risk.md#what-you-send-to-us) say.

## Your assistant's own memory

Some assistants keep a memory of their own about you, and your past
chats with them. 4C² Centered does not look in either, and copies nothing
from them. It keeps what it needs in your records, and asks your
assistant to put no more in its own memory than a note of where to find a
thing there. What your assistant remembers by itself is up to the company
that provides it, under that company's privacy policy.

Two things are kept in your assistant's app, because only the app can do
them. When you ask to be reminded of something on a day, and the app can
ring a reminder, your assistant sets one there in your own few words for
the thing, and puts nothing else from your records in it. Where a
checkup runs by itself, the app keeps its schedule and the few words
that start each run. The app knows which repository the run is for, and
in some apps those words name it. The app keeps both
under its company's privacy policy, and may go on keeping them for a
time after you delete them.

## Every way 4C² Centered sends anything

Your assistant reads your instance as it works, as said above, and its
app keeps the two things named there. Apart from that, these are the
ways 4C² Centered sends anything, and each says where it goes. The last
three are done with whatever tools your app has. Much of this page rests
on your assistant doing what 4C² Centered's skills say. It is an AI, and
now and then it can get something wrong.

1. **To your own repository.** When your instance is kept on GitHub, each
   change is saved to your private repository as it is made, and your
   instance is brought up to date from it, so that it is the same wherever
   you use it. That goes for everything 4C² Centered keeps for you, hidden
   or in plain sight, and for what you change there yourself, such as a
   piece you are writing. A repository is sent as one thing, so anything
   else of yours that you have saved in it goes there with your instance.
   4C² Centered saves such things by itself, except what you ask it to
   leave out and a few things such as very large files. Where you keep
   your instance somewhere else, as
   [the terms](at-your-own-risk.md#where-your-instance-is-kept)
   describe, all of this goes there instead. When you say yes to a home on
   GitHub, your assistant first looks whether your app lets anything be sent
   there. That look sends nothing of yours. When you say "set me up", before
   you have agreed to anything, and when you ask for your records or for a
   home on GitHub, it also looks whether one of your own repositories there
   holds your records already, where you are signed in. It asks for the name
   of each, and whether the one hidden file that marks an instance is in it,
   and reads nothing else in them.
2. **Updates coming in.** Your assistant's app updates the plugin when a
   release is out. To keep a skill you changed for yourself in step,
   4C² Centered may also fetch its own history from its public
   repository. None of this sends anything from your records. GitHub sees
   the request, and the internet address it comes from, as it does with
   any download. Where the skills you use work with a tool, such as a
   notes app, the daily checkup also reads what that tool's makers say is
   new, on their own public pages, in the same way: it sends nothing from
   your records, and those pages see the request and where it comes from.
3. **What you choose to send us:** a fault, an idea, a comment on one
   you sent before, a change to a skill or a skill of your own. Your
   assistant writes it for strangers to read, checks it for anything
   private, and shows you exactly what will be posted. Only your "yes",
   in your own words, sends it. It is posted as an issue, or as a
   comment on one, on
   [4C² Centered's public repository](https://github.com/four-corner-circle/centered/issues),
   under your GitHub account's name, where anyone can read it, as
   [the terms](at-your-own-risk.md#what-you-send-to-us) say.
4. **Usage reports, if you agree.** About a month after your instance is
   set up, 4C² Centered asks whether a short summary of how it is used,
   with no name on it, may go back to us. The answer is "off" unless you
   say otherwise, also before you have been asked. If you say yes, one
   goes once a month, without a word to you each time, to our own website,
   fourcornercircle.com, and a copy of each stays in your instance.
   [What a usage report looks like](usage-report.md) shows all that one
   may hold, and what it never holds: nothing from your records, no
   names, and nothing that says whose it is. Which of our skills are in
   it can still tell something about you, such as that you keep track of
   your health. We add its numbers to the totals of that month and then
   delete it, usually within a day and always within 30 days. While a
   report waits, it is kept for us by Cloudflare, which serves our
   website and sees the internet address a report comes from, as it does
   with any visit. We do not look at that address, and keep nothing
   about it. What Cloudflare notes in logs of its own is outside our
   reach. The job that adds a report up runs on a machine at GitHub,
   which is thrown away afterwards.
5. **To a repository for your writing, if you ask for one.** The words of
   your pieces can be kept apart from your records, in a repository of
   your own. Only those words go there, and with each change a short
   note, your name, and any email address your changes carry. A check each
   time holds back what it finds from your records, though it can miss
   what is said in other words. Your assistant writes there only while it
   is private, unless you asked for it to be public. A piece you say is to
   be published goes on from there to your own site.
6. **What you ask your assistant to send, post or show to someone.**
   When you say "email Maya the plan for Saturday", it sends that and
   no more, by whatever your app can send with, under that service's
   own terms. If what is to go holds another person's private details,
   anything marked sensitive, where you live or will be, a password, a
   key, an account or identity number, or anything about a child, your
   assistant asks you once whether it stays in, or leaves it out and
   tells you. For a public place, such as a forum, it leaves out what it
   finds from your records, and posts only once you have seen the words
   and said yes. It can miss something, so do read them. Health, school,
   money and identity records never go by an unsafe way, as said below,
   whatever you answer. What you ask it to put into another app that you
   have connected goes there too, and that app keeps it under its own
   terms.
7. **To a calendar of yours, if you ask.** Where your app can write to
   your calendar service, your days as 4C² Centered keeps them can be
   shown there, on a calendar of their own. Your assistant asks once
   before it starts, because that service then holds where you have
   been and where you will be. From then on it keeps that calendar in
   step as your records change, wherever your app can reach it. Where it
   cannot, the calendar may be behind for a while. A plan goes on by its
   name, so one called "Dentist" says so there. What else your records
   say about health, school, money and identity stays off it, and so does
   anything marked sensitive or told to you in confidence. When you turn
   it off, what is already there stays until you ask for it to go.
8. **What your assistant looks up,** such as a forecast or a score when
   you ask for one, or a public fact about someone once you have said yes
   to that. The question goes to whatever your app searches with, or to
   the page itself. For a fact about someone it carries their name and
   nothing else from your records.

The plugin names three places for an app that asks where it goes:
`github.com`, `api.github.com` and `fourcornercircle.com`. Those are
where 4C² Centered's own programs go while your repository and your
writing are kept on GitHub. Kept anywhere else, the programs go there
too. Your assistant may also reach the other places named above: the
public pages of a tool's makers, a calendar of yours, wherever it
looks something up, and wherever you ask it to send something.

## What 4C² Centered will not do

- **Make your records public.** Where your assistant's app runs the
  plugin's privacy guard, the guard refuses four things, whoever asks:
  making a repository public, sending your instance to 4C² Centered's
  own repository, putting anything in a gist (a page on GitHub that
  anyone with its link can read), and switching off what keeps your
  instance private. It also holds back what your assistant would save
  straight to a repository for your writing, so that the check named
  above sees it first. It reads only the plain forms of the commands
  your assistant runs, so it cannot catch every one, and it sees
  nothing that you do yourself. The skills, which the guard only backs
  up, are what keep your instance private.
- **Send health, school, money or identity records an unsafe way,** such
  as ordinary email, a chat message or anything public. These are
  protected by laws such as HIPAA, FERPA and GLBA in many places. It
  makes you a file to take yourself instead, and names a safe way where
  there is one. 4C² Centered is not built to meet the rules for
  organisations that hold such records, and is not for records you keep
  for others in a professional role.
- **Collect anything for us.** It keeps only what serves you, in your
  instance. A usage report is made only if you agree, as above.

## Who 4C² Centered is for

4C² Centered is meant for adults deciding for themselves. It is not
meant for anyone under 18, and a child does not use it. An adult may
keep things about a child, or about somebody they look after, in their
own records, though not in a professional role, and is responsible for
those records, as [the terms](at-your-own-risk.md#who-it-is-for) say.
Nobody is asked for a birth date to check their age.

## This website

This site, centered.fourcornercircle.com, is hosted on GitHub Pages. It
sets no cookies, runs no analytics and loads nothing from anywhere
else. If you choose a light or dark look, your browser remembers the
choice, and it never leaves your browser. GitHub may log visits, such
as the address they come from, under its
[privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).

Our own website, fourcornercircle.com, is another site, which
Cloudflare serves for us. This page covers it only for usage reports.

## What we hold

- **Totals from usage reports,** such as how many instances have a skill
  and how often it was used, kept in a private repository of ours on
  GitHub. No report is kept as it came: its numbers are added to the
  totals of its month, and it is deleted, as said above. When a report is
  the only one of its month, or comes alone on a day, the totals and
  their history still show its numbers. We do not show these totals in
  public. Should that change one day, this page says so first, and says
  what keeps anybody from being recognised in them.
- **What you post to 4C² Centered's repository,** such as an issue, a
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

Nothing else. If something of yours, or about you, is in 4C² Centered's
repository and should not be, tell us privately, as
[`SECURITY.md`](../SECURITY.md) says, and we will take it down wherever
GitHub lets us.

## Questions

- **About how 4C² Centered treats privacy:** ask in
  [Discussions](https://github.com/four-corner-circle/centered/discussions),
  leaving out anything private, or write to
  **charles@fourcornercircle.com**.
- **A security fault, or something private that became public:**
  [report it privately](https://github.com/four-corner-circle/centered/security/advisories/new),
  as [`SECURITY.md`](../SECURITY.md) says.

## When this page changes

It changes in the open. This page's history in 4C² Centered's repository
shows every change. A change to 4C² Centered reaches your app with the
release it belongs to. This page may speak of it a little before that,
and an app that does not go by our releases may bring it sooner. When a
change alters what 4C² Centered keeps, or what can leave an instance, the
notes for that release say so.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
