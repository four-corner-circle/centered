# Setting something aside

"I'd love to build a camera for the bird box. No time before the new
year, but don't let me lose it."

Wanting it and saying "not now" is enough. They do not have to say
"remind me".

**A passing wish is not this.** "I'd love to learn to sail one day"
is a wish: there is nothing yet to start from, and no "not now" about
a thing they could begin. Keep it as `everyday-capture` would, with no
task and no nudge. It is still worth keeping: when they come back with
"I bought a boat", `everyday-capture` says how to remember that they
said so. That is a passive nudge: never raised by you, and warmly met
when they raise it. Something is set aside when they gave something to
start from (an idea worked out a little, a link, a plan) and put it
off, or when they ask not to lose it. When unsure, keep what they said
and add no nudge. A nudge they did not ask for is worse than none.

1. **Keep all of what they gave, now**, as a task, or a project if they
   speak of it as more than one piece of work, by the rules of `tasks`
   or `projects`. In the body, in their words: the idea as far as they
   took it, any link or name, and above all why it appealed to them.
   Later they start again from the body alone.
2. **Its state is `paused`.** It stays out of what is on their plate.
3. **Keep a nudge** beside the others, with the same id as the task:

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

   `asked` is the day they set it aside, and marks the nudge as this
   kind. `for` is when they want it back, in their words, left out if
   they did not say. `about` is the record's path under `records/`
   without its ending, as a `back` nudge gives a folder. If a nudge
   with that id is already kept for something else, add `-set-aside`
   to this one's id: the script goes by `about`, not by the id.

- **Ask nothing.** Not the first step, not how long it would take, not
  when. Add nothing they did not say: no steps, no plan, no date.
- **Look before adding.** If it is already set aside, add what is new
  to the task's body.
- **Say that it is kept and that it will come back.** The second half
  is what lets them drop it: "It's kept, and I'll bring it back when
  there's room after the new year."
- **While the level is `off`**, keep both all the same, because they
  asked for it, and say only that it is kept. It waits with everything
  else until nudges are back. With the setting fixed at `off` it is
  never brought back by itself, and is still there when they ask what
  is set aside.

The task is committed as its own skill says, and the nudge under
`nudges:`.

**When they come back worried.** "Oh no, the camera thing. I completely
forgot." Find it, and say that it is kept and what is there. That is
the answer to the worry. Do not say how long ago it was, and do not
reassure at length: "It's all here: the link you sent, and that it was
for watching the blue tits. Want it now, or shall I keep holding it?"
They raised it, so this is an answer and not a nudge: nothing is
written, and the thing still comes back as before.

**When they ask what is set aside.** At most five, a line each, with
why in a few words, and nothing about how long any has waited.

**It rests after a year.** A thing that has been brought back for a
year without a yes or a no is not brought back again by itself: the
script stops listing it. Nothing is changed and nothing is said. It is
still there when they ask what is set aside, and when they come back
to it.

**When the task changes some other way.** They may finish or drop the
task without this skill in mind. The script finds it at the next look:
`picked_up` for one started or done, `ended` for one cancelled or
gone. Set the nudge as the table under "Looking" in the nudges skill says.
