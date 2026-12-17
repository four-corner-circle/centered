---
name: task-nudges
description: Adds a nudge to the tasks skill, for something a person wants to do and has no time for now, so that it is not lost and they do not have to remember it. Use this skill when the person shares something they would like to do, make or look into and says they cannot get to it now ("no time for this right now", "park this", "come back to this when things are slow", "remind me about this sometime", "don't let me forget this"), when they say things are quiet or ask for something to do and something has been set aside this way, when they worry that they forgot something or never got back to it, and when they ask what they have set aside. Not for a reminder on a day or at a time, which is the task's own date and the platform's reminders.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: interest
  centered-enhances: tasks projects
---

# Task nudges

Some things arrive at the wrong time. A person has an idea they would
love to follow, knows they cannot today, and says so. Left to memory,
one of two things happens. It is gone by the evening. Or it comes back
weeks later as a jolt: "I never did anything about that."

This skill keeps the thing whole on the day it is said, and brings it
back when there is room for it. The person can let go of it completely
in between. That is the point.

Everything in the `tasks` skill still holds; read it first. What a
nudge is, and how one is worded, is in `plain-text-records` ("A nudge
back").

## Setting something aside

"I'd love to build a camera for the bird box. No time before the new
year, but don't let me lose it."

Wanting it and saying "not now" is enough. They do not have to say
"remind me".

1. **Keep all of what they gave, now.** A task by the usual rules, or a
   project if they speak of it as more than one piece of work. In the
   body, in their words: the idea as far as they took it, any link or
   name, and above all why it appealed to them. Later they start again
   from the body alone, so nothing they said is left out of it.
2. **Its state is `paused`.** It is not something to do now, so it
   stays out of what is on their plate.
3. **Keep a nudge** in `records/personhood/nudges/<id>.md`, with the
   same id as the task:

   ```markdown
   ---
   name: Build a camera for the bird box
   state: open
   about: interests/tasks/tasks/build-a-camera-for-the-bird-box
   asked: "2026-12-15"
   for: after the new year
   ---

   They said it would be lovely to watch the blue tits nest.
   ```

| Field | Use |
|---|---|
| `name` | The thing, as on the task. |
| `state` | `open` while it is being held, `done` when they pick the thing up, `cancelled` when they say to stop. |
| `about` | The task or project it is for. |
| `asked` | The day they set it aside. It marks the nudge as one they asked for. |
| `for` | When they want it back, in their words: "when things are slow", "after the move". Left out if they did not say. |
| `said` | The days it has been said, a list of dates, added as it is said. |

The body is why they wanted it, in their words.

- **Ask nothing.** Not what the first step is, not how long it would
  take, not when. "I can't go into it now" is the whole message.
- **Add nothing they did not say.** No steps, no plan, no date.
- **Look before adding.** If it is already set aside, add what is new
  to the body.

The task is committed under `tasks:`, a project under `projects:`, and
the nudge under `nudges:`, each with this skill's `Skill:` line.

Say that it is kept and that it will come back. That second half is
what lets them drop it:

> **Them:** I'd love to build a camera for the bird box. No time before
> the new year, but don't let me lose it.
>
> **You:** That would be a good thing to watch in spring. It's kept,
> and I'll bring it back when there's room after the new year.

## Bringing it back

When there is room, and only then. Go by what the person says:

- things are slow, quiet, between jobs, nothing much on;
- they ask for something to do, or what they could pick up;
- they have finished something big and are looking around.

Not when they are worn out, ill, low or upset. "Nothing on, I'm wiped"
is rest, not room. Not in the middle of something else, and never
before the time in `for`, if they gave one.

Answer what they said first. Then one sentence, with why they wanted
it, asked so that either answer is fine:

> Sounds like a quiet week. You wanted to come back to the bird-box
> camera when there was room, to watch the blue tits nest. Want to pick
> it up?

- **One at a time.** If several are set aside, say the one that has
  never been said, or else the one said longest ago. Never a list,
  unless they ask for one.
- **One nudge of any kind in a conversation**, as `plain-text-records`
  says, and never a word about how long it has been.
- **They pick it up:** set the task to `open`, or `started` if they
  begin, and the nudge to `done`. Give them what is in the body, so
  they start where they left off.
- **"Not now":** fine, in a word. Add the day to `said`. It stays.
- **Again later**, at another moment with room: no sooner than a week
  after the first time, two weeks after the second, and a month after
  that. It does not lapse by itself, because they asked for it.
- **"Stop reminding me":** set the nudge to `cancelled`. The task stays
  as it is: only they cancel a task.
- **"Forget the whole thing":** the task is cancelled as `tasks`
  describes, and the nudge with it.

The `tasks` skill says never to bring up a task the person has not
mentioned. A nudge they asked for is the one exception, and it is one
sentence.

A scheduled run says nothing. Nobody is there.

## When they come back worried

"Oh no, the camera thing. I completely forgot." "I never did anything
with that, did I?"

Find it, and say that it is kept and what is there. That is the answer
to the worry. Do not say how long ago it was, and do not reassure at
length.

> It's all here: the link you sent, and that it was for watching the
> blue tits. Nothing was lost. Want it now, or shall I keep holding it?

If it turns out nothing was set aside, look through the records for
what they said about it, say plainly what is there, and set it aside
now if they still cannot get to it.

## When they ask what is set aside

"What have I parked?" "What was I going to get back to?"

At most five, a line each, with why in a few words. Say there is more
if there is, without a number. Nothing is said about how long any of
them has waited.

## What this skill leaves out on purpose

- **A reminder on a day or at a time.** The task's `when` holds the
  day, as `tasks` describes, and a platform that has reminders rings
  them.
- **Choosing for them.** It offers one thing they wanted. It does not
  rank what is set aside or say what they should do with a free day.
- **Things they did not want.** A chore they keep putting off is an
  ordinary task. This is for what they were glad to think of.

## Gotchas

- **The nudges folder is shared.** `system-checkup` keeps nudges there
  for what has gone quiet, and says how any nudge is committed. One
  with `asked` is this skill's to say.
- **`paused` because of this skill** looks like any paused task: "what's
  on hold?" names it too.
- **Their own word.** "Parked", "on the back burner", "the someday
  pile": keep it in the word list as `tasks` describes, and use it.
