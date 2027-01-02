---
name: writing
description: "An interest template that keeps each kind of the person's writing as an interest of its own, poems, stories, essays, a journal, a book or whatever they write: each piece, word for word, in a file of its own at the top of their repository, in a folder such as Writing/Poems that any tool of theirs can open, and what happens, a start, a finish, a reading. It also says how to help with a piece: a first draft, an outline, an order for what wanders, an edit, finding where they left off. Use whenever they give you words of something they are writing, mention a piece or an idea for one, ask for help with any part of it, say one is paused or done, say they wrote or changed something themself, ask where their writing is or for it to be named or kept another way, or ask what they are writing, where they were or what a piece said before."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.5.1"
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

What they write is theirs to open, so the words of a piece are not in
the records. They are in a file of its own at the top of their
repository, beside their instance, where any tool they like can open it:
`Writing/Poems/The Kiln.md`. The records keep the rest: what the piece
is called, how far along it is, the notes on it and what happens.

## What it is to them

`about.md`, one page in each folder. When the folder is started it holds
only its `name` and `template: writing`, both in its frontmatter, so
that whoever reads the records next knows this skill keeps it. The rest
is that interest in the person's words, and how deep they go with it
(`depth`), only ever in their own words. Both are written only when they
say them, and changed only when they say something new. Nothing is made
up to fill it.

Before starting a folder, check that it is not one they have already,
under another word. Something new is kept in the folder it most plainly
fits, or in a new one named for it; nothing is asked first.

## What it keeps

One page for each piece, in `<folder>/pieces/<id>.md`: a poem, a story,
an essay, a day in a journal.

| Field | What goes in it |
|---|---|
| `name` | Its title. Until it has one, what they call it, or its first line. |
| `state` | `open` while it is only an idea, `started` once it is being written, by them or by you, then `waiting`, `paused` or `done` as they say. A piece they say they will not go back to is `retired`, and its words stay exactly where they are. |
| `for` | A link to the person it is for, by `people`, when it is a gift. |
| `words` | The file its words are in, as you reach it from the top of the instance: `../Writing/Poems/The Kiln.md`. An idea has none until there are words. |

Leave out any field they gave nothing for.

- **The file holds the piece, and only the piece**, in their words
  exactly as they gave them, line breaks, spelling and punctuation
  included. Nothing is corrected, finished or tidied, and no title or
  heading is put in, unless they ask.
- **What is not the piece is on its page**, under the heading
  `## Notes, not part of the piece`: what it is to be about, how they
  want it to end, a heap of thoughts still to be sorted, an outline.
  With nothing to put there, the heading is not there either.
- **It is all writing.** Drafting, editing and polishing are changes to
  the same file, and the history keeps what it said before. There are no
  draft files, versions or stages, and none is mentioned.

## Where the words are

Unless their preference says otherwise, one folder at the top of their
repository holds everything they write, with a folder in it for each
kind. It is `Writing`, or the word for that in the language they use
with you:

```
Writing/
├── Poems/
│   └── The Kiln.md
└── Essays/
    └── the headphones one.md
```

You work from the top of the instance, where that file is
`../Writing/Poems/The Kiln.md`. That is how the page of the piece names
it, in `words`: a file beside the instance begins with `../` there, as it
does wherever Centered names one.

- **A folder is named for the kind of writing, in UpperCamelCase**: each
  word with a capital, and nothing between them. Poems are in
  `Writing/Poems`, and short stories in `Writing/ShortStories`. Writing
  with no word of its own goes straight into `Writing/`. Make the folder
  when the interest starts ("I like to write poetry"), and put nothing in
  it to hold it open: git keeps it from its first piece on.
- **A file is named as they name the piece**, with their capitals and
  spaces, leaving out only what a file name cannot hold, such as `/` or
  `:`. When a piece gets a title, or a new one, its file takes it, and
  `words` with it.
- **Their own way wins.** When they ask for another name or place, such
  as `writing/poems`, `Poetry`, or everything in a folder called `Words`,
  move what is there with `git mv`, put `words` right on each page, and
  save it all in one commit. Where only the capitals of a name change,
  go by way of another name, because some computers take the two for
  one folder: `git mv ../Writing ../writing-moving`, then
  `git mv ../writing-moving ../writing`. Keep what they asked for as
  their preference, `writing-user-pref`, as `centered-setup` describes,
  so that the next folder is theirs too.
- **A kind they want kept somewhere else** is their preference as well,
  such as song lyrics in a repository that the band can open.
  `writing-user-pref` says which kind, in their words, and
  `writing-repository` says how it is kept there.
- **What is there already stays.** Where they have folders of their own
  for their writing, a new piece goes where the ones like it are.
  Nothing of theirs is moved or renamed to fit.
- **What a tool keeps there is a sign.** When you look at where the
  words are, look at what else that folder holds, and at the top of the
  repository it is in. Something there that is a tool's own, such as
  `.obsidian/`, is a sign that they use that tool, the same as if they
  had said so. Follow `skill-finder` for a skill that adds to this one
  for that tool.

The first time a file is made there, say where it is, in a sentence.

> **You:** It's in your Centered folder, under Writing and then Poems.
> You can open it with anything you like.

## Reading it, and saving it

1. **Read the file as it is now**, each time. They may have written
   there since, in any tool.
