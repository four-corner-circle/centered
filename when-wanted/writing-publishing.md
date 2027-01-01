---
name: writing-publishing
description: "Adds one thing to the writing skill: a piece goes out for others to read when the person says so, one piece at a time, and comes back when they change their mind. Use whenever they say publish, post, put up, share it with the world or take it down about something they wrote, ask what they have published or whether a piece is out, or change a piece that is. It says what counts as a yes, the one look to take before anything goes, and the one line that marks a page as published. Never offers it."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
  centered-enhances: writing
---

# Publishing a piece

This adds one thing to `writing`: a piece they want other people to read.
Read `writing` first. Everything there stands.

It begins when they ask for it, and never before. A piece being done is not
a reason to bring it up.

## A yes is for one piece

- **It names the piece**: "publish the kiln", "put that one up". Wanting a
  site, or having published another piece, is not a yes to this one.
- **It is for a piece that is done.** When it is not, ask only that: "Is it
  done?" Their yes makes it theirs, as `writing` says, marks and all.
- **It is not asked again.** Once they have said it, it goes, unless the
  look below finds something.

## One look first

Read all of it once, as a stranger would, and look at each picture it
shows: that goes out with it. Say so in one sentence, once, when it tells
more than they may mean to:

- about someone else: a name with something private beside it, a child, a
  face;
- about them: where they live, where they will be, their health, money or
  work, when the piece says it as fact, or a picture shows it, as a street
  sign or a letter on the table does;
- in the file of a picture, where nobody sees it: a phone often writes
  into it where a photo was taken. Look where you can, and offer to take
  that out of the one that goes out. Look again before you save it.

> **You:** The second verse has Dee's surname in it. Leave it in?

> **You:** The photo's file says where it was taken. Shall I take that out
> first?

Then do what they say. With nothing to find, say nothing about it. Where a
picture cannot be opened here, say only that it goes out too, and that you
could not look at it.

## How it goes

A published piece has one line more at the top of its file:

```yaml
publish: true
```

That line is all there is to it. The tool that makes their site takes the
pages that have it and leaves the rest, so nothing else in the repository
is published. It is the same line for more than one tool, so their pieces
are not tied to any of them.

Once there is a site, its address is on the folder's `about.md`, beside the
repository's, as `site`, and the tool that makes it as `made_with`. Where
that is not noted yet, the tool's own settings in the repository show it.
Read the skill for that tool, such as `quartz`, before a piece goes out.
Where neither shows it, go on: the line is the same.

1. The piece is in a repository of its own, by `writing-repository`.
   Nothing is ever published from the repository their records are in,
   and that is where what they write is kept unless they asked for
   something else. When the piece is there, say in a sentence that it
   has to be kept apart from their records before it can go out, and ask
   to move it. Only that piece moves.

   > **You:** To go out, it has to be kept apart from your records, in a
   > private repository of its own. Shall I move it there?

   When they have no such repository yet, the same question asks for
   one: "Shall I make one and move it there?"
2. Put the line on its file, with the date and title their tool reads when
   theirs have them, and save it.
3. When there is no site yet, the piece waits there with its line. Say in a
   sentence that nobody can read it until there is one, and ask whether they
   would like one. The skill for the tool they name says how, or
   `skill-finder`. A piece for somewhere else, a magazine or a newsletter, is
   theirs to send: give them the text.
4. In the records, put `published` and the day on the page of the piece,
   and `page` when you know its address, and keep it as what
   happened: "put the kiln up". A piece that waits for a site, with the line
   on it already, gets these the day there is one.

   > **You:** It's up. It can take a little while to show.

**The repository stays private.** What is published is the page, not the
place it is kept.

## Changing it, and taking it back

- **A change to a piece that is out** goes out as well, by itself. Take the
  same look at what changed before you save it.
- **Taking it back** is taking the line off and saving. Take `published`
  and `page` off its page too, and keep that it was taken down as what
  happened. Say once, in a sentence, that it can take a little while, and
  that a copy somebody made stays theirs. The piece stays where it is
  kept, unless they ask for it back with the rest of their writing.

## When they ask

- "What have I published?": the pages of pieces with `published`, newest
  first.
- "Is it out?": look at its file for the line, and at its page when you
  can open it.

How many people read it is not kept, looked up or brought up, unless they
ask.

Commit in the records under the folder's name, such as `poems:`, with this
skill's `Skill:` line and `writing`'s beside it.
