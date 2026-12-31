---
name: writing-repository
description: "Adds one thing to the writing skill: some of a person's writing can be kept in a git repository of its own, private and apart from the repository their records are in, so that they can let people they choose into it, such as a band into the song lyrics, or publish from it. Use whenever they say they want a kind of writing, or one piece, kept in another repository, a vault or a folder of its own, name one they have already, ask to move writing there or back, or ask who can see it, and every time a piece is read, drafted, edited or finished in a folder whose about.md names a repository."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.3.8"
  centered-type: interest
  centered-enhances: writing
---

# Writing in a repository of its own

This adds one thing to `writing`: some of what they write can be kept
somewhere other than the top of the repository their records are in.
Read `writing` first. Everything there stands, above all whose words are
whose.

That repository holds their records too, so letting someone into it lets
them into everything, and nothing is published from it. A repository of
its own is for writing that other people are to open: song lyrics that a
band works on, or the pieces a site is made from.

It begins when they ask for it, or say yes when `writing-publishing`
asks to move a piece that is to go out, and never before. Do not offer
it otherwise.

## What is kept there

- **A kind of writing, all of it**, when they say so: "my lyrics go in
  the band's repository". That is their preference. Keep it in
  `writing-user-pref`, in their words, as `centered-setup` describes, so
  that every piece of that kind is kept there from then on, the next new
  one included.
- **One piece**, when it is to go out and its kind is kept with the rest
  of their writing. The others stay where they are, and so does the next
  new one.

The page of a piece says which, in `words`:

| `words` | Where the file is |
|---|---|
| `../Writing/Poems/The Kiln.md` | Beside the instance, with the rest of their writing, as `writing` keeps it. |
| `poems/the-kiln.md` | In the repository that the folder's `about.md` names, from its top. |

## What goes where

| In the writing repository | In the records, as before |
|---|---|
| The words of each piece kept there, one file each | The page of the piece: its `name`, `state` and `for`, its notes, and `words`, the file its words are in |
| What their own tools want at the top of a page, such as a title or a date | What happened to it, the plans about it, the people in it |

A piece kept there has this page in the records:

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
  folder for that kind of writing is enough, named as `writing` names
  one, and the file as well.

## Which repository

The `about.md` of each folder with a piece kept there names it, once:

```yaml
repository: https://github.com/rowan-hale/writing
```

When it is only on one computer, that is its folder instead, as seen from
the top of the instance: `../../writing`. In each place the instance is used, the
repository is a folder beside the repository the instance is in, never inside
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
from the top of the instance. Once an `about.md` names the repository, a look also
brings in what they saved there from another place.

| It says | What to do |
|---|---|
| `"ok": true`, beside `unknown` or `public` too | Go on, and say nothing about it. |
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
`privacy: public` beside the address, so that the look lets you go on.
What belongs in the records is still held back.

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

Where the repository cannot be reached, keep what they give you in the
notes on the piece's page, in the records, and put it in its file when
it can.

## Moving in, and out

- **In**: put `repository` on the folder's `about.md` first, with their
  word that it is private when they gave it, and then look. For each piece
  that is to move, put its file there, as it is, and save. Then take the
  file out of the repository their records are in with `git rm`, and put
  `words` right on its page, in one commit. Notes stay where they are.
- **Out** is the same, the other way: the file comes back to where
  `writing` keeps that kind, and `words` says so. When no piece of the
  folder is left there, `repository` comes off its `about.md`, and when
  they no longer want that kind kept apart, the line comes out of their
  preference. Nothing is deleted from the other repository unless they
  ask.

"What did it say before?" is the history of its file where it is now, and
before it was moved, of the file it was in then: `git log -p -- FILE`.

## Gotchas

- **A page of theirs with no page in the records** is still their writing.
  Read it when they ask about it. Start its page in the records only when
  there is something to keep.
- **Other things in it**, such as a site or an app's settings, are not
  writing. Leave them, unless they ask.
- **Someone else can open it.** Who is let in is theirs to choose, in the
  repository's own settings, and nobody is let in that they did not name.
  When they say that others can open it, such as an editor or a band,
  what `writing` says about a gift still holds.
- **On a phone** the way in is talking to you, once Centered is there
  too: "Use it from more than one place" in Centered's `README.md` says
  how. A conversation in the cloud may begin with nothing of theirs open.
  Once it has the same repository, what you save there is on their
  computer the next time it is brought up to date.

Commit in the records under the folder's name, such as `poems:`, with this
skill's `Skill:` line and `writing`'s beside it.
