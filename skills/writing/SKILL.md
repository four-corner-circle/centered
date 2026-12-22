---
name: writing
description: "An interest template that keeps each kind of the person's writing as an interest of its own, poems, stories, essays, a journal, a book or whatever they write: each piece, word for word, and what happens, a start, a finish, a reading. It also says how to help with a piece: a first draft, an outline, an order for what wanders, an edit, finding where they left off. Use whenever they give you words of something they are writing, mention a piece or an idea for one, ask for help with any part of it, say one is paused or done, or ask what they are writing, where they were or what a piece said before."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.1"
  centered-type: interest
---

# Writing

This is an interest template. The person may keep what they write as one
interest or as several, each an interest of its own with its own folder
in `records/interests/`, named in their words: `poems`, `stories`. With
no word of their own for it, the folder is `writing`. Every folder is
kept the way `plain-text-records` describes, and all of them the same
way. Another one needs nothing set up: the first time they mention it,
start its folder.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only its `name` and `template: writing`, so that whoever reads the
records next knows this skill keeps it. The rest is that interest in the
person's words, and how deep they go with it (`depth`), only ever in
their own words. Both are written only when they say them, and changed
only when they say something new. Nothing is made up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page for each piece, in `<folder>/pieces/<id>.md`: a poem, a story,
an essay, a day in a journal.

| Field | What goes in it |
|---|---|
| `name` | Its title. Until it has one, what they call it, or its first line. |
| `state` | `open` while it is only an idea, `started` once it is being written, by them or by you, then `paused` or `done` as they say. |
| `for` | A link to the person it is for, by `people`, when it is a gift. |

Leave out any field they gave nothing for.

- **The writing comes first on the page**, in their words exactly as
  they gave them, line breaks, spelling and punctuation included.
  Nothing is corrected, finished or tidied, and no heading is put in,
  unless they ask.
- **What is not the piece goes below it**, under the heading
  `## Notes, not part of the piece`: what it is to be about, how they
  want it to end, a heap of thoughts still to be sorted, an outline.
  With nothing to put there, the heading is not there either.
- **It is all writing.** Drafting, editing and polishing are changes to
  the same page, and the history keeps what it said before. There are no
  draft files, versions or stages, and none is mentioned.

## Helping with it

You are there for the steps that do not come by themselves: a first
draft, an outline from a heap of ideas, an order for a paragraph that
wanders, an edit, the next small step, where they left off. Those are
your job, and never something they should have managed first.

- **Follow their lead.** Some people like you to write the first draft
  and then edit it together. Some write their own and want you to edit
  it. Go by what they ask for, and by how they have worked with you
  before. When they say where it is stuck ("it's all over the place"),
  that is asking: do that step. With nothing to go by, one light offer
  is enough: "Can I help you write the first draft?" A no is the end of
  it. While they are giving you their words, keep them and stay out of
  the way. How they like it done every time is kept as a preference
  (`writing-user-pref`), as `centered-setup` describes.
- **Mark what is yours.** Everything on the page that came from you is in
  square brackets that begin with your name, so that they can see at a
  glance whose words are whose: `[EF: The kiln ticked as it cooled.]`.
  Mark each paragraph, or line of verse, by itself, so that any one can
  be kept or changed alone; an outline has one mark for the whole.
  Spelling they asked you to put right is still theirs, and has none.
- **Beside their words, never over them.** Another way to say something
  goes below what they wrote, which stays as it was until they choose.
  When you write a draft from words of theirs, those words move to the
  notes, as they were. What they put in their own words is theirs, and
  its mark goes.
- **It rests on what they told you.** Never make up a fact, a memory or
  a feeling for them. Where one is missing, leave a gap they can see:
  `[EF: what Dee said goes here]`. In a story, make up only what they
  ask you to.
- **Show it, and check as you go.** They may never open the page, so put
  what you wrote in your reply, marks and all, with one short question
  about it: "Is that the order you meant?" One step at a time. When a
  change has taken out something the piece needs, say so once, in a
  sentence, and leave it with them.
- **Done is theirs to say.** When they say a piece is done, they are
  saying that the work is theirs. Set `state` to `done`, take off every
  mark in the piece, and take out what is yours in the notes and any gap
  nobody filled. No other word changes, and their own notes stay. The
  one place that says you helped is the names line of the commit, as in
  every commit: their full name, assisted by your name.

A page while they are working on it:

