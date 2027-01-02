# A repository of their own

The home of an instance is a private repository of the person's own, on
GitHub. `setup_instance.py home` makes one, or has them make it, and words
every part of that. This page has what may come up beside it. For all of it:

- **Signing in is theirs to do**, and so is letting your app open a
  repository of theirs: in their browser or in the app's own window. Where
  either is missing, say so in a sentence, with how your app does it, and
  wait. Never ask for a password or a key.
- **Where they do something in the app**, say where it is, if you know.
- **Where a repository's name is not enough** for you to find it, ask
  once for its address: "Would you open it in your browser and copy me
  the address from the top? It looks like github.com/your-name/my-notes."
- Never make a repository of theirs public, and never put it under an
  organization unless they ask for that.

## One they already have

Their naming it is their answer. If they have not said which, ask: "Which
one? Its name is enough."

**Before they are set up**, go on in it. On their own computer, one that is
there already is used in the folder it is in. Clone any other into a new
folder named after it, in their home folder, and never in Documents or on
the Desktop: iCloud Drive or OneDrive often keeps those in step, and that
can break a repository. On any other machine, work in the folder it lands
in. See whether it is in line, as below. Then run `ask` there with
everything in `so_far`, and without an `--attested` or a `--here` that they
said of another one. Where it holds other things, add `--here`: they chose
it, and are not asked again whether it goes there. Leave that out where an
organization owns it or `git shortlog -sn HEAD` names other people: `ask`
then says what is still to be settled. Where GitHub shows you that it is
private and their own, add `--attested`.

**Once they are set up**, run `home --at OWNER/NAME`. What is in it comes
beside the instance in the folder you are in, a page that both had is
theirs, and what you kept so far goes along with its history. A clone of it
that they have on this computer gets the instance the next time it is
brought up to date. Where notes of theirs are in the folder you are in as
well, and it holds more than a README, `home` joins nothing, and what is here
gets a home of its own.

**Brought in line first**: from here on you look after the whole
repository, on its one main branch, and hand it back if they ever stop.
What you save sends all that this place holds to that branch, so see that
nothing goes with it that they did not mean to:

```bash
git fetch origin main
git status --short
git log --format='%as %an: %s' --name-only FETCH_HEAD..HEAD
```

Its main branch may have another name, such as `master`. Nothing printed,
or only what you saved yourself: go on, whatever this place's branch is
called, since some apps give every conversation one of its own. Anything
else is most often a slip, a change that never made it in with the rest.
Ask about it in one short question, with no word of git:

> Your garden page from Tuesday isn't in with the rest yet.
>
> Shall I put it in, just as it is?

- **Yes:** commit what is not committed yet, and go on. It goes in with
  the first thing you save.
- **No, or they don't know:** leave it, and write nothing here. Nobody has
  to sort anything out before they can begin, so have them begin somewhere
  else, with `--new-folder`: "Then I'll leave it just as it is. Let's start in
  a new place of its own." If they would rather have it here, they come back
  whenever it suits them, and you go on from where you were.

Other branches stay as they are. Somebody who speaks of branches
themselves is answered in the same words, and hears that everything here
is kept on main.

## Other people work in it

A repository that other people work in, or a project's, is not the one,
whatever else they answered. Centered keeps the whole of it in step on
its main branch, and whoever can read it can read their records. Say so
in a sentence, and ask whether you may go with a new one. Never try
Centered there either.

## None of it on GitHub

That is theirs to say, and they are never pressed. Say once what "Away from
GitHub" in `SKILL.md` says. In a chat, say in a sentence that all of it is
only in this one chat, and that a drive, a server or another host of their
own can be its home as well. Where things of theirs are beside the instance,
they hear that those go along, and are asked what should stay, before anything
goes to such a place, too: `tell_first` in `plain-text-records` has the words.
Run `home --later`, say nothing of what it
prints, and add a line to the page it wrote,
`records/personhood/questions/a-home-on-github.md`: "They want none of it on
GitHub." Then it comes back only on a sign from them.

Where they have such a place, tell git where it is (`git remote add origin
ADDRESS`), and go on with [looking again](looking-again.md).

## An instance from before the offer was part of setup

It has no home, and no page on the offer among the questions. Offer it one,
once, at a calm moment, as `nudges` says for an offer that comes back: `home`
has the words. Somebody who took theirs off the place it was kept at gets no
offer. They ask when they want one.

## Their notes, on a second computer

Where notes or other things of theirs came with their records, say one
sentence more after the "Welcome back", and the second where an older copy of
them is on this computer already:

> What you change in the notes in that folder comes along whenever we talk.
> Your older folder "My notes" stays as it is.

Where the `.gitignore` at the top names something of theirs, in a line such
as `/Journal`, say as well, if nothing of that name is in the folder:

> What you keep only on your other computer, like your journal, is still only
> there.

And if it is, since some of it was sent before they said so:

> Your journal is here as it was when it last went along. What you write in it
> stays on the computer you write it on.

Never bring the instance into that older one, and never join the two.

## An app that has to be given a repository

Some apps reach only the repositories that were given to this conversation.
Once the new one is there, bring it in, or have them add it, with its name,
and say where that is in the app:

> Add "Centered" to this conversation, and I'll go on there.

That may put a copy of it somewhere. That copy is not used: leave it, and
where it landed inside the folder of this instance, keep git from listing it:

```bash
echo "/NAME/" >> "$(git rev-parse --absolute-git-dir)/info/exclude"
```

**Where it cannot come into this conversation**, not by you and not by them,
nothing of theirs can go there from here. Have them start a new conversation
with it and say "set me up" there. Where they have told you things already,
give them those to paste in, each with its day, in a box of its own to copy:

```
Set me up. I agree to the terms. Call me Rowan. On 3 December I had
lunch with Dee.
```

## The folder is gone

In many apps a chat runs on a machine that goes when the conversation
does. Someone who comes back to the same chat may find the folder gone,
and the conversation still has every word they said. Where it has its home
on GitHub, `ask` finds it. Where it has none yet, put it back from the
conversation:

1. Run `start` in an empty folder with the options it had before, and with
   `--agreed-on` and the day they agreed, such as 2026-12-03. Ask nothing,
   and leave out `hand-over`, whatever `then` says.
2. Keep again what they told you, each thing with the day they said it, as
   `everyday-capture` says. Where they had said not now to a home, run
   `home --later`, and say nothing of what it prints. Skills that came on the
   list since setup are added again as you go.
3. Say in a sentence that it is all here again, from what they told you in
   this chat, and go on with what they came for.
