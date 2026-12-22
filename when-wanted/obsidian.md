---
name: obsidian
description: "Connects the repository a person's writing is in to Obsidian, the app they write in: what each side sees and when, on their computer and from a phone, and how a page is written so that it reads right there. Use whenever they mention Obsidian or their vault, say they wrote or changed something there, ask why a change has not shown up, want to write from their phone, or want something done a certain way in Obsidian, and each time a piece is read or changed in a repository they open in it. How Obsidian itself works is left to the people who make it."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.4"
  centered-type: shared
  centered-enhances: writing-repository
---

# Obsidian

Obsidian opens a folder of plain text files, which it calls a vault. Here
that folder is the repository their writing is in. Read
`writing-repository` first: what may go there, the look, and how a change
is saved all stand. What you share is the files, never the app: they can
type in Obsidian on their computer and talk to you anywhere else, and it
is the same piece.

It begins when they say that they use Obsidian, or when the repository has
its folder in it, `.obsidian/`, and never before.

## Where their writing is

- **In a repository of its own**: that is the vault. Go on. When it has
  only just become one, say once how Obsidian opens it on their computer:
  with "Open folder as vault".
- **In a vault that is no repository, or still in their records**: ask
  once whether to keep it in a private repository, one they have or a new
  one, which you and Obsidian can both open. A yes is what
  `writing-repository` waits for. With a no, everything stays where it is.

That they use Obsidian, and that you have asked, with a no if they gave
one, is a line on the interest's `about.md`, so that nothing is asked twice.

## What each side sees

| Where you are | What that means |
|---|---|
| On the computer Obsidian is on | You both have the same folder. What you change is on their screen at once, and what they type is in the file before it is saved to the repository. |
| In the cloud, where they may be talking to you from a phone | You have a folder of your own. What you save reaches Obsidian when their computer next brings it in, and what they type reaches you once their computer has sent it. |

- **Look before each change**, as `writing-repository` says, and read the
  page again. They may be typing in it now.
- **When what they wrote is not here yet**, say so in a sentence: it has
  not been sent from their computer, or, when the look says that something
  `waits`, you could not fetch it. Never answer from what the page said
  before as if it were the new words.
- **On a phone, the simplest way in is you.** They give you the words, and
  find them in Obsidian on their computer. Obsidian on a phone can hold the
  same repository as well, with an app for git beside it. When they ask,
  the page of
  [Centered for Obsidian](https://github.com/four-corner-circle/obsidian-centered)
  says what each device needs. When it names nothing for theirs, say so.

## Writing for it

- **As their pages are written already.** Before the first change, read a
  page or two beside the one they mean, and link, tag and name things the
  same way.
- **What only Obsidian reads**, such as a link in double brackets, a boxed
  note or the lines at the top of a page, is written as its makers' skill
  `obsidian-markdown` says, when it is here. Without it, go by their
  pages, or write plain Markdown, which always reads right.
- **A page is renamed or moved only when they ask**, and every link to it
  is put right in the same change. On their computer Obsidian does that by
  itself, by its makers' skill `obsidian-cli`.
- **`.obsidian/` is the app's own folder.** Leave it as it is, and never
  name it when you save, unless they ask for something in it.

## In step

What they type has to be sent from their computer, and what you save has
to be brought in there. How that is done is theirs: by hand, by a plugin,
or by you, in a conversation on that computer.

When their words keep not arriving, or they ask which plugins to use, look
at the page of
[Centered for Obsidian](https://github.com/four-corner-circle/obsidian-centered),
which lists the ones we recommend and what to set in each. When it lists
none for that, say so, and recommend none of your own. Say once, before
their first plugin, what Obsidian's own help says: a plugin can read the
files on that computer, and can reach the internet.

## Their own way

How they want something done there every time, such as where a new piece
goes, what is at its top or how pages are linked, is their preference,
`obsidian-user-pref`, kept as `centered-setup` describes. Read it each
time, before you write.

## What it leaves out

Opening their records in Obsidian, putting a site online, and anything
about the app itself. For a site, `writing-publishing` comes first.

## From its makers

| What | Where | Read at |
|---|---|---|
| Their skills for assistants: `obsidian-markdown` for how a page is written, `obsidian-cli` for the app on the same computer, and more | https://github.com/obsidianmd/obsidian-skills | 1.2.4 |
| The help pages | https://help.obsidian.md | |

When those skills are not here, adding them is theirs to choose. Ask once,
the first time something would have been written better with them. How, for
each app, is on the first page.
