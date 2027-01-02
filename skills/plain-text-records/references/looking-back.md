# Looking back through the records

The records say how things are now. The git history says how they got
there. Between them, most questions about the past can be answered without
anything extra having been stored.

Run these from the top of the person's instance.

## Which source answers which question

| The person asks | Look in |
|---|---|
| When did something *happen*? | The `at` of log lines and the dates inside records |
| When did I first *mention* or *record* it? | Git history |
| What did a record say before? What changed? | Git history |
| What was going on during a stretch of time? | Both: log lines for that period, and commits made in it |
| What did I say about Dee, or about anything that a note of their own may speak of too? | The records, and the notes beside the instance. Say which one it is from |

No note of theirs is opened for its own sake, only for what they asked. One
that they said is to stay only where it is, which the `.gitignore` at the top
names in a line such as `/Journal`, is not read or searched for it either,
unless they ask for it by its name.

A commit's date is when something was written down. If the person recorded
on Tuesday that they repotted a plant on Sunday, the commit says Tuesday and
the log line says Sunday. Answer with the one they asked about.

Often only the written-down date exists. Then give it as the answer, with
a few words saying what it is: "You noted the move on 11 November." That is
enough: "you noted" already tells them what kind of date it is. Do not
add a sentence about what you do not have, and do not ask the person to
supply the real date.

## Commands

**When a thing was first recorded**

```bash
git log --diff-filter=A --date=short --format='%ad %s' -- records/interests/houseplants/plants/boston-fern.md
```

**Everything that changed about one thing, oldest first**

```bash
git log --reverse --date=short --format='--- %ad %s' -p -- records/interests/houseplants/plants/boston-fern.md
```

Where the file has been given another name since, these two begin at the
day of that. `git log --diff-filter=R --name-status --relative` shows the name
it had before: give the command both names, and it goes back to the
first day. Do not use `--follow`, which can take one record for another
much like it.

**When a particular fact appeared or disappeared**

```bash
git log --date=short --format='%ad %s' -S'bathroom' -- records/
```

`-S` finds commits that added or removed that exact text. Follow it with
`git show <commit>` to see the before and after.

**What a record said on a given day**

```bash
git show "$(git rev-list -1 --before='2026-10-31 23:59' HEAD)":./records/interests/houseplants/plants/boston-fern.md
```

**What was recorded during a period**

```bash
git log --since='2026-11-01 00:00' --until='2026-11-30 23:59' --date=short \
  --format='%ad %s' -- records/
```

Add `--stat` to see which files each commit touched.

**What happened during a period, from the logs**

Read the month files that cover the period, for example
`records/interests/houseplants/log/2026-11.jsonl`, and filter on `at`.

**Everything recorded about one interest**

```bash
git log --date=short --format='%ad %s' -- records/interests/houseplants/
```

**What one skill has recorded**

```bash
git log --date=short --format='%ad %s' --grep='^Skill: people '
```

## If the history looks short

```bash
git rev-parse --is-shallow-repository
```

`true` means this session has only the most recent history. Fetch more with
`git fetch --deepen=500`, or tell the person that older history is not
reachable from here. Do not present a cut-off history as the whole story.

## Answering

The history keeps the names that people have left behind. Look by them,
and say the name they have now, also of the time before it. A name there
that is on no record now may be one: the command above that shows a
file's earlier name says whose it was.

Answer what was asked in a sentence or two, in the person's terms: "You
noted moving the fern to the bathroom on 11 November. Before that it was
by the bedroom window." Leave out commit ids, commands and times of day
unless they ask how you know. Do not end with a question.
