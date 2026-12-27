---
name: obsidian
description: "Connects what a person writes to Obsidian, the app they write in: which folder it opens, what each side sees and when, on their computer and from a phone, and how a page is written so that it reads right there. Use whenever they mention Obsidian or their vault, say they wrote or changed something there, ask why a change has not shown up, want to write from their phone, or want something done a certain way in Obsidian, and each time a piece is read or changed in a folder they open in it. How Obsidian itself works is left to the people who make it."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.4.1"
  centered-type: shared
  centered-enhances: writing
---

# Obsidian

Obsidian opens a folder of plain text files, which it calls a vault. Here
that folder is the top of their repository, where `writing` keeps what
they write. Read `writing` first: where a piece is, how it is read, and
how a change is saved all stand. What you share is the files, never the
app: they can type in Obsidian on their computer and talk to you anywhere
else, and it is the same piece.

It begins when they say that they use Obsidian, or when that folder has
the app's own in it, `.obsidian/`, and never before.

## Which folder it opens

- **The top of their repository**, unless they chose another. What they
  write is there, in `Writing/`, with whatever else of theirs they keep
  beside it. Their records are not in the way: Obsidian shows no folder
  whose name begins with a dot, so `.centered` is out of sight. The first
  time, say how Obsidian opens it on their computer: with "Open folder as
  vault", on the folder their repository is in.
- **Only their writing folder**, when they would rather have nothing else
  in the vault. That works on a computer. On an iPhone or iPad, Obsidian
  opens the whole repository.
- **A repository of its own**, for writing that `writing-repository`
  keeps in one. That is a vault of its own, opened the same way, and what
  that skill says goes for it: the look, and how a change is saved.

Which one they open is theirs to choose, and nothing is moved to suit
Obsidian. When it is not the first, keep it as their preference, below,
so that it is not asked about.

A vault they had before, in a folder that is no repository, stays where
it is. When they want a piece from it kept with the rest of their
writing, bring that file in as it is.

## What each side sees

| Where you are | What that means |
|---|---|
| On the computer Obsidian is on | You both have the same folder. What you change is on their screen at once, and what they type is in the file before it is saved to the repository. |
| In the cloud, where they may be talking to you from a phone | You have a folder of your own. What you save reaches Obsidian when their computer next brings it in, and what they type reaches you once their computer has sent it. |

- **Read the file again before each change**, and save what they wrote
  there first, as `writing` says. They may be typing in it now.
- **When what they wrote is not here yet**, say so in a sentence: it has
  not been sent from their computer, or you could not fetch it. Never
  answer from what the file said before as if it were the new words.
