# A repository of their own

Records start in a private repository of the person's own, on GitHub.
Read this page when `ask` prints `"step": "place"`, which is when every
question is settled and what they told you still needs a place, and when
they say that they already use Centered. The script words the question,
with a name for a new one and the link that makes it filled in. This
page says what to do at each answer.

In some apps you can make a repository or bring one in, and in some only
the person can. For all of them:

- **Signing in is theirs to do**, and so is letting your app open a
  repository of theirs, a new one too: in their browser or in the app's
  own window. Where either is missing, say so in a sentence, with how
  your app does it, and wait. Never ask for a password, a code or a key.
- **Where they do something in the app**, say where it is, if you know.
- **Where a repository's name is not enough** for you to find it, ask
  for its address.

## A new one

Their yes is enough, and so is leaving it to you: ask nothing more. It
is called what `ask` printed under `new`, unless they give it another
name.

1. **Make it yourself, where you can**: with a tool of your app's GitHub
   connection that makes a repository, or with `gh`, where it is signed
   in:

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
   Say what `ask` printed under `if_you_cannot`: it has GitHub's own page
   for it, with the name and "Private" filled in. Then wait. There is no
   hurry, and nothing to say twice.
3. **Where the name is taken**, look at the one that has it. With
   `.centered` at its top it is the one they use Centered in: "They
   already use Centered", below. Otherwise ask what to call the new one.
4. **Bring it in**, as "The folder" says.

## One they already have

Their naming it is their answer. If they have not said which, ask: "Which
one? Its name is enough." Bring it in, as "The folder" says. Where it
holds other things, add `--here` to what you give `ask`: they chose it,
and are not asked again whether it goes there. Leave it out where `look`
prints `"organization": true`, or where `git shortlog -sn HEAD` names
other people: `ask` then says what is still to be settled.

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
top of that part.

## No GitHub account yet

Where they do not know what GitHub is, say that first, in a sentence,
from `if_asked`. Where they have not had the link yet, give it next, as
`if_you_cannot` has it: it says where an account is made.

> No hurry, it can wait for another day. When you have one, tell me here,
> and I'll give you that link again. Until then, say "just let me try it"
> to look round with made-up sample data; nothing of yours is kept.

In a folder that holds Centered itself, say the first two sentences only.

The day they have one, say what is under `if_you_cannot` again, without
its last paragraph, which is about an account. Then go on as "A new one"
says.

## Other people work in it

A repository that other people work in, or a project's, is not the one,
whatever else they answered. Centered keeps the whole of it in step on
its main branch, and whoever can read it can read their records. Say so
in a sentence, and ask whether you may go with a new one. Never try
Centered there either.

## The folder

- **On their own computer**, a repository that is there already is used
  in the folder it is in. For any other, stay out of Documents and off
  the Desktop: iCloud Drive or OneDrive often keeps those in step, and
  that can break a repository. A new one, or the one they use Centered
  in, can go into an empty folder that they opened anywhere else, or one
  that holds only what trying put there, but not into one that your app
  made for this conversation: run `git init -b main` and
  `git remote add origin ADDRESS` there. Otherwise clone it into a new
  folder named after it, in their home folder. Always clone one that
  holds other things already: what is saved in a folder that began empty
  would never reach it. In step 5, tell `hand-over` where the folder is,
  with `--folder-in`.
- **On any other machine**, work in the folder it lands in.

Run every script from that folder from now on. Where your shell goes
back to another one after each command, begin each with `cd FOLDER &&`.
Run `look` there, and then `ask` with everything in `so_far`, but for an
`--attested` or a `--here` that they said of another repository. Where
`look` says `unknown` for one that you have just made private yourself,
or that GitHub shows you is private and their own, do not ask them to
check it: add `--attested`.

**Where it cannot come into this conversation**, not by you and not by
them, their answers would go with it. So give them one message to begin
the next one with, holding their agreement and each answer, in a box of
its own to copy:

> Now start a new conversation with it, and paste this in. It has your
> answers, so nothing is asked twice.

```
Set me up. I agree to the terms. Call me Rowan. My full name is Rowan
E. Hale. Call the system Harbor, and you're EF. Send nothing back to
the people who make 4C² Centered.
```

A name they left out is said as well: "No full name."

Never make the repository public, and never put it under an
organization unless they ask for that. A private repository somewhere
other than GitHub can do as well, if they bring one up: say what "Away
from GitHub" in `SKILL.md` says, and give `hand-over` `--away-said` in
step 5.
