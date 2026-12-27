# A repository of their own

Records start in a private repository of the person's own. Read this
page when this folder is not that place:

- **`"holds_centered": true`.** The folder holds Centered itself: its
  repository, a fork of it or a copy of it. Records are never kept in
  one, whoever can read it.
- **`kind` is `local-only`.** The folder is in no repository, or in one
  that is kept nowhere else.
- **They say other people work in the repository, or that it is a
  project's.** `others` above 0 only says that it holds other things,
  and things of their own are welcome there, such as notes they keep:
  setup leaves them as they are and commits only what it wrote. A
  repository that other people work in is another matter. Centered
  keeps the whole of it in step on its main branch, and whoever can
  read it can read their records.

Never set up here. If they came for something else, help with that
and say nothing about setting up. Otherwise say so in two or three
calm sentences: Centered keeps their records in a private repository
of their own; nothing has been kept yet; and you can set that up with
them now.

Trying it first is another matter. A folder that is only in no
repository yet, or in one kept nowhere else, is a fine place to look
round, since nothing of theirs is written: say in the same reply that
they can look round first with made-up sample data, by saying "just
let me try it", and follow "Trying it first" in `SKILL.md` if they do.
Never try it in a folder that holds Centered itself, or in a
repository other people work in.

To set up:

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
2. **The folder.** An empty folder can be the one, and so can one that
   holds only what trying put there: run `git init -b main` and
   `git remote add origin ADDRESS` there. Otherwise clone the
   repository into a new folder named after it, beside the person's other
   folders, and work in that folder from now on: run every script from
   it, and in step 5 tell `hand-over` where it is, with `--folder-in`.
3. **Look again** from that folder, and go on as `SKILL.md` says: on
   `private`, or on `unknown` once they have said in so many words that
   it is private and secure. Where the repository already holds their
   instance, set up from another place, `look` prints `set_up_there` and
   `ask` stops: run `setup_instance.py join`, which brings the instance into
   this folder as it is, and ask nothing.

Never make the repository public, and never put it under an
organization unless they ask for that.
