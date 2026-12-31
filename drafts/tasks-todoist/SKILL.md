---
name: tasks-todoist
description: Draft, not ready for use. Keeps a person's tasks in step with Todoist, so Todoist shows what 4C² Centered holds and what they change in Todoist comes back. Use when the person wants their tasks in Todoist, or mentions adding, finishing or changing a task there.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
compatibility: Needs the assistant's own Todoist connection.
metadata:
  version: "0.0.4"
  centered-type: shared
  centered-enhances: tasks-apps
---

# Tasks in Todoist

**This is a draft.** It records what is settled and what is still open. It
is not in the catalog and is not ready to use.

This skill will be the suggested way of using Todoist with 4C² Centered.
It is a thin layer on top of `tasks-apps`, which holds everything that is
true of any tasks app. This skill adds only what is particular to Todoist.

## Settled

Everything under "Settled" in
[`tasks-apps`](../tasks-apps/SKILL.md), and:

- The assistant's own Todoist connection does the talking. If it is not
  there, this skill does nothing and says so once.
- Having Todoist connected does not mean the person wants all of Todoist.
  Each part is settled as they use it.

## How Todoist lines up

| In Todoist | In 4C² Centered | Note |
|---|---|---|
| A task | a task file | |
| A completed task | `state: done`, `ended` | |
| No equivalent | `state: retired`, and `started`, `waiting`, `paused` | Todoist has only open and completed |
| A deleted task | not settled | It could mean retired, or a mistake |
| A due date | `when` | Todoist wants an exact day; `when` may be looser |
| A description | the task's body | |
| A project | a project, kept by the projects interest | Not settled |
| A section | nothing yet | |
| A sub-task | a step, kept by `task-steps` | Not settled |
| A repeating due date | a rhythm, kept by `task-rhythms` | Not settled |
| A reminder | not settled | `reminder` in the base skill is for one set in the assistant's own app, and one place owns each reminder |
| A priority | not settled | The base skill has `urgent` and `important`, set only from their words |
| A label, a comment | nothing yet | |

## Still open

Everything under "Still open" in `tasks-apps`, decided for Todoist first,
and:

- How a task that was retired is shown in Todoist, and what a task deleted
  in Todoist becomes in the records.
- Whether a past date is sent, given that Todoist marks it overdue.
- Whether 4C² Centered keeps to one Todoist project of its own or works
  across the person's projects, and how that is settled with them.
- Which of the person's own names can be shown in Todoist.
