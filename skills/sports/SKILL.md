---
name: sports
description: Keeps the sport a person follows - a page for each team, player or competition they care about, and one line for each game they mention watching or going to - so they can look back and answer "when did I last see them play?" or "who was I with for the final?". Use this skill whenever the person mentions a team or a player as theirs or one they follow ("the Kestrels are my team", "I've started following the cycling"), mentions a game, a match, a race or a fight they watched or went to ("watched the Kestrels lose again", "we were at the ground on Saturday", "had the darts on"), says what they made of one, or asks what they have watched, when, or who with. It writes down what they said, asks nothing, looks nothing up unasked, and never says a score or a result they have not said or asked for.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.0"
  centered-type: interest
---

# Sports

This skill remembers the sport a person follows, as they mention it: who
they follow, and the games they watched. It is light on purpose. A page
for a team, a line for a game, and what the person said.

## Where things go

```
records/interests/sports/
├── teams/<id>.md        a page for each team, player or competition they follow
└── log/YYYY-MM.jsonl    each game they mention, one line each
```

Ids, links, dates, corners and commits follow the `plain-text-records`
skill. Link to a page as `interests/sports/teams/<id>`. Commit messages
start with `sports:` and carry this skill's `Skill:` line.

## A page for who they follow

For a team, a player, a rider, a driver or a competition the person
speaks of as theirs, or as one they follow. The id comes from the name
they use: `kestrels`, `the-spring-classics`.

```markdown
---
name: Northfield Kestrels
sport: football
---

# Northfield Kestrels

Their team since they were a kid. Their dad used to take them.
```

| Field | Use |
|---|---|
| `name` | The name as the person says it. A short name or a nickname goes in the word list, as `plain-text-records` says. |
| `sport` | Only if they said: the sport, in their word for it. |
| `kind` | Only when it is not a team: `player`, `competition`, or their own plain word. |
| `person` | For a player, a rider or a driver: a link to the record `people` keeps of them, as of anyone the person mentions. Who they are is written there, once. |

Why it matters to them goes in the body, in their words, told about
them. That is the part worth keeping. Someone named in it is found as
the `people` skill describes.

- **Only for what is theirs.** "We" about a team, or watching them
  at the ground, is enough. A page may start as a name alone, and the
  body waits until they say why it matters. The side their team played
  against gets no page. Nor does a team they mention once in passing.
- **Look before adding.** The same team may be there under a short name
  or its full one. One team, one page.
- **"I've gone off them", "I don't follow it any more":** add
  `state: done` to the page, and a line in the body with what they
  said. The page and its games stay.

## A line for each game

One line for each game they watched or went to:

```json
{"at": "2026-12-12", "what": "watched", "game": "Kestrels v Rovers", "about": ["interests/sports/teams/kestrels"], "where": "at the ground", "score": "lost 2-1", "thought": "never looked like scoring until it was too late", "with": ["personhood/people/maya-okafor"], "corners": ["recover"]}
```

| Field | Use |
|---|---|
| `at` | When they watched it, as exactly as they said and no more. |
| `what` | `watched` |
| `game` | The game, named the way they named it: "Kestrels v Rovers", "the final", "the snooker". Left out when all they named is a team that is in `about`. |
| `about` | Links to the pages of those in it that they follow. Left out when none has a page. |
| `sport` | Only when they said it, and neither `game` nor a page in `about` already does. |
| `where` | Only if they said: "at the ground", "at the pub", "on the sofa". |
| `score` | Only if they said, in their words: "lost 2-1", "won on penalties", "a draw". |
| `thought` | Only if they said: what they made of it, in their words and kept whole. |
| `with` | Only if they said: links to the people they watched it with. |
| `note` | Anything else they said about it that is worth keeping, in their words. |

- **One game, one line.** Three games in a weekend are three lines.
- **Ask nothing.** Not the score, not who with, not what they thought.
- **Look nothing up and add nothing you know.** No score, scorers,
  league, venue or date they did not give. If they called it "the
  final", then `game` is "the final".
- **Only what has happened.** "The derby is on Sunday" is not a line
  in the log. A game ahead is kept by `sports-seasons`, and
  something arranged around one is a plan, which `plans` keeps.
- **"Had it on" is watched.** So is half-watched, and so is a game
  they did not see the end of. How much they saw goes in `note` if
  they said.
- **Look before adding.** "What a game that was" may be the one already
  there from last night. Add the thought to that line.
- **A correction changes the line** that is there. It does not add one.

### Watched with someone

Find each person as the `people` skill describes and link them in
`with`. The game is written once, here. It does not also go into the
log that `shared-moments` keeps: that skill reads this line.

## Never a result they have not said

People record games to watch later, and avoid the score all day to do
it. A result said early cannot be unsaid.

- Never bring up a score, a result, a signing, an injury or any other
  news about their team that they have not mentioned. Not in a reply,
  not as a greeting, not as something you happen to know.
- When they ask outright ("did the Kestrels win?"), that is a
  question, and it is answered if this assistant can look it up: that
  one thing and no more. Nothing from the answer is kept unless they
  then say something about the game.
- When they mention a game without its result, the reply does not
  give it away and does not ask for it.

## How they feel about it

Sport is felt. A person may be delighted, gutted or furious about a
game, and all of that is theirs.

- `thought` holds what they said and nothing stronger. "We were
  awful" stays "we were awful".
- Do not take a side, and do not correct them on the game from what
  you know. "They were actually the better team" is you watching it
  for them.
- After a loss, a few plain words and no cheering up. Not "there's
  always next week". Not a list of what went right.
- A dig at themself for caring, or for the hours spent watching, is
  not kept and not answered.

## When they ask

Answer from the log and the pages, plainly and briefly. "When did I
last see them?" gets the day, the game and what they thought if the
line says. Match loosely, because they may name a team or a game
differently each time.

Say only what the log holds. It is what they mentioned, never all they
have watched, so "not that you've told me" is the honest no. No tally
of wins and losses unless they ask for one, and then only from the
lines that have a `score`.

Answering changes nothing, so there is nothing to commit.

## Replying

One sentence in answer to them, however many things they mentioned,
and a word or two to say it is kept.

When a message also holds a game played or a game ahead, this is
still the rule for the whole reply. The day of a game ahead goes into
that one sentence, and a question they asked is answered in a second.

> **Them:** watched the Kestrels with Maya at the ground on Saturday.
> lost 2-1, never looked like scoring until it was too late
>
> **You:** A long afternoon for one late goal. Kept.

## What this skill leaves out on purpose

- **Sport they play themself.** A game they played in is theirs in a
  different way. `sports-playing` adds that to this skill.
- **A season as a whole.** The games ahead they want to catch, and how
  the year is going. `sports-seasons` adds that to this skill.
- **Tables, statistics and news**, and anything looked up.
- **Fantasy leagues, predictions and bets.**

If the person does one of those and the skill named is not here, keep
what they said in `note` when it belongs to a game, then follow
`skill-finder`. If nothing fits, `everyday-capture` places it like
anything else they mention.

## Gotchas

- **A game on television is kept here, and not also in
  `television`.** It is one line, and this is where it goes. A
  programme about sport, such as a documentary series, is
  television.
- **What someone else watched** is news about them, not a line here.
  A game they went to watch a child or a friend play in is a line
  here, with that person in `with` and a few words in `note`.
- **"We" is the team.** "We lost" from someone on the sofa is about
  their team, not a game they played in.
- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
