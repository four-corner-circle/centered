# How interest skills work

Every skill follows the conventions in [`docs/skills.md`](skills.md). This
page adds what is particular to interest skills.

## What an interest is

An interest is a part of life that matters to some people and not to
others. Its skills have `centered-type: interest`.

The word was chosen on purpose, for all that it means: wanting to know
or learn about something, and the subject a person is curious or
enthusiastic about; what is paid for the use of what was lent; a
person's advantage or benefit, as in their best interest; a stake or
share in how something turns out; and a group with a concern in common.
An interest here can be any of these to the person, which is why this
kind of skill has that one name and no narrower one.

An interest keeps its records in a folder of its own,
`records/interests/<interest>/`, in the shape the `plain-text-records`
skill describes. One interest, one folder. A few skills of this kind keep
nothing of their own, such as `timeline`, which reads what the others
keep, and `dice`, which keeps no rolls. `writing` keeps the words of each
piece beside the instance, at the top of the repository, and the rest in
the records. Adding or removing an interest skill never adds or removes
records.

## An interest of your own: the same start for everyone

Any interest starts the same way, with no skill written for it. One
person keeps houseplants and another keeps bees, and what each needs at
first is identical: a folder for the interest, a page for each thing in
it, and a dated log of what happened. The `plain-text-records` skill
gives every new interest that shape the moment it is first mentioned.
That same start is enough for most interests, for as long as the person
has them. When a skill is made for one, it starts from the same parts,
written out in
[`skills/skill-maker/references/an-interest-skill.md`](../skills/skill-maker/references/an-interest-skill.md):
what the interest is to them, the things in it, what happens in it, the
people and places linked to it, its dates, and whether it is private or
only theirs. Many published interests have the same parts, such as
`collecting` and `trains`, so the same questions get the same answers in
each of them. Others are shaped by what they keep: a film watched is one
line, and a task is one file.

```
records/interests/houseplants/
├── plants/        one page per plant
└── log/           what happened, and when
```

Nothing has to be chosen or set up. The person says "got a fern for the
bathroom today" and it is kept. Where a published interest template
fits, such as `collecting` for a first stamp, the interest is kept its
way from the start, as below.

## Interest templates: one skill, many interests

Some interests come in kinds. One person collects stamps and coins, and
to them those are two interests, each with its own name, its own
`about.md`, its own things and its own log. An **interest template** is
a published interest skill written for that: it keeps any number of
the person's interests of one kind, each in a folder of its own named
in their words.

```
records/interests/
├── stamps/
│   ├── about.md     template: collecting
│   ├── items/
│   └── log/
└── coins/
    ├── about.md     template: collecting
    ├── items/
    └── log/
```

Using it a second time needs nothing set up. The first time a coin comes
up, `coins/` is started, with `template: collecting` on its `about.md`,
and kept the same way as `stamps/`. So any assistant reading the instance
knows which skill keeps which folder: the skill named for the folder,
if there is one, and otherwise the template its `about.md` names.

A published interest for things a person has or does, such as
collecting, crafts or trains, is written as a template, so the person
never has to fit their interest to the skill. One person keeps a single
`trains/`; another keeps `model-railway/` and `trainspotting/`; someone
with a thousand coins may keep `british-coins/` and `world-coins/`.
One folder or many is theirs, and it can change at any time. Some
published interests, such as food, tasks and plans, keep one folder of
their own instead.

### From an interest to a special interest

The skill follows the person's lead as an interest grows, and never
pushes it either way:

1. It starts with one thing mentioned, kept at once, with nothing set
   up and nothing asked.
2. Asked "do I have to keep them all in one?", the answer is no: any
   part can be an interest of its own, now or later.
3. When they say one is really two, it is split: a folder for each, the
   pages and log lines moved, every link fixed, in one commit. Two are
   joined the same way.
4. When one folder needs what the template leaves out, a small skill of
   the person's own is made for that folder (`stamps-user`), and the
   others stay with the template.
5. When that set of skills has settled, it can be offered to 4C² Centered,
   as below.

**A special interest** is one a person goes deep on. It is the person's
own phrase, and it changes nothing about how records are kept. What
changes is that skills start to gather round it: a small skill of their
own for how a stamp is described, another for what they are looking
for, another for what a set is worth. Each is made only when the way
they use the interest shows the need, as `skill-maker` describes, and
each stays in their instance.

**From one person's interest to everyone's.** When a set of skills round
a special interest has settled, the person can offer the whole set to
4C² Centered, with everything personal taken out. If it is accepted,
stamp collecting becomes a published interest that anyone can use, built
by someone who cares about it. [How to help](how-to-help.md) says how
things are offered.

Private and your own are two separate things. The records of an interest
of your own are as private as every other record:
[the privacy policy](privacy.md) says who can see them. Whether a skill
of your own is ever offered to 4C² Centered is only yours to say. An
interest that is also sensitive is marked so, like any other record.

## Light first, deeper as needed

People differ in how far they go into the same interest. One person has
three things to do; another runs their whole working life from the same
list. Neither should have to choose a "simple" or an "advanced" version.

So each interest is built as a family of small skills:

- **A base skill**, named for the interest, that is deliberately light. It
  is all that most people will ever need.
- **Further small skills**, each adding one ability, such as steps within a
  task. All of them are there from the start, in the plugin, but one is
  used only when the way the person uses 4C² Centered shows the need for
  it, and it joins the person's list at that moment. They are not
  asked, and it is not a ladder: someone may use the third and never
  the first.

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
says when it is wanted, and that is the sign for reading it.
["Skills that start light and grow"](skills.md#skills-that-start-light-and-grow)
has the rule in full.

## Set names in the records, the person's names in conversation

Some fields take one of a few set names, such as the state of a task. The
records always hold the set name. That is what lets every piece of an
interest, and every other skill, read the same records.

The person may call those things something else. Their own names are kept
with their other words, in `records/personhood/words.jsonl`, and are what
4C² Centered uses when it speaks to them. The records sound like the
system; the conversation sounds like the person.

## Never work, never shame

An interest skill is used by someone who may be tired, overloaded or
ashamed of how something has gone. Whatever the interest:

- recording something asks nothing of them, but for one short question
  when it cannot be recorded correctly otherwise;
- nothing is called late, overdue, missed or behind;
- there are no streaks, scores or targets unless the person asks for
  exactly that;
- what is shown is short by default, and everything is there when asked
  for.

## Test prompts

A skill's test prompts and sample files use invented people and invented
data only.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
