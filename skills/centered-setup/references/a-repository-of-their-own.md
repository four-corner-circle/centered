# A repository of their own

The home of an instance is a private repository of the person's own, on
GitHub. Nobody needs one to begin: setup starts them in the folder they
are in, and this step comes once they have started. Read this page when
it is time for that, and when a repository of theirs comes up on the way.
`setup_instance.py home` words every part of it, with the name for a new
one and the link that makes it filled in. This page says what to do.

In some apps you can make a repository or bring one in, and in some only
the person can. For all of them:

- **Signing in is theirs to do**, and so is letting your app open a
  repository of theirs, a new one too: in their browser or in the app's
  own window. Where either is missing, say so in a sentence, with how
  your app does it, and wait. Never ask for a password, a code or a key.
- **Where they do something in the app**, say where it is, if you know.
- **Where a repository's name is not enough** for you to find it, ask
  once for its address: "Would you open it in your browser and copy me
  the address from the top? It looks like github.com/your-name/my-notes."

## The offer

Make it once they have told you two or three things and those are kept,
one message after the other, and never in the reply right after the
hand-over. Or, with `--going`, as soon as they say that they are about to
go. Keep what they just told you first.

```bash
python3 scripts/setup_instance.py home
```

They have heard once, at the end of setup, that all of it is in this one
chat or folder for now. Do not go on about it: the offer says what it
takes, and that later is fine.

**A not now is an answer for now.** Say what `home --later` prints, and
keep the offer as `system-checkup` keeps one, as
`records/personhood/questions/a-home-on-github.md` with `state: paused`
and the day under `asked`. It comes back as `nudges` says under "An offer
that comes back": on a sign from them, such as another device, a new chat
or what would become of all this, or by itself after a while. For this
one a while is about a week, sooner than for other offers, since until
then all of it is in one place. Someone who comes back to this same chat
on another day begins a new conversation, as that rule counts them. On
the day it was made, a goodbye gets no second offer: a plain goodbye is
enough. Once it is there, set it to `done`.

**Someone who wants none of it on GitHub** is never pressed. On their own
computer, say once what "Away from GitHub" in `SKILL.md` says. In a chat,
say in a sentence that all of it is only in this one chat, and that a
drive, a server or another host of their own can be its home as well.
Keep the offer in the same way: it comes back on a sign from them.

**An instance that was kept on one computer before this step was there**
gets no first offer. Its setup commit names a `centered-setup` before
0.53.0, and they have heard "Away from GitHub". The same goes for one that
they took off the place it was kept at. It comes back as after a not now.

## Making it

Their yes is enough: ask nothing more. Someone who has told you that they
have no GitHub account starts with that: "No GitHub account yet", below.
`home --yes` first looks whether anything can be sent to GitHub from
here, and prints the name under `new`: it is called that, unless they
give it another name.

1. **Make it yourself, where you can**: with a tool of your app's GitHub
   connection that makes a repository, or with `gh`, where
   `gh auth status` says that it is signed in:

   ```bash
   gh repo create harbor --private
   ```

   It is private, under their own account, and has nothing in it. Say
   nothing of how it was made. Where your app puts up a form for it
   instead, fill in the name, set it to private, and say:

   > Here's the form for it, with the name filled in. Keep it private,
   > press the button there, and I'll go on from there.

2. **Where you have no way to make one, or GitHub says no**, it is theirs
   to make. One try is enough: a no from GitHub means that your app was
   not given that right, and another way round is not yours to look for.
   Say what `home --yes` printed under `say_if_you_cannot`: it has GitHub's
   own page for it, with the name and "Private" filled in. Then wait. There
   is no hurry, and nothing to say twice.
3. **Where the name is taken**, look at the one that has it. With
   `.centered` at its top it is one they use Centered in: "They already
   use Centered", below. Otherwise ask what to call the new one.

Then bring the two together, as below.

## No GitHub account yet

Where you know that they have none, and they say yes, start there. Ask
nothing about it: they may have made one since, and will say so.

> It starts with a free account, which you make here:
>
> https://github.com/signup
>
> GitHub is a website that keeps folders like this one online. When you
> have it, tell me, and I'll give you the link for the rest.

Where it comes up only once they have the link, say in a sentence what
GitHub is, from `if_asked`, if they ask, and then:

> No hurry, it can wait for another day. When you have one, tell me here,
> and I'll give you that link again.

Go on with whatever else they came for meanwhile, and keep the step as a
not now, with the day. When they have an account, run `home --yes` where
they have had no link yet, and otherwise say what `home --link` prints.

