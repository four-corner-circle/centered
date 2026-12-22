# Erasing something from the history

Read this when the person has asked for something to be erased from the
history itself, after hearing what that means, as the skill says under
"When the person wants something forgotten". It is the one time history
is rewritten, and the one time anything is sent by force.

## Contents

- [What it reaches, and what it does not](#what-it-reaches-and-what-it-does-not)
- [Before anything is changed](#before-anything-is-changed)
- [Erasing](#erasing)
- [Afterwards](#afterwards)

## What it reaches, and what it does not

Say these to the person first, in plain words, and go on only if they
still want it.

- It cannot be undone.
- It takes whole files out of every commit: a record, under every name
  it was ever kept under. A line inside a file that stays, such as one
  line of a log or a mention in someone else's record, is not erased
  this way. Take that out in an ordinary commit, and say that the
  history still holds it.
- It reaches this place and where the copy is kept. Any other place that
  holds the copy in a folder of its own still has the old history until
  it is next used: then it sees that the history was replaced, and lets
  go of the old one by itself.
- Where the copy is kept may go on holding what was erased for a while,
  out of sight, until that host clears it away by itself.

## Before anything is changed

1. Bring everything together:

   ```bash
   python3 scripts/sync_copy.py pull
   ```

   Go on only if it prints none of `uncommitted`, `"reached": false`,
   `"pushed": false`, `waiting_for_main`, `waiting_to_push` and
   `look_again`. Then all that every place has saved is here and on the
   main branch, and no branch waits beside it. If it prints one of
   them, this place cannot do it now: say so, and that it can be done
   from a place that may write to their main copy.
2. `MAIN` below is the copy's main branch: `other_branch` if the script
   printed it, otherwise `branch`. See that nothing else of this copy's
   is kept there:

   ```bash
   git ls-remote --heads origin
   ```

   Only `MAIN` should be listed, with the branch the repository starts
   from where that is another, and any branch that is not this copy's
   at all. If a branch of this copy's is still there, stop: a place has
   something waiting that has not come in.
3. Find every name the file has had:

   ```bash
   git log --format= --name-only --diff-filter=AR -- 'records/personhood/people/alex*' | sort -u
   ```

## Erasing

Run these one after another, with nothing between them. Above all, do
not run `sync_copy.py` until the main branch has been replaced: a run of
it in between would bring the old history straight back.

```bash
OLD=$(git rev-parse refs/remotes/origin/MAIN)
FILTER_BRANCH_SQUELCH_WARNING=1 git filter-branch --force --prune-empty \
  --index-filter 'git rm -q --cached --ignore-unmatch -- "PATH" "AN EARLIER NAME"' -- HEAD
git for-each-ref --format='%(refname)' refs/original | while read ref; do git update-ref -d "$ref"; done
git log --oneline HEAD -- "PATH" "AN EARLIER NAME"
```

The last command prints nothing when the file is gone from every
commit. If it prints anything, put things back with
`git reset --hard "$OLD"` and look again at the names. Nothing has left
this place yet.

Then replace the main branch where the copy is kept, and let go of the
old commits here:

```bash
git push --force-with-lease=refs/heads/MAIN:"$OLD" origin HEAD:refs/heads/MAIN
git update-ref refs/remotes/origin/MAIN HEAD
git reflog expire --expire=now --all
git gc --quiet --prune=now
python3 scripts/sync_copy.py pull
```

If the push is refused, someone has saved from another place in the
meantime, or this place may not replace the main branch. Put things
back with `git reset --hard "$OLD"`, and start again from "Before
anything is changed".

## Afterwards

Tell the person, in a few plain sentences and none of git's words:

- It is gone from the records and from their history, here and where
  the copy is kept.
- Any other computer or phone that keeps the copy in a folder of its own
  still has it until the copy is next used there. It then lets go of it
  by itself, and does not bring it back. To be rid of it sooner, that
  folder can be deleted and the copy fetched afresh.
- Where the copy is kept may hold on to it out of sight for a while. On
  GitHub, only GitHub's own support can clear it at once.

Read any record again before you go by it: every commit since the file
first appeared has changed.
