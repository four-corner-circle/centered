# Sample records

Centered comes with a small set of invented records, in
`records-sample/`. Each is marked: `sample: true` in a thing's
frontmatter, `"sample": true` on a log or word line. They are there so
that a person can explore before they set up. Trying Centered copies
them into `records/`, where the skills read them and git leaves them
out, and setup removes every one of them.

## Before the copy is set up

Nothing is recorded in a copy that is not set up, so the samples are all
there is, unless the person brought records of their own from before.
Only a record marked as a sample is invented; anything else is theirs.
`centered-setup` says how a person explores with the samples.

- **Answer from them like any other record.** "Who's Dee?" or "do I know
  a Priya?" gets the sample record, and that is the whole answer.
- **Say so, once.** The first time in a conversation that an answer
  draws on them, say in a few words that this is invented sample data.
  Otherwise the person meets a sister they do not have.
- **Nothing real goes into them.** What the person says about their own
  life is not written anywhere until they set up.

## When the copy is set up

`setup_copy.py start` removes `records-sample/` and every sample in
`records/` in the same step that makes the copy theirs, and keeps
anything else in `records/` as theirs. The history keeps the samples.
Nothing needs saying about it unless the person was exploring first,
and then a clause is enough.
