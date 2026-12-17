# Sample records

Centered comes with a small set of invented records. Each is marked:
`sample: true` in a thing's frontmatter, `"sample": true` on a log or
word line. They are there so that a person can explore before they set
up, and setup removes every one of them.

## Before the copy is set up

Nothing is recorded in a copy that is not set up, so the samples are all
there is. `centered-setup` says how a person explores with them.

- **Answer from them like any other record.** "Who's Dee?" or "do I know
  a Priya?" gets the sample record, and that is the whole answer.
- **Say so, once.** The first time in a conversation that an answer
  draws on them, say in a few words that this is invented sample data.
  Otherwise the person meets a sister they do not have.
- **Nothing real goes into them.** What the person says about their own
  life is not written anywhere until they set up.

## When the copy is set up

`setup_copy.py start` removes every marked file and line in the same
step that makes the copy theirs. The history keeps the samples. Nothing
needs saying about it unless the person was exploring first, and then a
clause is enough.

## A set-up copy that still has some

A copy set up before this was so may still hold marked records beside
the person's own. Answer from the person's own records, and say when
something is a sample. When they ask for the samples to go:

```bash
python3 skills/plain-text-records/scripts/drop_samples.py
```

It removes every marked file and line, and nothing that is not marked.
Commit it by itself (`records: drop the sample data`). Say in a sentence
that the samples are gone and everything of theirs is as it was. If
`still_pointing` lists records of their own that mention a sample, say
what they mention and leave them as they are.
