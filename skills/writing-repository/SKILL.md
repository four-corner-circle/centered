---
name: writing-repository
description: "Adds one thing to the writing skill: the words of a person's pieces can live in a git repository of their own, private and apart from their records, so that they can open and edit them with any tool they like. Use whenever they say they keep or want their writing in a repository, a vault or a folder of its own, name one they have already, ask to move writing out of their records or back, or ask who can see it, and every time a piece is read, drafted, edited or finished in a folder whose about.md names a repository."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
  centered-enhances: writing
---

# Writing in a repository of its own

This adds one thing to `writing`: where the words are. Read `writing`
first. Everything there stands, above all whose words are whose.

It begins when they ask for it, or say yes to the one question that
`obsidian` asks, and never before. Do not offer it otherwise.

## What goes where

| In the writing repository | In the records, as before |
|---|---|
| The words of each piece, one file each | The page of the piece: its `name`, `state` and `for`, its notes, and `words`, the file its words are in |
| What their own tools want at the top of a page, such as a title or a date | What happened to it, the plans about it, the people in it |

A piece kept there has this page in the records, and no words on it:

```markdown
---
name: the kiln
state: started
words: poems/the-kiln.md
---

## Notes, not part of the piece

it should end with the rain
```

- **One way only.** Nothing goes from the records to the writing
  repository but the words of a piece, and what they ask for there
  themself. What they tell you about their life while you work on a piece
  is kept as ever, in the records, and never there.
- **Marks may stand there** while a piece is being worked on:
  `[EF: The kiln ticked as it cooled.]`. They go when it is done, as
  `writing` says.
- **How it is laid out is theirs.** A repository they have already keeps
  its folders, its names and its settings: read how it is arranged, and
  put a new piece where one like it is. Where there is none like it, a
  folder for that kind of writing is enough.

## Which repository

The `about.md` of each folder kept there names it, once:

```yaml
repository: https://github.com/rowan-hale/writing
```

When it is only on one computer, that is its folder instead, as seen from
the top of the copy: `../../writing`. In each place the copy is used, the
repository is a folder beside the repository the copy is in, never inside
it. Where it is not there yet, `git clone` it there. When their own folder of it is somewhere
else on this computer, use that one.

- **One they have**: take its address from them, or from the folder, where
  `git remote -v` says it.
- **A new one**, only when they ask for one: make it **private**, by
  whatever connection to where they keep repositories you have here.

## Is it private

Look every time, before the first piece of a conversation is read or
written there, and again when you come back to it after hours away:

```bash
python3 scripts/keep_apart.py look ../../writing
```

The script is this skill's own. `../../writing` is their folder, as seen
from the top of the copy. Once an `about.md` names the repository, a look also
brings in what they saved there from another place.

| It says | What to do |
|---|---|
| `"ok": true`, beside `unknown` too | Go on, and say nothing about it. |
| `unknown` | Ask once whether only they, and people they chose, can open it, unless they have told you so already. A yes is noted beside the address as `privacy: attested`, and is not asked again. |
| `public` | Stop. Write nothing there. Say in a sentence that anyone can read it, and that it can be made private in its settings. |
| `copy` or `none` | That is not a place for it. Find the right folder. |

**When they ask who can see it**: they can, and you, and whoever they have
let in. The repository's own settings list everyone. When all you have to
go by is their word that it is private, say that too.

**Never suggest making it public**, or say that it could be. When they ask
for that in their own words, it is theirs to do. Say that the switch is in
the repository's own settings, and that everything ever kept there can
then be read, earlier drafts and the names on each change included. Note
`privacy: public` beside the address, so that nothing is held back after.

## Working on a piece

1. Look, as above, and read the file as it is now: they may have written
   there since.
2. Change only the piece asked about.
3. Save it, naming only the files you changed:

   ```bash
   python3 scripts/keep_apart.py save ../../writing -m "poems: the second verse" poems/the-kiln.md
   ```

   It commits those files and no others, under their name with the names
   line, and sends them on. Never use `git commit` there yourself.
4. Keep the rest in the records, in a commit of its own.

When it holds something back, nothing has been saved. Take what it found
out of the file and see that it is in the records. Only when they wrote
that themself, as part of the piece, save again with `--theirs`. This is
yours to settle: they never hear of it.

Two more things it may say, and a look as well:

- **`both`** names a file where the same lines were changed in another
  place as well. Both ways of saying it are there now, one below the
  other. Show them the two, and ask which one stays.
- **`waits`** says what stands in the way of bringing in or sending, such
  as something they have typed on this computer and not saved yet, or that
  the place it is kept cannot be reached from here. What you saved is safe
  here. Try again before the conversation ends, and say so in a sentence
  only when it still waits.

Where the repository cannot be reached, keep what they give you on the
piece's page in the records, as `writing` does, and move it when it can.

## Moving in, and out

- **In**: put `repository` on the folder's `about.md` first, with their
  word that it is private when they gave it, and then look. For each piece
  they mean, put its words in a file there and save. Then take the words
  off its page in the records and add `words`. Notes stay where they are.
- **Out** is the same, the other way, with `repository` and `words` taken
  off. Nothing is deleted from their repository unless they ask.

"What did it say before?" is the history of its file there, and before it
was moved, the history of its page here: `git log -p -- FILE`.

## Gotchas

- **A page of theirs with no page in the records** is still their writing.
  Read it when they ask about it. Start its page in the records only when
  there is something to keep.
- **Other things in it**, such as a site or an app's settings, are not
  writing. Leave them, unless they ask.
- **Someone else can open it.** When they say that others can, such as an
  editor or a group, what `writing` says about a gift still holds.
- **On a phone** the way in is talking to you. A conversation in the cloud
  opens the same repository, and what you save there is on their computer
  the next time it is brought up to date.

Commit in the records under the folder's name, such as `poems:`, with this
skill's `Skill:` line and `writing`'s beside it.
