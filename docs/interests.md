# How interest skills work

Every skill in this repository follows the conventions in Centered's
[`docs/skills.md`](https://github.com/four-corner-circle/centered/blob/main/docs/skills.md).
This page adds what is particular to interests.

## What an interest is

An interest is a part of life that matters to some people and not to
others. Its skills have `centered-type: interest`.

An interest keeps its records in a folder of its own,
`records/interests/<interest>/`, in the shape the `plain-text-records`
skill describes. One interest, one folder. Adding or removing an interest
skill never adds or removes records.

## Light first, deeper as needed

People differ in how far they go into the same interest. One person has
three things to do; another runs their whole working life from the same
list. Neither should have to choose a "simple" or an "advanced" version.

So each interest is built as a family of small skills:

- **A base skill**, named for the interest, that is deliberately light. It
  is all that most people will ever need.
- **Further small skills**, each adding one ability, such as steps within a
  task. A person gets one only when the way they use Centered shows the
  need for it. They are not asked, and it is not a ladder: someone may have
  the third and never the first.

Three rules keep this working:

1. **The base stands alone.** It never needs another piece to be useful.
2. **Every piece only adds.** A piece may add fields, tables and things it
   can do. It never changes the shape of what another piece wrote. The
   simplest record stays valid however far the person goes.
3. **Any piece can leave.** If one is removed, the records it wrote stay,
   and the pieces that remain still work.

A base skill says plainly what it leaves out, so that it does not grow
those abilities by accident and a later piece can add them cleanly. When
the person does one of those things, the base keeps what they said in
plain words and hands over to `skill-finder`.

Each further skill names its base in `centered-enhances`. Its description
says when it is wanted, and that is the sign that brings it in. "Skills
that start light and grow" in Centered's
[`docs/skills.md`](https://github.com/four-corner-circle/centered/blob/main/docs/skills.md)
has the rule in full.

## Set names in the records, the person's names in conversation

Some fields take one of a few set names, such as the state of a task. The
records always hold the set name. That is what lets every piece of an
interest, and every other skill, read the same records.

The person may call those things something else. Their own names are kept
with their other words, in `records/personhood/words.jsonl`, and are what
Centered uses when it speaks to them. The records sound like the system;
the conversation sounds like the person.

## Never work, never shame

An interest skill is used by someone who may be tired, overloaded or
ashamed of how something has gone. Whatever the interest:

- recording something never requires answering questions;
- nothing is called late, overdue, missed or behind;
- there are no streaks, scores or targets unless the person asks for
  exactly that;
- what is shown is short by default, and everything is there when asked
  for.

## Test prompts

A skill's test prompts and sample files use invented people and invented
data only.

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