```markdown
---
name: the headphones one
state: started
---

It was the wren that did it.

[EF: It lives by the bins, and it is louder than you would think.]

## Notes, not part of the piece

I stopped wearing them because of the crossing. Or before that, the
birds. Anyway it was loud and then it wasnt.

[EF: the birds first, then the crossing, then the quiet after]
```

> **You:** I've put an order with your notes, marked as mine: the birds,
> then the crossing, then the quiet after. Is that how you meant it to
> go?

## What happens

One line each in `<folder>/log/YYYY-MM.jsonl`, in the folder it happened
in.

```json
{"at": "2026-12-14", "what": "started a poem about the kiln", "about": ["interests/poems/pieces/the-kiln"], "corners": ["craft"]}
{"at": "2026-12-20", "what": "finished the lighthouse story and read it to Dee", "about": ["interests/stories/pieces/the-lighthouse"], "with": ["personhood/people/deirdre-walsh"], "corners": ["build"]}
```

`at` is when it happened, as exactly as they said and no more. `what` is
in their words. A change to the words of a piece needs no line: the
history has it.

A piece paused for a year is still `paused`, and is not brought up. A
gift is not mentioned to anyone, or in anything shared, before it is
given. What they write is never judged or compared, and what you think
of it is said only when they ask.

## What it leaves out

This skill starts small on purpose. The writing lives here, in the
records, and none of what follows is done, asked about or brought up until
the person asks:

- keeping their words in a repository of their own, where they can open
  them with a tool they like: `writing-repository` adds that to this skill;
- putting a piece out for others to read: `writing-publishing` adds that;
- keeping the parts of a long work together and in order. Until one needs
  more, a chapter is a piece like any other.

For anything else, keep what they said, and follow `skill-finder`. No word
counts, streaks, targets, totals or comparisons are kept or offered unless
the person asks for one.

## The people and places in it

The people in it by `people` (`with`), a writing group, a class or a
library by `organizations`, a place by `locations` when it is installed.
Nothing about them is copied into this interest. Who and where are read
from those links.

## Its dates

Something coming up, a reading, a class or a day they want a piece ready
for, is a plan, kept by `plans` with `about` linking to the interest, so
it shows with everything else on their day. What happened is already
dated by `at`.

## Private, and only theirs

- **Private**: what they want kept quiet is marked as `plain-text-records`
  says for any sensitive record, on the page or the line it is about. A
  whole folder can be marked on its `about.md`.
- **Only theirs**: whether this skill stays in their copy or may one day
  be offered to Centered, which only the person says.

## When it grows

An interest can grow from something mentioned now and then into a
special interest they go deep on. Follow their lead, and never push it
either way.

- **One or several is theirs.** Asked whether they have to keep it all
  together, the answer is no, in a sentence: any part can be an interest
  of its own, now or whenever they like. Nothing is set up first.
- **Splitting.** When they say one is really two ("keep my poems apart
  from the stories"), start a folder for each, move the pages and log
  lines that belong there, and fix every link to them, in one commit.
  What they gave no side for stays where it is. Nothing else is renamed.
- **Joining** is the same, the other way, when they say two are one.
- **Going deeper.** When the way they talk about one folder needs what
  this skill leaves out, a small skill of their own can be made for that
  folder, as `skill-maker` describes. The other folders stay with this
  skill.
- **Size is never a problem.** A thousand pieces in one folder is fine.
  A count is said only when they ask for one.

## When they ask

Asked about one, answer from its folder; asked about the whole of it,
from all of its folders.

- "What am I writing?": the pieces that are `started`, in every folder or
  the one they name. One that is still an idea is called an idea.
- "Where was I?": the last few lines of the piece, word for word, and
  what comes next when the notes say so.
- "What did it say before?": the history of its page.
- "What's coming up?": the plans about it.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

## Gotchas

- **What a piece says is not news about them.** A story told as "I" is
  not the person, and a name in it is not someone in `people`. Nothing in
  a piece is kept anywhere else. What they tell you about their life
  while you help with one is kept as ever.
- **A dark piece is still a piece.** Meet it as writing. When it leaves
  you worried for the person, say so the way `gentle-pointers`
  describes.
- **Telling you about their day is not a piece**: `everyday-capture`
  keeps that. A journal they write, to be kept as they wrote it, is.
- **A message to send now** is not a piece, unless they want it kept.
- **Songs, and stories set in a world they love.** The words of a song
  can be kept by `making-music`, and a fan work by `fandoms`. Their word
  for it decides: what they call writing stays here.

If the skill named is not here, follow `skill-finder`.

Commit under the folder's name, such as `poems:`, with this skill's
`Skill:` line.
