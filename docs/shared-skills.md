# How shared skills work

Every skill follows the conventions in [`docs/skills.md`](skills.md). This
page adds what is particular to shared skills.

## What a shared skill is

A shared skill connects 4C² Centered to a tool the person already uses.
Such a skill has `centered-type: shared`. The first two are
[`obsidian`](../skills/obsidian/SKILL.md), for writing in, and
[`quartz`](../skills/quartz/SKILL.md), for a site. Others are still
[drafts](../drafts/README.md).

Talking with 4C² Centered is always enough by itself. A tool is there
for a person who also wants to see or change the same things somewhere
else.

## Where a shared skill sits

Take a person's tasks and a tasks app:

| Kind of skill | Its part |
|---|---|
| User | The person's own way of using the app with 4C² Centered, and their own skill for an app nobody has written a shared skill for |
| Shared | How 4C² Centered's records meet an outside app |
| Interest | What a task is, and how it is recorded |
| Method | The circles, where the day's tasks come up and what was done with them is kept |
| Core | Recording anything at all, and finding the skills that fit |
| Native | The assistant's own connection to the app, which does the talking |

Where a tool is reached through a connection of the assistant's app, the
shared skill does not talk to the tool itself: the connection does. The
shared skill says what 4C² Centered's records mean in the tool's terms,
and what to do when the two differ.

## As little as possible

A shared skill is a thin piece between two things that already work. It
does only what they need in order to meet, and leaves everything else to
the tool, as [Skill conventions](skills.md#as-little-as-possible) says.
How the tool is set up and used is in its own documentation, and in any
skills its makers publish for assistants.

So a shared skill ends with a short list, "From its makers": where that
documentation and those skills are, and the release each was last read
at. It says what each is for, and repeats nothing that is in them. The
checkup that runs by itself goes by the same list when it looks for what
is new. Only the tool's own makers are on it: a skill does not rest on
what somebody else has built around the tool.

When the makers' skills are not there, a shared skill may offer them, as
`obsidian` does: in one question, whose answer it keeps with its day. A
no is an answer for now. The assistant adds them only on the person's
yes, since a skill is a set of instructions followed with their records
open. They are never copied into 4C² Centered, and never come with it
unasked.

## The records are the truth

What 4C² Centered keeps is the truth: the person's records, and what it
keeps for them outside the records, such as their writing. The tool is a
view of it that can also be changed: a task ticked off in the app is a
task finished in the records.

A shared skill never keeps something only in the tool. If the tool goes
away, nothing is lost.

## Connecting agrees to nothing

A tool does far more than any one person uses. A person who has connected
one has not asked for all of it.

- A connection starts as the smallest useful thing.
- Each further part is settled when the person first uses or needs it,
  with one light question and a suggested answer.
- Only the skills for what they actually use are followed.
- What leaves their instance for the tool is part of what is settled, never
  assumed.

## Inside what is agreed, exactly in step

However little is agreed, the records and the tool must never disagree
about it. A person stops trusting both the moment they differ.

So a shared skill:

- brings both sides level before it reads or changes anything;
- has a rule for each direction, and for when both sides changed;
- says so once, plainly, when it cannot reach the tool, and catches up the
  next time it can.

## Which side starts

Keeping two places in step needs something to start it. Some tools can
start it themselves. Others are only brought level when 4C² Centered
looks. A shared skill says which is possible for its tool.

Whichever side starts, the rule is the same. What only the tool has seen
is brought into the records. What changed in the records is sent to the
tool. Where both changed the same thing, the records win.

## A tool that can be talked to

Most tools are operated: the shared skill says exactly how the records
map onto the tool. Some tools are assistants themselves. With one of
those, the person's assistant and the tool can work out between them how
to keep in step. No shared skill of this kind is written yet.

For such a tool the shared skill is a brief, not a mapping. It states:

- the outcome wanted, in 4C² Centered's terms;
- the terms that are not open to change, which are the ones on this page.

How the outcome is reached is left to the two of them. Whatever the tool
writes for itself stays on the tool's side. 4C² Centered does not keep
it or give it a version.

## General first, then the tool

There are far more tools than there will ever be shared skills. So where
there are many tools of one kind, such as tasks apps, one general skill
says how any tool of that kind is connected, and a skill for one
particular tool is a thin layer on top of it. Only the
[drafts](../drafts/README.md) are written that way so far. The two shared
skills published have no general skill under them: each adds to an
interest skill, `obsidian` to `writing` and `quartz` to
`writing-publishing`, and works on files in a repository of the person's
own.

For a tool with no skill of its own, the general skill is what the
person's own skill is built from.

## A person's own way

What a person settles about a tool is kept as their preference for its
shared skill, such as `obsidian-user-pref`, which builds on it. It
says how they use the tool: which parts are kept in step, and the rule
for each.

It holds nothing private. The tool's own ids, the link between a record
and its item in the tool, and the person's own words stay in their
records.

A preference is the person's own way, and is never offered. Their own
skill for a tool nobody has written a shared skill for, built from the
general one, can be offered to others: it arrives without anything
private in it, and a person at 4C² decides whether it is
included.

## Private data

A tool may be someone else's service, and connecting one can send some of
a person's records there. A shared skill sends only what was agreed.
Neither of the two published so far sends any records: `obsidian` works
on the files where they are, and `quartz` puts on a site only the pieces
the person said yes to, from a repository their records are never in. A
shared skill cautions the person before sending anything sensitive, and
does not send data covered by rules such as HIPAA, FERPA or GLBA by a
means that is not secure.

## Never work, never shame

A tool may count streaks or mark things overdue. 4C² Centered does not
repeat that back. Whatever the tool shows, 4C² Centered's own words stay
the same: nothing is late, nothing is behind.

## Test prompts

A skill's test prompts and sample files use invented people and invented
data only.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
