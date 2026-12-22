# When a plugin carries the skills

Where Centered is installed as a plugin, its skills stay in the plugin,
and the person's copy holds only their own files: their records, their
settings, `manifest.json` and any skills of their own. `look` says so
with `"plugin": true`. Everything in `SKILL.md` holds, except as this page
says.

## A private repository, in a folder of its own

Here, records start in a private repository, in a folder that holds
nothing else. Two things in what `look` printed say whether this folder
is the one:

- **`others`** counts what is at the top of the folder besides the
  person's own Centered files, what a new repository may start with,
  such as a README, and what an app or an editor keeps for a folder it
  has opened, such as `.claude`, `.agents`, `.vscode` or `.idea`. What
  those hold is left as it is: setup commits only what it wrote. Above
  0, the folder is something else, perhaps their home folder or a
  project of their own, and what was kept here would go wherever that
  goes. Never set up here. If they came for something else, help with
  that and say nothing about setting up.
- **`kind`** is read as the table in `SKILL.md` says, except that
  `local-only` does not go on: a folder that is in no repository is not
  where records start.

When either one stops you, say so in two or three calm sentences:
Centered keeps their records in a private repository of their own, in a
folder that holds nothing else; nothing has been kept yet; and you can
set that up with them now. Then:

1. **The repository.** If you can make one on their GitHub, through your
   platform's GitHub connection or the `gh` command, offer to, once:
   "Shall I make a private repository called my-harbor for your
   records?" Use the name they would like their system to have, or
   `centered` when they have not said. Make it only on a yes: private,
   under their own account, and with nothing in it. Otherwise tell them
   how: on GitHub, "New repository", a name, "Private", and nothing
   else. Then ask for its address. A private repository somewhere other
   than GitHub can do as well, but say what "Away from GitHub" in
   `SKILL.md` says, and give `hand-over` `--away-said` in step 5.
2. **The folder.** An empty folder can be the one: run `git init -b main`
   and `git remote add origin ADDRESS` there. Otherwise clone the
   repository into a new folder named after it, beside the person's other
   folders, and work in that folder from now on: run every script from
   it.
3. **Look again** from that folder, and go on as `SKILL.md` says: on
   `private`, or on `unknown` once they have said in so many words that
   it is private and secure. Where the repository already holds their
   copy, set up from another place, `look` prints `set_up_there` and
   `ask` stops: run `setup_copy.py join`, which brings the copy into
   this folder as it is, and ask nothing.

Never make the repository public, and never put it under an
organization unless they ask for that.

## Five questions, not six

The app brings Centered's updates with the plugin, and its settings for
the plugin say when: nothing in the copy can hold them back or let them
in. So `ask` leaves out the question about updates, and `--updates` is
left out of every command. The hand-over says nothing about updates:

> You're set up, Rowan: nothing sent back. From here you just talk.

If they said anything about updates during setup, a choice or a
question, add `--about-updates` to `hand-over`: it then tells them
where that is set. Later on, `skill-updates` says what to tell them.

## Trying it first

`try` works the same way, in that folder, and copies the samples from
the plugin. Git does not leave them alone here: commit `trying.md` by
itself, and nothing under `records/`. Without a shell, copy the sample
records from `records-sample/` at the top of the plugin.

## What `start` writes

The same `start`, run from that folder, with the options `ask` printed
and no `--updates`. It writes
`manifest.json`, which names the plugin and lists its core and method
skills (an interest skill joins the list when it is wanted, as
`skill-finder` says),
`settings.md`, which says where updates come from in place of that
choice, and the person's own record, and makes `records/`. Nothing of
Centered's goes in the copy: no skills, no catalog and no pages, so
there is nothing to make read-only. It refuses, and writes nothing, in a folder that holds other
things (exit 5) or one that is in no repository yet (exit 4).

It commits that and sends it on, as `SKILL.md` says. The first send is
the repository's first commit, and on GitHub it makes the branch `main`,
whatever branch this conversation began on.

## Being found next time

Nothing goes in the copy for this: the plugin gives an assistant what it
needs at the start of a conversation. The person's records are in this
folder alone, though. `hand-over` says so, by the folder's name, and
that it is the one to open you in from now on: leave `--next-time` out.
If you made the folder in this conversation, somewhere other than where
the conversation began, add `--folder-in "WHERE"`, with where it is in a
few words that fit after "in", such as "your Documents folder".
