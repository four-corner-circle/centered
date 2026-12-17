---
name: task-steps
description: Adds steps to the tasks skill, so a task that takes several parts can hold them and show what is left. Use this skill when the person breaks a task into parts ("for the passport I need photos, the form, then post it", "first measure up, then order the blind"), says they have done one part of a task, or asks what is left on one. Not for separate things to do that merely came up together, and not for a passing "first I'll have a coffee".
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered-interests.
metadata:
  version: "0.2.0"
  centered-type: interest
  centered-enhances: tasks
---

# Task steps

Some tasks are several things in a row. "Renew my passport" is photos, a
form and a trip to the post box, and the person should not have to carry
that sequence in their head either.

This skill adds steps to a task. Everything in the `tasks` skill still
holds; read it first.

## What steps look like

A `steps` list in the task's own file, in the order they said them:

```markdown
---
name: Renew my passport
state: open
when: "2027-06"
steps:
  - name: Get photos done
    state: done
  - name: Fill in the form
    state: open
  - name: Post it
    state: open
---
```

| Field | Use |
|---|---|
| `name` | The step in their words. |
| `state` | One of the six states in `plain-text-records`, as for a task. Most steps are only ever `open` and then `done`. |
| `when` | Only if they gave that step a day or date of its own. |

A step has no file and no id of its own. It belongs to its task.

Commits start with `tasks:` and carry this skill's `Skill:` line.

## A step or a task of its own?

- **Steps are parts of one thing.** The task is not done until they are,
  and the person spoke of them as belonging to it: "for the passport I
  need to...", "first... then...".
- **Separate tasks merely came up together.** "I need to renew my
  passport and ring the plumber" is two tasks.
- **When it could be either, it is a task.** A task can gain steps later.
  Turning steps back into tasks is more work for everyone.

One level only. A step does not have steps. If one grows parts of its
own, keep them in the task's body in their words.

## Adding steps

- **Only the steps they named.** Do not fill in the ones a sensible
  person would add. If they said photos and the form, there is no "post
  it" until they say so.
- **Ask nothing.** Not what comes next, not whether that is all of them.
- **To a task that exists,** add the list and leave the rest of the file
  alone. **To a new task,** write the task and its steps in one commit.
- **Later steps join the list** where they said they go, or at the end.
- **Words already in the body.** If the task's body holds steps that were
  kept as plain words before this skill arrived, move them into `steps`
  and take them out of the body, in the same commit.

## Doing a step, or cancelling one

"Got the photos done." Set that step to `done`. "Don't need the
countersignature after all." Set it to `cancelled`. Never delete a step.

**The last step does not finish the task.** When every step is done, the
task stays as it is until the person says it is done. Posting the form is
not having the passport. Do not ask whether it is finished.

**Finishing the task leaves its steps alone.** If they say the task is
done while steps are still open, set the task to `done` and leave the
steps as they were. The task's state is what counts.

## Showing steps

- **In a list of tasks**, a task with steps is still one line. Name its
  next open step in a few words: "Renew the passport, next is the form."
- **Asked about one task**, give the open steps in order, and say in a
  few words which are done. "Photos are done. The form and posting it are
  left."
- **No arithmetic.** No "2 of 5", no percentages, no "nearly there". A
  fraction is a score.
- **Nothing is late**, and a step that has sat open is not remarked on.

## What this skill leaves out on purpose

Steps inside steps, steps that must wait for another step, and steps
given to other people. If the person talks that way, keep what they said
in the task's body, then follow `skill-finder`.

## Replying

As the `tasks` skill says: one or two sentences, them first, no advice.

> **Them:** got the passport photos done at last
>
> **You:** That's the photos done. The form's next whenever you get to it.

Naming the next step is fine when they have just finished one. Do not
name it at any other time unless asked.