2. **Save what they wrote there themself first**, as it is, in a commit
   of its own under the folder's name, such as
   `poems: what they wrote in The Kiln`. This shows what is waiting,
   with their own folder in place of `Writing` when they have one:

   ```bash
   git -c core.quotePath=false status --short -- ../Writing
   ```

   Saving is yours to do: it is not asked about, and not mentioned. Do
   the same when `sync_instance.py` lists a file there as `uncommitted`,
   or the folder itself under `tell_first`.
   That goes for plain text, which is what writing is kept as. A
   picture, or a document that some other program made, is theirs like
   anything else beside the instance, and `plain-text-records` says what to
   do about one.
3. **Make your change, and save the file and its page together**, in one
   commit, each named by its path, as `plain-text-records` says:

   ```bash
   git add -- "../Writing/Poems/The Kiln.md" records/interests/poems/pieces/the-kiln.md
   ```

- **A file there with no page** is a piece all the same, one they
  started themself. Save it with the rest, and read it when they ask.
  Start its page when there is something to keep on it.
- **A file that is not where its page says** was moved or renamed by
  them. Find it, put `words` right, and say nothing.
- **Where git leaves a piece out by a rule,** they said that it stays
  here: leave it so, and never add it with `-f`.
- **A piece changed in two places** holds what was written in both, as
  `plain-text-records` has it for a note beside the instance. Where two
  ways of saying one thing stand there, show them, and ask which one stays.
- **A page that still holds the words of its piece** is from before they
  were kept this way. The first time you change that piece, or when they
  ask where it is, move its words to a file, as they are, and leave the
  notes on the page.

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
  is enough: "Can I help you write the first draft?" A no is an answer
  for now: nothing more is offered while they are writing this piece,
  and it is never a door that stays shut. While they are giving you
  their words, keep them and stay out of the way. How they like it done
  every time is kept as a preference (`writing-user-pref`), as
  `centered-setup` describes.
- **Mark what is yours.** Everything that came from you, in the piece
  or in its notes, is in square brackets that begin with your name, so
  that they can see at a glance whose words are whose:
  `[EF: The kiln ticked as it cooled.]`.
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
- **Show it, and check as you go.** They may never open the file, so put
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

A piece while they are working on it. Its file,
`Writing/Essays/the headphones one.md`:

```markdown
It was the wren that did it.

[EF: It lives by the bins, and it is louder than you would think.]
```

And its page in the records, `essays/pieces/the-headphones-one.md`:

```markdown
---
name: the headphones one
state: started
words: ../Writing/Essays/the headphones one.md
---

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

This skill starts small on purpose. None of what follows is done, asked
about or brought up until the person asks:

- keeping one kind of their writing in another repository, to share with
  people they choose: `writing-repository` adds that to this skill;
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

Something coming up, a reading or a class, is a plan, kept by `plans`
with `about` linking to the interest, so it shows with everything else
on their day. A piece they want ready for a day is a task with that day,
kept by `tasks`. What happened is already dated by `at`.

## Private, and only theirs

- **Private**: what they want kept quiet is marked as `plain-text-records`
  says for any sensitive record, on the page or the line it is about. A
  whole folder can be marked on its `about.md`.
- **Only theirs**: whether a skill of their own for this is ever offered
  to Centered, which only the person says.

## When it grows

An interest can grow from something mentioned now and then into a
special interest they go deep on. Follow their lead, and never push it
either way.

- **One or several is theirs.** Asked whether they have to keep it all
  together, the answer is no, in a sentence: any part can be an interest
  of its own, now or whenever they like. Nothing is set up first.
- **Splitting.** When they say one is really two ("keep my poems apart
  from the stories"), start a folder for each, in the records and for
  the words, move the pages, files and log lines that belong there, and
  fix every link to them and each `words`, in one commit. Copy a page to
  its new folder first: then
  `../plain-text-records/scripts/change_id.py merge OLD NEW` points its
  links there, and you delete the old page. What they gave no side for
  stays where it is. Nothing else is renamed.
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

- "What am I writing?": the pieces that are `started` or `waiting`, in
  every folder or the one they name, and any file there that has no page
  yet. One that is still an idea is called an idea.
- "Where was I?": the last few lines of the piece, word for word, and
  what comes next when the notes say so.
- "What did it say before?": the history of its file, `git log -p -- FILE`,
  and before its words were moved there, of its page.
- "Where is it?": the folder and the file, as they would see them in a
  list of files.
- "What's coming up?": the plans about it, and the tasks about it that
  have a day.

When nothing is kept yet, say so in one sentence and stop there: no
offer to start keeping it, nothing about what else is kept, and
nothing invented.

> **You:** Nothing's kept about that yet.

Answer in a sentence or a short list, in their words.

## Gotchas

- **Nothing from the records goes in a file there**: no note, no link to
  a record, nothing they told you about their life. A file of theirs can
  be opened by any tool they use, and one day by other people.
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
  can be kept by `making-music`. Their word for it decides: what they
  call writing stays here. A fan work has a page in `fandoms`, which
  keeps none of its text: the words they give you stay here.

If the skill named is not here, follow `skill-finder`.

Commit under the folder's name, such as `poems:`, with this skill's
`Skill:` line.
