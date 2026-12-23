# A repository of their own

Records start in a private repository of the person's own, in a folder
that holds nothing else. Read this page when what `look` printed says
this folder is not that place:

- **`others` is above 0.** It counts what is at the top of the folder,
  or of the repository the folder is in, besides the person's own
  Centered files, what a new repository may start with, such as a
  README, and what an app or an editor keeps for a folder it has
  opened, such as `.claude`, `.agents`, `.vscode` or `.idea`. What
  those hold is left as it is: setup commits only what it wrote. Above
  0, this is something else, perhaps their home folder or a project of
  their own, and what was kept here would go wherever that goes.
- **`"holds_centered": true`.** The folder holds Centered itself: its
  repository, a fork of it or a copy of it. Records are never kept in
  one, whoever can read it.
- **`kind` is `local-only`.** The folder is in no repository, or in one
  that is kept nowhere else.

Never set up or try it here. If they came for something else, help
with that and say nothing about setting up. Otherwise say so in two or
three calm sentences: Centered keeps their records in a private
repository of their own, in a folder that holds nothing else; nothing
has been kept yet; and you can set that up with them now. Then:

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
   it, and in step 5 tell `hand-over` where it is, with `--folder-in`.
3. **Look again** from that folder, and go on as `SKILL.md` says: on
   `private`, or on `unknown` once they have said in so many words that
   it is private and secure. Where the repository already holds their
   copy, set up from another place, `look` prints `set_up_there` and
   `ask` stops: run `setup_copy.py join`, which brings the copy into
   this folder as it is, and ask nothing.

Never make the repository public, and never put it under an
organization unless they ask for that.
