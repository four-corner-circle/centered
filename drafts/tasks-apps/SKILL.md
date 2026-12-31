---
name: tasks-apps
description: Draft, not ready for use. Keeps a person's tasks in step with an outside tasks app they already use, so the app shows what 4C² Centered holds and what they change in the app comes back. Use when the person wants their tasks to appear in a tasks app, or mentions adding, finishing or changing a task in one.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.0.4"
  centered-type: shared
  centered-enhances: tasks
---

# Tasks in an outside app

**This is a draft.** It records what is settled and what is still open. It
is not in the catalog and is not ready to use.

This skill will say how a person's tasks are kept in step with any tasks
app. A skill for one particular app, such as `tasks-todoist`, is a thin
layer on top of it. For an app with no skill of its own, it is what the
person's own skill is built from.

The suggestions here will be drawn from what is first worked out for one
widely used app, then made general.

## Settled

These follow from [`docs/shared-skills.md`](../../docs/shared-skills.md).

- The records under `records/interests/tasks/` are the truth. The app is a
  view of them that the person can also change.
- The assistant's own connection to the app does the talking. This skill
  adds no other way in.
- Connecting an app agrees to nothing. Each part below is settled
  separately, when the person first uses or needs it, with one light
  question and a suggested answer.
- Inside what is agreed, the records and the app never disagree.
- Where the records and the app both changed the same thing, the records
  win.
- The records hold the set state names. The app is for the person's eyes,
  so it shows their own names where the app allows it.
- What the person settles is kept as their preference for the app's
  skill, or in their own skill for an app that has none. Anything private
  stays in their records.
- 4C² Centered never calls a task late, whatever the app shows.

## The parts of a connection

Each row is a part a person may or may not want. A row that names another
skill holds only where that skill is on the person's list.

| Part | In 4C² Centered | Suggested default |
|---|---|---|
| A task appears in the app | a task file | not settled |
| Finishing a task | `state: done`, `ended` | not settled |
| Cancelling a task | `state: retired`, `ended` | not settled |
| A task that is started, waiting or paused | `state`, `waiting_on` | not settled |
| A date | `when` | not settled |
| Urgent and important | `urgent`, `important` | not settled |
| Notes on a task | the task's body | not settled |
| Tasks already in the app | brought into the records | not settled |
| Steps inside a task | steps, kept by `task-steps` | not settled |
| Groups of tasks | a project, kept by the projects interest | not settled |
| Tasks that repeat | a rhythm, kept by `task-rhythms` | not settled |
| Reminders | `reminder`, for one set in the assistant's own app. One set in the tasks app is not settled, and one place owns each reminder | not settled |

## Still open

- The smallest useful connection to start from.
- The suggested default for each part above.
- When 4C² Centered looks at the app: only when tasks come up, or on a
  schedule as well.
- Where the link between a task and its item in the app is kept. It must
  be in the records, outside the task's own file, so this skill can leave
  without touching the tasks.
- What is said, and what is held back to catch up later, when the app
  cannot be reached.
- How a loose date such as `"2027-06"` is shown in an app that wants an
  exact day.
- What is sent to the app beyond a task's name.
