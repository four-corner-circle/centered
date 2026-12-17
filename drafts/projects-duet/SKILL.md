---
name: projects-duet
description: Draft, not ready for use. Shows a person's projects and their tasks in Claude Duet, with each project as a channel and the project's tasks as that channel's tasks, kept in step both ways. Use when the person asks for a project to appear in Duet, or when the assistant and Duet meet to bring projects and tasks level.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered-shared.
compatibility: Needs Claude Duet.
metadata:
  version: "0.0.1"
  centered-type: shared
  centered-enhances: projects tasks
---

# Projects in Claude Duet

**This is a draft.** It records what is settled and what is still open. It
is not in the catalog and is not ready to use.

Duet is not a tool that Centered operates. It is an assistant too, and it
works closely with the person's own assistant. So this skill is a brief:
it says what should be true and which terms are fixed, and leaves the two
of them to work out how. See "A tool that can be talked to" in
[`docs/shared-skills.md`](../../docs/shared-skills.md).

The aim is to stay out of the way.

## The outcome wanted

| In Centered | In Duet |
|---|---|
| A project | A channel |
| A task that belongs to the project | A task of that channel |
| A task with no project | Nothing. It stays in Centered only |

- A project appears as a channel only when the person asks for it.
- In a channel that mirrors a project, a task made in Duet comes into the
  records without asking.
- A channel made in Duet becomes a project only when the person asks.

## The terms that are fixed

Everything in [`docs/shared-skills.md`](../../docs/shared-skills.md), and
in particular:

- The records are the truth. Where both changed the same thing, the
  records win.
- The records hold the set names. Duet may show the person's own.
- Only what was agreed leaves the person's copy.
- Nothing is called late, behind or neglected.
- Inside what is agreed, the two never disagree.

## Which side starts

Either side can. When the person begins talking with Duet, Duet brings
itself level with the records: it sends in what only Duet has seen, and
takes what has changed in the records. The person's assistant does the
same from its side when projects or tasks come up.

## What is left to the two of them

How any of this is done. Whatever Duet writes for itself to do it stays
on Duet's side. Centered does not keep it or give it a version.

## Still open

- The words of the brief itself. They will come from real meetings
  between the two, and be improved from how each one went.
- Where Centered keeps a plain note of what was worked out, and when.
- How Centered notices that Duet's side has changed.
- What Centered does when it finds the two differ.
- Which of the person's own names Duet shows.
- What else of Duet, beyond projects and tasks, a person may want, each
  as a separate skill.
