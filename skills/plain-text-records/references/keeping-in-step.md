# Keeping in step: the unusual results

Read this when `sync_instance.py` prints one of the keys below, or fails.
The everyday results are in the skill itself, under "Keeping in step".

## Contents

- [What the script has already done](#what-the-script-has-already-done)
- [`both_kept`: one thing changed in two places](#both_kept-one-thing-changed-in-two-places)
- [`joined`](#joined)
- [`taken_out`](#taken_out)
- [`stayed_removed`](#stayed_removed)
- [`kept_renamed`](#kept_renamed)
- [`took_remote`](#took_remote)
- [`uncommitted`](#uncommitted)
- [`tell_first`](#tell_first)
- [`gone`](#gone)
- [`only_here`](#only_here)
- [Not my journal](#not-my-journal)
- [`still_to_go`](#still_to_go)
- [`look_again`](#look_again)
- [`another_there`](#another_there)
- [`inside`](#inside)
- [`waiting_for_main`](#waiting_for_main)
- [`"pushed": false`](#pushed-false)
- [`"can_send": false`, and `why`](#can_send-false-and-why)
- [The script fails](#the-script-fails)

## What the script has already done

When two places have both saved since they last met, the script merges
them in one commit, `instance: bring together changes made in two places`.
Almost always the two touched different things and nothing more is
printed than `"merged": true`.

Some places start every conversation on a branch of their own. The
script works the same there: it brings in what the instance's main branch
has, which `other_branch` names, and sends what is here to that branch.
What another place could only send to a branch of its own is brought in
as well, and `also_from` names those branches. Once the main branch
holds all of such a branch, the script removes it from where the instance is
kept, and `tidied` names it. None of these keys needs anything from
you.

What became of a record goes by what each place did, commit by commit. One
that was renamed in one place and added to in the other is one record,
under its new name, with what was added in it. Something of their own beside
the instance goes by its path alone: a page that was moved on one computer
and written in on the other is there in both places afterwards. Nothing of
it is lost, and there is nothing to say.

When both changed the same lines of one file, the script settles the
file itself, so that no file is ever left holding conflict markers, and
prints what it did. Nothing was lost in any of these: both versions are
in the history, and the keys below say where each one is now.

In everything that follows, the person hears about it only where this
page says so, and never in git's words. No file names, no "merge", no
"conflict", no "branch". They used their instance from two places, which is
exactly what it is for. Nothing here is their doing or their job.

## `both_kept`: one thing changed in two places

Each entry has a `path` and where the other version was `kept`.

**A record** (a Markdown file under `records/`) keeps one version as its
content. What the other place had instead is at the end of the same
file, under the heading `## Two versions`, as a diff: a line starting
`-` is in the record above, and a line starting `+` is what the other
place had.

Read both. Then:

- **Both can be true together.** One place added that Dee likes
  walnut cake, the other that she has a new dog. Write the record so
  that it holds both, in the shape its skill gives, remove the
  `## Two versions` section, and commit
  (`people: bring together two versions of Dee's record`, with that
  skill's `Skill:` line and this one's). Say nothing.
- **One has a name that someone has left behind.** That place had not
  heard yet. The record's id has the new one already: write the record
  with that name and with what else the other place added, remove the
  section, and commit. Say nothing, and never ask which name is right.
- **They cannot both be true.** One says she loves a coffee and walnut
  cake, the other that she cannot eat nuts. Do not choose. Leave the
  section where it is, and:
  1. Keep a question for the person, as `system-checkup` describes
     under "Questions only the person can answer", with `about` pointing
     at the record. Word it as the system's slip: "I have two versions
     of what Dee can eat."
  2. If the person is here, tell them in **one sentence**, at the end of
     your reply to whatever they came to say. It says what the two
     versions are, in plain words, and that both are kept, and it may
     end by asking which is right: "I have two versions of what Dee can
     eat, a coffee and walnut cake in one and no nuts in the other, and
     I've kept both: which is right?" One sentence, with nothing before
     it to announce it and nothing after. Then mark the question `asked`
     with today's date. It is not raised again.
  3. If nobody is here (a scheduled run), say nothing. The question
     waits like any other.
  4. Commit the question (`people: keep two versions of Dee's record
     until they say`), with a `Skill:` line for this skill and one for
     `system-checkup`, each with its version, and the names line.
- **When they say which is right**, now or weeks later, with or without
  being asked: put the record right, remove the section, set the
  question to `done`, and commit.

While the section is there, treat what it disagrees about as not known.
Do not suggest the walnut cake.

**Any other file of the person's own**, such as a user skill or a
preference, keeps one version, and the diff is in a file under
`set-aside/` named by `kept`. Handle it the same way, with one
difference: a standing instruction or a user skill is never blended by
guesswork. If the two do not plainly add up, tell the person in one
sentence and follow the version in the file until they say. When it is
settled, delete the `set-aside/` file in the same commit.

**A file that is not text in UTF-8** in either place, such as a photo, or
a page an older program saved, is not taken apart. There is no diff:
`kept` is the other version itself, whole and just as it was. Where it is
a page, read both versions as `system-checkup` says for a file that is
`not readable as text`, save what comes of them as UTF-8, and handle it
the same way.

**A file beside the instance**, whose `path` begins `../`, is something the
person keeps in the same repository. A note of theirs, in `.md` or `.txt`,
is not listed: it holds what was written in both places, without what either
took out, and there is nothing to say. A line that both changed is there in
both ways, one below the other. Only of a value at its very top that both
changed, one of the two stands, unless it is a list. Any other file, such as
a board or a picture, holds the version from the instance's main branch, and
what the other place had is in a file under `set-aside/` in the same way.
Never blend the two or choose between them. Tell the person in one sentence,
at the end of your reply, that it was changed in two places, that the file
holds one version and that you have kept what the other had, and change it
only as they say. Then delete the `set-aside/` file, in a commit of its own.

## `joined`

Both places changed the same `.jsonl` log. Every line from both is kept,
as often as each was written, and a line either place took out stays
out. Nothing to do, and nothing to say.

If two of the lines plainly record the same thing, once from each
place, leave them. `system-checkup` sees to things recorded twice.

## `taken_out`

Each entry has a `path`, a log that was joined, and a `line` that was in
it when the two places last met. Neither has that line now, and they do
not have the same in its place. One may have taken it out and the other
have changed it, and nothing but reading can tell. Look in the log for
the same thing in other words:

- **It is there once.** See what each place did with it, in
  `git log -p -- records/personhood/log/2026-12.jsonl`. Where one took it
  out and the other, which had not heard, changed it, take it out: what
  a person asked to have forgotten must never come back. If it went only
  because another line holds it, put what was added into that one first.
  Where neither place took it out, leave it.
- **It is there twice.** Each place changed it in its own way. Make one
  line of the two that holds all that both say. Where they cannot both
  be true, leave both and keep a question for the person, as `both_kept`
  says for a record.
- **It is not there.** There is nothing to do.

Commit what you changed by itself, as the skill that keeps the log would.
Say nothing to the person.

## `stayed_removed`

One place removed a file, and the other changed it or gave it another
name. It stays removed: a person who asked for something to be forgotten
must never find it back because another place had not heard yet. Only one
of their own beside the instance stays where somebody has written in it
since, and that one is not listed.

See why it went, and what the other place had done to it meanwhile. Where
that place had renamed it, look by the name it had before as well:

```bash
git log --full-history --format='--- %s' -p -- records/personhood/people/sam.md
```

- **It was to go, or nothing says why it went.** Leave it so, and say
  nothing by yourself. If the person asks after it, or speaks of it as
  something you should know, tell them in one sentence that it was
  removed from another place, and offer to put it back.
- **It went because another record holds it now**: the two were brought
  together, or it was written again under another name. Put what the
  other place added into that record, in a commit of its own. Say
  nothing.
- **It held two records**, one of them under `## Two versions`, because
  each place had given a new one the same name, and only one was to go.
  Give the other a file of its own again. Say nothing.

## `kept_renamed`

One place renamed a record, or the folder it is in, and the other place
did something to the same record or folder in the meantime. Nothing was
removed for that. Each file listed is kept:

- A record each place renamed its own way is there under both names.
  They are one record: bring them together under the name that fits
  what the person last said, in a commit of its own, as the skill that
  keeps that record would.
- A record one place renamed, where the other has one of its own by the
  new name, is there under its old name too, with what that other place
  wrote in it. Put that into the renamed one, in the same way.
- A record one place added to a folder the other renamed is in the
  folder under its new name. That is where it belongs: nothing to do.
- A file whose name ends in `~` and a word or two of git's is one a
  folder took the place of. Read it, and keep what it holds where it now
  belongs.

Where the path begins `../`, it is a page of their own that a folder took
the place of, such as `Plan~.md` beside the folder `Plan.md`: leave it just
as it is. Say nothing to the person.

## `took_remote`

What Centered keeps for the instance took the version on the instance's main
branch: `settings.md`, or a list kept under `catalogs/`. When it was
another place's own branch that was brought in (`also_from`), that is
the version this place already had. `manifest.json` keeps every skill
either place lists. Nothing to say.

If `manifest.json` is listed, follow `skill-updates` at this
conversation's quiet moment as usual. Its check puts right anything
that is out of step with what the plugin carries. If `settings.md` is
listed and this conversation changed a setting, look at whether that
setting still stands, and set it again if not.

## `uncommitted`

Files here were changed and never committed, most likely by a
conversation that ended before it saved. The script will not bring two
places together on top of them, so nothing was pulled. Where this
place is on a branch of its own, what was already committed here was
sent to that branch meanwhile, and is safe there.

Look at each one with `git diff`. Commit what is a finished change, as
the skill that would have made it would (one commit per topic, with its
`Skill:` line). A file that was taken out of the folder by hand is such a
change: commit that it is gone. What is plainly broken or half-written is
the checkup's to mend: follow `system-checkup` for an `uncommitted`
fault. Never throw a change away to get past this. Then run the script
again.

Where one of them holds git's markers (`<<<<<<<`), something was stopped
half-way through bringing two places together, and nothing in that file
is a change to keep. `git merge --abort` puts the instance back as it was
before, and the script then brings the two together whole.

A path that begins `../` is beside the instance: something of the person's
own, which the script saves along by itself. It is listed where that could
not be done just now, as when they were typing in it, or another program had
git busy. Beside `tell_first`, it waits for their answer to that. Otherwise
run the script again, and say nothing. Where one stays listed, it stays only
here, as `only_here` says, and another place has sent something under the
same name. Until that has room, nothing comes here any more. So give the one
here another name where it is, such as `01-05 (here).md`, run `push --stays`
with that name, and say so in a sentence, in place of what "Not my journal"
has:

> Your page from today is called "01-05 (here)" now, since one of that name
> came from your other computer.

Where it is a folder that came, say that:

> Your page "Journal" is called "Journal (here)" now, since a folder of that name
> came from your other computer.

If nothing can be committed and the script still stops here, work from
what is here and treat it as `"reached": false`.

## `tell_first`

Something of the person's own is beside the instance, and they have not
said yet whether it may go along. So the script saved none of it, and lists
what is there. What is in a folder that a skill keeps for them, such as
`Writing`, you save as that skill says, and say nothing of it. For anything
else, ask one of two things at the end of your reply, once in the
conversation. "ok" is an answer to both. With `diary` beside it, which lists
what is a journal by its name:

> Your letters can go to GitHub with the rest, and so can what you add later.
>
> Shall your "Journal" stay only on this computer?

Otherwise:

> Your letters can go to GitHub with the rest, and so can what you add later.
> Only you can open them there.
>
> Is that all right, or should one stay here?

Say what they plainly are in place of "letters", or "other things in this
folder" where you cannot tell, and the name of the place where it is not
GitHub. In a chat that has a machine of its own, pass `diary` by and ask the
second one: what stays there is gone when the chat is. Then go by what they
answer:

- **"ok", "hm ok" or a yes, in any words:** what `diary` names stays. Without
  it, all of it goes. Run `push --told`, with a `--stays` for each that stays,
  and go by "Not my journal" below.

  ```bash
  python3 scripts/sync_instance.py push --told --stays 'Journal'
  ```
- **A name:** that one stays as well, in the same way.
- **A no:** to the first, the journal goes along too: run `push --told`. To the
  second, ask in a few words which one should stay, and wait.
- **They don't know:** a journal stays, as for a yes. Otherwise run nothing, and
  say that it all stays here for now.
- **Something else, and nothing about it,** is no answer: run nothing, go on
  with the talk, and say no more of it. The next conversation lists it again,
  and you ask again then. The same goes with nobody here.

What is sent once stays in the history for good: that is why nothing goes
before this. What they answered at the step on GitHub counts here as well.

## `gone`

So many of their own files are gone from this folder at once, or hold
nothing any more: more than ten, and more than a fifth. Or fewer, on a
computer that cannot hold the name of one of them, such as Windows, where git
may never have written the others. No other place loses them until they have
answered. All else goes on as ever, and what they write
meanwhile is saved along. Ask at the end of your reply, at most once in a
conversation, with the number it prints:

> 21 of your notes are gone from this folder, or empty. I still have them.
>
> Shall I put them back?

- **Yes, or they don't know:** run `push --put-back`, and say how many are
  back, with the number under `put_back`:

  > 35 of your notes are back. If one is still missing, tell me, and I'll
  > look further back.

  It writes over nothing of theirs. What is under `not_put_back` is not back:
  name it in the same reply. Something else may be in its place, and then it
  is still in their other places, and is counted here again. Or it had stayed
  only here, and was nowhere else. Say that, also where a page is missing from
  something that stays only here:

  > Your journal was only ever on this computer, so I have no copy of it.
- **They moved them, or want them gone:** say "Then they go from your other
  computers too, and I can bring them back whenever you like.", and let them
  go with the next run: `push --let-go`. The history still has them.

With nobody here, keep it as a question, as `system-checkup` says.

## `only_here`

Files of their own that stay in this place, each listed here once: one of
50 MB or more; one that holds passwords or keys, by its name alone; one with
all the words of something they left out, as "Not my journal" says; a link; a
folder that is a repository itself and has no home of its own; one that
cannot be read; and a second one whose name differs only in capitals, for
which a Mac or Windows has no room. What an app or a computer keeps for
itself is never listed, and neither is what they left out themselves. Say it
once, at the end of your reply, with nothing for them to do:

> This stays only on this computer: "film.mp4".

With more than one, it is "These stay only on this computer:", and their
names. In a chat that has a machine of its own, say instead:

> This is only in this chat, and goes when it does: "film.mp4".

While its home on GitHub is being made, `home` of `centered-setup` says it
for you. With nobody here, keep it for the next conversation, as
`system-checkup` says.

**"Send it along":** where only its name held it back, run this, with its
name as it is there. Anything else stays where it is, and the script prints
`stays` for it: say so in a few words.

```bash
python3 scripts/sync_instance.py push --goes 'Passwords.md'
```

## Not my journal

Whatever they want to keep only where it is, at any time, is one run, with
its path from the top of the folder, as it is there. "Keep Recipes here"
says the same, where Recipes is a folder of theirs. Where you cannot tell,
ask: "Only on this computer, like your journal?"

```bash
python3 scripts/sync_instance.py push --stays 'Journal'
```

Name all of it in one run, each thing with a `--stays` of its own. From then
on, also where nothing can be reached just now, what they write in it stays
where they write it, here and on each of their computers that has heard of it
since, which looks before it saves anything. Nothing is taken away. Go by
what it prints:

- **`stays`:** say so, in the words for a folder, whose name ends in `/`
  there, or for a page:

  > Your folder "Journal" stays only on this computer, for as long as it's
  > called that.

  > Your page "Journal" stays only on this computer, for as long as it's called
  > that.

  While its home on GitHub is being made, say neither: `home` of
  `centered-setup` names it once that is there, with the others that stay.
- **`sent_before` as well:** some of it was saved before this. Say instead:

  > From now on, what you write in your journal stays on the computer you
  > write it on. What it says today is on GitHub already.

  With `"remote": false`, none of it is there yet: say that what it says
  today goes along, and nothing they write from now on.
- **`not_there`:** nothing here has that name, so nothing of theirs was
  saved. Look for what they mean, and run it again with its name, before any
  other run. Where it is not in this folder, say this, and run it again
  without it: on any other computer of theirs it stays as well.

  > Your journal isn't in this folder. It stays on the computer it's on.
- **It fails:** then it does not stay yet, and nothing of theirs was saved.
  Put right what it says, and tell them nothing before it is so.

In a chat that has a machine of its own, leave out "on this computer", and
say of it that it is only in this chat, and goes when it does.

It goes by the name. Something new that has all its words in its own name
stays as well, wherever it is, and is named once: "Journal 2027", "Old
journal", "Journal copy". Under other words, such as "Evening pages", it goes
along: where they have you move, rename or copy it, run this for the new name
straight after, before any other run. Where they want none of their things to go along, name
each one at the top, and tell them that something new goes along unless they
name it, too.

## `still_to_go`

So many of their own files wait for the next run. Each run takes only as
much as gets there soon, the smallest first, so that a run your app cuts
off has lost nothing. And a new one of 5 MB or more waits until two minutes
after it was written in: it may still be on its way into the folder. Run
`push` again until this is gone, in the background where your app can, and
go on with what they came for. Say nothing. Where a run prints no
`"pushed": true`, the rest can wait for the next conversation.

## `look_again`

The instance would be sent somewhere nobody looked at, so nothing was
brought in and nothing sent. The address it is kept at was changed, it was
given a second place to be sent to, it was set up with no remote and has
one now, or this is a new clone and the place it leads to does not have
the instance. Follow "Looking again" in `centered-setup` before anything
else. Run the script again once the new place is recorded as safe.

Never send it another way meanwhile, such as with a push of your own.
What is committed here is safe here, and goes once somebody has looked.

## `another_there`

The place this instance is meant to be kept at already holds something else,
which did not begin from it. So nothing was brought in from there, and
nothing will ever be sent there. Tell the person once, in plain words: the
place their instance was to be kept already has something else in it, so
what they save is kept here only for now. Ask where they would like it
kept, and follow "Looking again" in `centered-setup` once they say.

## `inside`

The instance's folder is not at the top of the repository it is in: it was
put in a folder further down, by hand. Setup always makes it at the
top. That repository's branches, hooks and settings may not be the
instance's to keep in step, and it may be shared with other people, so the
script did nothing, and does nothing there: nothing was brought in, and
nothing is sent.

Go on working from what is here. Commit as always, and name the files
in the commit itself, so that nothing else that is staged in that
repository goes with them:

```bash
git commit -m "..." -- records/personhood/people/sam.md
```

Tell the person once in the conversation, in a sentence or two and
plain words: their records are kept inside something larger, so they
are saved here and no longer sent on, and whoever shares that larger
thing can read them. Offer to move them to a private place of their
own. On a yes, follow `centered-setup` from the start in a new folder,
in a repository of its own, and copy `records/` across, into
`.centered/records/` there, before running it: setup keeps records that
are already there.

## `waiting_for_main`

Where the instance is kept would not take what is here on its main branch.
Some places let a conversation send to a branch of its own and nowhere
else. So the script sent it to this place's own branch there, and
`waiting_for_main` counts the commits the main branch does not have
yet. The same is printed when all that the main branch lacks is what
another place sent to a branch of its own: that is safe there too.

They are safe. Every other place brings them in from that branch when
it next looks, as this one brings in theirs, and every run of the script
tries the main branch again first. So carry on, run `push` after each
commit as always, and say nothing to the person: what they saved is
saved, and their other places get it.

Do not try another way to get it onto the main branch: no force, no
change to the remote, no pull request for the person to see to. It gets
there when a place that may send to the main branch next looks, and
`system-checkup` tries again by itself (`off-main`).

If the person asks why the place their instance is kept shows an older
state, or more than one branch, tell them in a sentence or two, in plain
words: from here you can only save beside the rest, all of it is kept,
and it joins the rest when a place that may write there next looks.

## `"pushed": false`

The remote was reached and would not take what is here, on any branch.
The commits are safe here, and `waiting_to_push` counts them. Treat it as
`"reached": false`: say so once, in a few words, and keep trying after
each commit. Do not force anything, and do not change the remote.

## `"can_send": false`, and `why`

`"can_send": false` comes from a pull, in a place that has sent nothing
yet: what is kept elsewhere can be read here, and nothing can be sent from
here. Nothing is lost yet, so tell the person before you keep the first
thing in the conversation. `why` also stands beside `"pushed": false`
or `"reached": false`, and says more than either: go by it, and leave out
that what you save will go there next time, since it will not until
something is changed.

Say it once in the conversation, in two or three calm sentences at most:
that what you save stays in this folder for now, and the one thing that
would change it. It is the app's doing, never theirs.

| `why` | What stands in the way | What to tell them |
|---|---|---|
| `blocked` | Something on the way, nearly always the app's own rule about which sites, or which repositories, it may reach. Some apps let things be brought in and nothing be sent. | That the app has a setting for what you may reach. Name it as the app does, from what its makers say, and which choice lets you send. Say in a clause that the choice is about every site and not only this one, where it is. |
| `sign_in` | Nobody is signed in, here, to where the instance is kept. | For GitHub on their own computer, run `setup_instance.py home --yes --own-computer` of `centered-setup`: it prints what to say, and how they sign in. Anywhere else say that you need to be signed in there from this app, and how this app does that. Never ask for a password or a key in the conversation. |
| `refused` | Where the instance is kept said no: the account used here may read it and not change it, or it is closed to changes. | That the account you are signed in with here may not save there, and to look at what that account may do. |

As the makers of Cowork described it in December 2026, for instance, the
setting is under Settings, Capabilities: "Which sites to allow". There
"Standard download sites only" lets you bring an instance up to date and send
nothing, and "Any website" lets you do both. Look at what
[its page on network access](https://claude.com/docs/cowork/guide/network-access)
says now before you go by this. Never change such a setting yourself, and
never look for a way round one.

> I can read your records here, but this app won't let me save back to
> where they're kept. That's its setting for which sites I can reach.
> Until it's changed, anything I keep stays in this folder.

**Where the folder will not last,** as in an app that makes a new one for
every conversation, what is only in it is gone when the conversation ends.
Say that too, before you keep anything. If they go on, keep things as
always, and before the conversation ends give them the text of what was
saved, to be kept from a place that can send. Never say it is saved
without saying where.

If they leave it as it is, that is fine. Commit as always, run `push`
after each commit, and say no more about it in this conversation. The first
one that gets through takes everything with it.

## The script fails

Exit code 1 means this is not a set-up instance: there is nothing to keep
in step. Nothing in a file called `manifest.json` can prove whose it
is, so a folder is an instance only where that file reads as a list of skills
and `settings.md` has the privacy line that setup writes, and the script
says which is missing. In a project of another kind that is all there
is to it. In the person's own instance, nothing is sent or brought in until
`centered-setup`'s restore has put the file back ("An instance that was set
up before" in its `SKILL.md`): run it, commit, and run the script again.
What was saved in the meantime is sent then.

Exit code 2 means git failed in a way the script does not handle, and
the instance was put back as it was. It says what git said. Work from what
is here, commit as always, and treat it as `"reached": false`. Never
try to repair it by rewriting history, forcing a push, or deleting and
cloning again. Where it says that another run is writing, or was ended as it
did, a page here may be half written for now: commit only what you wrote
yourself, by its name, and run the script again ten minutes later. It takes
back by itself what was begun.