## This app cannot send

Some apps let things be brought in from GitHub and nothing be sent there.
`home --yes` finds that out before anything is made, and prints
`"part": "cannot_send"` with what to say. `{setting}` in it is yours to
fill: where that setting is in this app, and which choice lets you send,
as [`why`](../../plain-text-records/references/keeping-in-step.md#can_send-false-and-why)
says for `blocked`. Where you cannot look that up, name the kind of setting
and not where it is: "It's the one for which websites I may reach, and the
choice that allows any website lets me save there." When they say that it is
changed, run `home --yes` again. Where they cannot change it, or would
rather not, that is a not now. They need no text of it all to take along:
this chat holds it, or the folder on their own computer.

Where it comes out only once the repository is there, since a push prints
`"why": "blocked"`, say the same words then, and push again once it is
changed.

## Bringing the two together

What they have been using stays where it is, and is sent from there.

1. **Where the app has to be given a repository** before you can reach it,
   bring the new one into this conversation, or have them add it. That may
   put a copy of it somewhere. That copy is not used: leave it, and where
   it landed inside the folder of this instance, keep git from listing it:

   ```bash
   echo "/NAME/" >> "$(git rev-parse --absolute-git-dir)/info/exclude"
   ```

2. In the instance's own folder, with the address the repository has on
   GitHub:

   ```bash
   git remote add origin https://github.com/OWNER/NAME.git
   python3 scripts/setup_instance.py moved
   ```

   Use `git remote set-url origin` for one that was kept somewhere else.
   Add `--attested` to `moved` where you made the repository private
   yourself, or where your app shows that it is private and theirs. Where
   neither is so and `moved` prints `unknown`, ask them, as
   [looking again](looking-again.md) says. Where it prints
   `"organization": true`, read "Other people work in it" first. Then commit
   the page it wrote, as `instance: kept somewhere new`, with the `Skill:`
   line and the names line.
3. **Join the two.** First see what is in it already:

   ```bash
   git fetch origin
   git ls-tree --full-tree --name-only origin/main
   ```

   Where git knows no `origin/main`, `git ls-remote --symref origin HEAD`
   names its main branch, and prints nothing for one with nothing in it: go
   on to 4. With `.centered` on the list they use Centered there: do as "They
   already use Centered" says, and join nothing. Where `git shortlog -sn
   origin/main` names other people, read "Other people work in it" first.
   Otherwise, if there is only a README they ticked a box for as well:

   ```bash
   git merge --allow-unrelated-histories -X theirs -m "instance: joined with what was here" origin/main
   ```

   The message ends with the same two lines. Everything of theirs is then
   beside the instance in this folder, a page that both had is theirs, and
   what you kept so far comes along with its history. Run
   `setup_instance.py let-through`, which sees that no rule of theirs leaves
   any of it out, and commit what it wrote.
4. Send everything:

   ```bash
   python3 ../plain-text-records/scripts/sync_instance.py push
   ```

5. Run `setup_instance.py home --done`. Where it prints `missing`, do as
   its `do` says and tell them nothing yet. Otherwise say what is under
   `say`.

**Where GitHub says that it is not found**, though they say that it is
there, it has another name, or your app was not let in to it. Ask nothing
about whether it is private. Take the address out again, with `git remote
remove origin`, say in a sentence that you can't see it from here yet, and
ask for its address, or give them the link again with `home --link`.

## One they already have

Their naming it is their answer. If they have not said which, ask: "Which
one? Its name is enough."

**During setup**, bring it in, as "The folder" says, and look at it before
anything is kept there: with `.centered` at its top, "They already use
Centered" is what to follow, and where `look` prints `"organization": true`, or
`git shortlog -sn HEAD` names other people, read "Other people work in it"
first. See whether it is in line, as below. Then run `ask` there with
everything in `so_far`. Where it holds other
things, add `--here`: they chose it, and are not asked again whether it goes
there. Leave that out where an organization owns it or other people work in
it: `ask` then says what is still to be settled.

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

> Your garden page from Tuesday isn't in with the rest yet. Shall I put it
> in, just as it is?

- **Yes:** commit what is not committed yet, and go on. It goes in with
  the first thing you save.
- **No, or they don't know:** leave it, and write nothing here. Nobody has
  to sort anything out before they can begin, so have them begin somewhere
  else: "Then I'll leave it just as it is. Let's start in a new place of
  its own." If they would rather have it here, they come back whenever it
  suits them, and you go on from where you were.

Other branches stay as they are. Somebody who speaks of branches
themselves is answered in the same words, and hears that everything here
is kept on main.

**Once they have started**, bring the two together, as above: step 3 joins
them, and nothing of theirs changes. Go on in the folder you are in. A clone
of it that they have on this computer gets the instance the next time it is
brought up to date.

## They already use Centered

Theirs is the one, and it comes as it is. Where you can see their
repositories, look for the one with `.centered` at its top before you ask
anything, and bring that one in. Ask only where you find none, or two.

- **You can bring it in.** If they have not said its name, ask: "Then
  yours is the one, and it comes just as it is. What's your repository
  called?"
- **Only they can:**

  > Then yours is the one, and it comes just as it is. Add it to this
  > conversation, or start another conversation with it, and we'll go
  > on from where you left off.

If they do not know its name, it is most often `centered`, or what they
call their system.

**Where it has no home on GitHub yet**, all of it is only where they began,
and it cannot come here. Set nothing up here, and send them back there, to
that chat or to that folder on their own computer:

> Then all of it is in the chat you began in. Go back to that one, and
> we'll give it its home on GitHub there. After that, any chat will do.

Once it is here, `look` says `"set_up": true`, and there is nothing to
do. Where it prints `set_up_there` instead, run
`setup_instance.py join`, which brings the instance into this folder.
Ask none of the questions, and write none of the answers they may have
given before it came up: their own settings stay as they are. Say "It's
here, just as you left it.", and where you made a folder for it on their
own computer, say which one:

> It's here, just as you left it. On this computer that's the folder
> "my-harbor", in your home folder. Next time, start our conversation in
> that folder, and I'll pick up where we left off.

Then go on as `AGENTS.md` says for an instance that is set up, from the
top of that part. Where they had been set up afresh here before it came
up, keep in theirs what they have told you since, each thing with its day,
as `everyday-capture` says, and keep nothing more in the other.

## Other people work in it

A repository that other people work in, or a project's, is not the one,
whatever else they answered. Centered keeps the whole of it in step on
its main branch, and whoever can read it can read their records. Say so
in a sentence, and ask whether you may go with a new one. Never try
Centered there either.

## The folder

This is for a repository that is brought in, one of theirs or the one
they use Centered in.

- **On their own computer**, one that is there already is used in the
  folder it is in. For any other, stay out of Documents and off the
  Desktop: iCloud Drive or OneDrive often keeps those in step, and that
  can break a repository. Clone it into a new folder named after it, in
  their home folder. In step 5, tell `hand-over` where the folder is, with
  `--folder-in`.
- **On any other machine**, work in the folder it lands in.

Run every script from that folder from now on. Where your shell goes
back to another one after each command, begin each with `cd FOLDER &&`.
Leave out an `--attested` or a `--here` that they said of another
repository. Where `look` says `unknown` for one that GitHub shows you is
private and their own, do not ask them to check it: add `--attested`.

**Where it cannot come into this conversation**, not by you and not by
them, what you have from them would not get there. So give them one
message to begin the next one with, holding their agreement, each answer
and each thing you have kept, with its day, in a box of its own to copy:

> Now start a new conversation with it, and paste this in. It has your
> answers and what you've told me, so nothing is asked twice.

```
Set me up. I agree to the terms. Call me Rowan. My full name is Rowan
E. Hale. Call the system Harbor, and you're EF. Send nothing back to
the people who make 4C² Centered. On 3 December I had lunch with Dee.
```

A name they left out is said as well: "No full name."

Never make the repository public, and never put it under an
organization unless they ask for that. A private repository somewhere
other than GitHub can do as well, if they bring one up: say what "Away
from GitHub" in `SKILL.md` says, and give `hand-over` `--away-said` in
step 5.

## The folder is gone

In many apps a chat runs on a machine that goes when the conversation
does. Someone who comes back to the same chat may find the folder gone,
and the conversation still has every word they said. Where it has its home
on GitHub, bring that in, as "The folder" says. Where it has none yet, put
it back from the conversation:

1. Run `start` in an empty folder with the options it had before, and with
   `--agreed-on` and the day they agreed, such as 2026-12-03. Ask nothing,
   and leave out `hand-over`, whatever `then` says. Take the first look at
   your platform again, as step 4 of the skill says.
2. Keep again what they told you, each thing with the day they said it, as
   `everyday-capture` says, and a not now to the offer with its day. Skills
   that came on the list since setup are added again as you go.
3. Say in a sentence that it is all here again, from what they told you in
   this chat, and go on with what they came for. The offer comes when "The
   offer" says, and rests after a not now as it says there.
