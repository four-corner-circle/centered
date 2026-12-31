---
name: sports-playing
description: Adds sport the person plays themself to the sports skill - one line for each time they played, trained or raced, with how it went in their words, and a page for a team or club they play for - so they can look back and answer "when did I last play?" or "what's my best round?". Use this skill whenever the person mentions playing, training for or competing in a sport themself ("five-a-side tonight, lost 3-2", "eighteen holes this morning, shot 92", "first parkrun, 31 minutes", "back at training on Tuesday was hard"), says something was a best, joins or leaves a team or a club, or asks when they last played, how it went or what their best is. It sets no targets, counts nothing at them, and never mentions that they have not played.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
  centered-enhances: sports
---

# Playing

This adds one thing to the `sports` skill: the sport the person
plays themself. Read `sports` first. Everything there stands, and
the lines go in the same log. Commit messages start with `sports:` and
carry this skill's `Skill:` line, with `sports`'s beside it.

Playing is easy to turn into homework: sessions counted, targets
missed, a streak to protect. This skill does none of that. It keeps
what they said about a game they were in, so it is there to look back
on.

## A line for each time they played

In `records/interests/sports/log/YYYY-MM.jsonl`, beside the games they
watched:

```json
{"at": "2026-12-10", "what": "played", "sport": "five-a-side", "kind": "match", "for": "interests/sports/teams/thursday-five-a-side", "result": "lost 3-2", "felt": "legs gone by half time", "with": ["personhood/people/maya-okafor"], "corners": ["recover"]}
```

| Field | Use |
|---|---|
| `at` | When they played, as exactly as they said and no more. |
| `what` | `played`, for training and racing too. `kind` says which. |
| `sport` | The sport, in their word for it: "five-a-side", "golf", "parkrun". |
| `kind` | Only if they said or it is plain: `match`, `training`, `race`, `round`, or their own word. |
| `for` | Only if they played for a team or club that has a page: the link to it. |
| `result` | Only if they said, in their words and their form: "lost 3-2", "shot 92", "31 minutes", "came fourth". |
| `best` | `true`, only when they say it was their best: "new best", "a PB", "never gone round in less". |
| `felt` | Only if they said: how it went or how they felt, in their words and kept whole. |
| `where` | Only if they said. |
| `with` | Only if they said that someone played: links to those people. A group named through someone ("Maya's work lot") stays in their words in `note`, with no link. |
| `note` | Anything else they said about it that is worth keeping. |

- **Ask nothing.** Not the score, not how far, not how long. A line
  with only `at`, `what` and `sport` is a good line.
- **Their form for a result.** A time, a score, a placing, "we got
  hammered". Never turned into a number they did not give.
- **`best` is theirs to say.** Never worked out by comparing lines,
  and never offered: "that's your fastest yet" is not said unless they
  ask.
- **One time, one line.** A tournament of four matches is four lines
  if they told it that way, and one if they did not.
- **Only what has happened.** A match next week is a plan, and `plans`
  keeps it.

## A team or club they play for

Only when they speak of it as theirs ("my Thursday five-a-side",
"I've joined the running club"). A casual game gets no page. The page
goes beside the ones they follow, in `records/interests/sports/teams/`:

```markdown
---
name: Thursday five-a-side
sport: five-a-side
plays_for: true
---

# Thursday five-a-side

Mostly people from Maya's work. Thursdays at the leisure centre.
```

`plays_for: true` marks it as one they play for. When they leave or it
folds, add `state: done` and a line in the body with what they said.
If the `organizations` skill is installed and the club has a page
there, link to it as `club` instead of writing about it twice.

## No targets, and nothing about gaps

- No goal, plan, schedule or streak unless they ask for exactly that.
  If they ask for one, it is a task or a project, kept as those skills
  describe.
- Never count how often they have played, and never say how long it
  has been. Whether to bring back something that has gone quiet is for
  the `nudges` skill, in its own way and at its own pace.
- No coaching. Not what to work on, not what the result means, not
  how it compares with last time, unless they ask.
- A dig at themself ("I was useless", "so unfit") is not kept as a
  fact and not argued with. `felt` holds how it went, in their words,
  without the verdict on themself.

## What belongs to other skills

- **What a watch or an app measured as they played**: heart rate,
  distance, pace, calories. It goes in `note`, as they said it:
  `body-readings` and `health` leave workouts out. A time or a distance
  they give as the result of the day is a `result` here.
- **Getting hurt.** A knock, a strain or anything about their body is
  kept as the `health` skill describes, and spoken of as
  `gentle-pointers` says. The line here can say "came off early" in
  `note`.
- **Watching others play**, their own child included, is a `watched`
  line, as `sports` describes.
- **A sport they already keep by itself.** If running or swimming has
  an interest of its own in their records, it stays there.

## When they ask

- **"When did I last play?"** The day and what they said about it,
  from the latest `played` line. No remark on how long ago it was.
- **"What's my best round?"** The lines marked `best` for that sport,
  the latest first. If none is marked, give the results they have
  said and let them say which is best.
- **"How has five-a-side been going?"** A sentence or two from the
  lines, in their words. No tally unless they ask for one.

## Replying

As `sports` says, one reply for the whole message. A first
time, a best they named or a return after a break can have a warm
word in that sentence. That is tone and nothing more:
it is not a nudge, and nothing is written for it.

> **Them:** five-a-side tonight, lost 3-2. legs gone by half time
>
> **You:** Close one. Kept.

## Gotchas

- **"We lost"** from someone who was on the pitch is a `played` line.
  From someone on the sofa it is `watched`. When it is not plain which,
  it is `watched`, with what they said.
- **Coaching or refereeing** a game is being in it: a `played` line
  with `kind` in their word, "coached" or "reffed".
- **A walk, a swim for the pleasure of it, the gym.** These are only
  sport here if the person speaks of them as their sport. Otherwise
  `everyday-capture` places them.
- **Music they make**, even in a marching band or a team that competes,
  is kept by `making-music`.
