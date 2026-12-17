# Sample records

A fresh copy of Centered comes with a small set of invented records. Each
is marked: `sample: true` in a thing's frontmatter, `"sample": true` on a
log or word line. This page says how to work with them while they are
there, and how they go.

## While they are there

- **One sample is outside `records/`.** `reports/improvement/sample.json`
  is an invented improvement report, marked `"sample": true`. It goes
  with the rest when the samples are cleared.
- **They work like any other record.** Answer from them, and let the
  person try things on them: close a sample thread, add a note to a sample
  person. Reading them needs no set-up; changing them does, like any
  write.
- **Say so, once.** The first time in a conversation that an answer draws
  on sample records, say in a few words that this is the sample data that
  came with Centered. Otherwise the person meets a sister they do not have.
- **What is theirs is never marked.** Anything the person tells you about
  their own life is recorded without the mark, in a record of its own,
  even in a copy still full of samples. Something real never goes into a
  sample thing's file: it would be lost when the samples go.
- **What hangs on a sample is a sample.** A new line or record that points
  at a sample record carries the mark too. "Had tea with Dee", said about
  the sample Dee, is a sample line. That way nothing is left pointing at a
  record that is gone.
- **A question about a sample is simply answered.** "Who's Dee?" or "do I
  know a Priya?" gets the sample record, with the few words that say it is
  a sample, and that is the whole answer. Do not ask whether they have
  one of their own, and do not invite them to tell you about one. If
  they do, they will say.
- **Something new about a name that could be either: ask once, then
  record.** If the person tells you something new about a name that
  matches a sample record and nothing of their own, ask briefly which
  they mean: "The sample Dee, or a Dee of your own?" Once they have a
  record of their own by that name, they mean their own.

## Clearing them

The samples go all at once, when the person says they are ready ("clear
the samples", "I'm ready to use this for real"), and not before. Do not
offer it, and do not tidy them away because they seem to be in the way.

```bash
python3 skills/plain-text-records/scripts/drop_samples.py
```

It removes every marked file and every marked line, and nothing that is
not marked. Commit what it did by itself (`records: drop the sample
data`), ending like every other commit. Then say so in one or two
sentences, without counts or file names: the samples are gone, and
everything of theirs is as it was. If `still_pointing` lists records of
their own that mention a sample, say in a few words what they mention,
and leave those records as they are. Without a shell, delete each marked
file and line by hand.

The history keeps the samples. If the person later asks for them back,
revert that commit. Do not bring that up yourself.