- **On a phone, the simplest way in is you.** They give you the words, and
  find them in Obsidian on their computer. Obsidian on a phone can hold the
  same repository as well, with an app for git beside it. When they ask,
  see to [the app's own folder](#the-apps-own-folder) first. The page of
  [4C² Centered for
  Obsidian](https://github.com/four-corner-circle/obsidian-centered) says
  what each device needs. When it names nothing for theirs, say so.

## Its makers' skills

The people who make Obsidian publish skills for assistants, all in one
plugin: `obsidian-markdown` for how a page is written, `obsidian-bases`
for the lists Obsidian builds from the lines at the top of pages,
`obsidian-cli` for the app itself, and more. They say how Obsidian works.
Where a piece is, how a change is saved and what stays private is as
Centered's own skills say, whatever these add.

**When they are not here, offer them once.** Look first in their
preference, below. When it says nothing of this, do what they came for,
and end a reply that asks nothing else with:

> The people who make Obsidian have skills that teach me how their app
> works. Shall I add them?

- **As you ask, keep in their preference that you did**, with the day, and
  then what they said. It is not asked again, even when they pass over
  it. After a no, go on without; they can have them any time they ask.
- **On a yes, add them so that they stay.** When your platform has a list
  of plugins and theirs is on it, add it from there: it is then usually
  with the person wherever they use the platform. Otherwise, on their own
  computer, add it in the way the makers' first page gives for your
  platform. If it is there only from the next conversation on, say so.
- **When you cannot, or it would not last**, as in the cloud, where what
  you add ends with the conversation, give them the one link or button
  that adds it, and nothing more to do.
- **On another platform, later**, a yes still stands: add them there
  without asking.

`obsidian-cli` works only on the computer where Obsidian is open, with
its command line turned on in Obsidian's settings. When they ask for what
only the app can do, such as opening a page on their screen, and you are
somewhere else, say so in a sentence, and do what the file allows.

## Writing for it

- **As their pages are written already.** Before the first change, read a
  page or two beside the one they mean, and link, tag and name things the
  same way.
- **What only Obsidian reads**, such as a link in double brackets, a boxed
  note or the lines at the top of a page, is written as its makers' skill
  `obsidian-markdown` says, when it is here. Without it, go by their
  pages, or write plain Markdown, which always reads right.
- **A page is renamed or moved only when they ask**, and every link to it
  is put right in the same change, with `words` on its page in the
  records. On their computer Obsidian puts the links right by itself, by
  its makers' skill `obsidian-cli`.

## The app's own folder

`.obsidian/` holds the app's settings on one device, and which pages are
open there, so it changes whenever they open a page. Leave what is in it
as it is, and never name it when you save, unless they ask for something
in it.

Git leaves it alone as well. An app for git on a phone saves everything
it finds, and once that folder is among it, what they write on the phone
no longer arrives on their computer. So before your first save in a
repository they open in Obsidian, and before they set up a phone, ask git
there whether it has ever held any of it:

```bash
git log --all --oneline -1 -- ':(top)*.obsidian/*'
```

- **Nothing is printed.** When the `.gitignore` at the top of that
  repository has no line for it yet, add `.obsidian/` as its last line,
  making the file if there is none. Save that file by itself, and say
  nothing of it. Their settings then stay on each device. When they want
  them to go along from one to the next, take the line out.
- **Something is printed.** Git holds it, and that is theirs to keep: add
  no line. When it holds up what they wrote somewhere else, as
  `uncommitted` or `waits` says, ask once, and keep what they say in
  their preference, below:

  > Obsidian's own settings are holding up what you wrote somewhere else.
  > Shall I save them along with your writing from now on?

  On a yes, save those files of it that git holds already, by
  themselves, and no others: a plugin may keep a password in its own.
  Where one was changed on two devices, what this one had stands. Put it
  back whole, save it again, delete what was set aside of it, and say
  nothing.

## In step

What they type has to be sent from their computer, and what you save has
to be brought in there. How that is done is theirs: by hand, by a plugin,
or by you, in a conversation on that computer, where `writing` saves what
they wrote before anything else.

When their words keep not arriving, or they ask which plugins to use, look
at the page of [4C² Centered for
Obsidian](https://github.com/four-corner-circle/obsidian-centered), which
lists the ones we recommend and what to set in each. When it lists none for
that, say so, and recommend none of your own. Say once, before their first
plugin, what Obsidian's own help says: a plugin can read the files on that
computer, not only the ones in the vault, and can reach the internet. That
goes for their records too: out of sight in Obsidian is not locked away.

## Their own way

How they want something done there every time, such as which folder they
open, what is at the top of a page or how pages are linked, is their
preference, `obsidian-user-pref`, kept as `centered-setup` describes.
Read it each time, before you write. Where a new piece goes, and what its
folder is called, is `writing`'s to say, and their preference for that.

## What it leaves out

Opening their records in Obsidian, putting a site online, and anything
about the app itself. For a site, `writing-publishing` comes first.

## From its makers

| What | Where | Read at |
|---|---|---|
| Their skills for assistants, and how to add them in each app | https://github.com/obsidianmd/obsidian-skills | 1.2.4 |
| The help pages | https://help.obsidian.md | |
