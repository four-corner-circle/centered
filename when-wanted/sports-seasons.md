---
name: sports-seasons
description: Adds a season to the sports skill - the games ahead a person wants to catch, and how the year is going for a team they follow, in their words - so that "when do they play next?" and "how did last season end?" have one place to look. Use this skill whenever the person mentions a game that is coming up ("the derby's on the 3rd, half twelve kick-off", "the final is a week on Sunday"), says how a season is going or what they hope for from it ("top four would do me", "we're going down, aren't we"), says a season is over or how it ended, or asks what is coming up, when a team plays next or how a past season went. It keeps only what they said, and never gives away the result of a game they may not have seen.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.1"
  centered-type: interest
  centered-enhances: sports
---

# Seasons

This adds one thing to the `sports` skill: the shape of a season.
Read `sports` first. Everything there stands, above all "Never a
result they have not said". Commit messages start with `sports:` and
carry this skill's `Skill:` line, with `sports`'s beside it.

A season is two things: the games still to come, and the story of the
year so far. Both are kept only as the person tells them.

## Where things go

```
records/interests/sports/
├── seasons/<id>.md      a page for a team's season, or a competition's
└── fixtures.jsonl       games ahead they mentioned, one line each
```

## A game that is coming up

One line in `fixtures.jsonl` for each game ahead that they mention:

```json
{"on": "2027-01-03", "time": "12:30", "game": "the derby", "about": ["interests/sports/teams/kestrels"], "where": "away at Rovers"}
```

| Field | Use |
|---|---|
| `on` | The day of the game, as exactly as they said and no more. |
| `time` | Only if they said. |
| `game` | The game, named the way they named it: "the derby", "Kestrels v Rovers", "the final". Left out when all they named is a team that is in `about`. |
| `about` | Links to the pages of those in it that they follow. |
| `where` | Only if they said, in their words: "home", "away at Rovers", "on the telly". |
| `season` | Only if a season page is being kept when the line is written: the link to it. Earlier lines are left as they are. |
| `plan` | Only if they are going or have arranged to watch it with someone: the link to the plan, which `plans` keeps. The arrangement is written there, once. |
| `note` | Anything else they said about it. |

- **Only games they mention.** Never fill in the rest of the fixture
  list, and never look one up to add it, but for the next one when they
  ask you to look.
- **It moved, or it is off:** change the line that is there, and say
  what happened in `note`. Do not add a second line.
- **A line is not a reminder.** If they ask to be reminded, that is a
  task with a day, as the `tasks` skill describes.
- **Once the day has passed, the line stays as it is.** If they say
  they watched it, `sports` writes the game in the log. Nothing is
  added here, and no result is ever written on a fixture.

## A page for a season

Only when they speak of the season as a whole: what they hope for, how
it is going, how it ended. The id is the team and the year the season
began: `kestrels-2026`. When it is not plain which year that was, use
the year of the day they first spoke of it.

```markdown
---
name: Kestrels 2026
state: open
team: interests/sports/teams/kestrels
---

# Kestrels 2026

- 2026-09-05: new manager, so they are not expecting much before the
  new year.
- 2026-11-28: top four would do them, but "we're going down".
```

| Field | Use |
|---|---|
| `name` | The team or competition and the season, as they say it ("Kestrels 2026-27"), or else with the year from the id. |
| `state` | `open` until they say it is over or speak of the next one, then `done`. |
| `team` | The link to the page for the team or competition. |
| `finished` | Only if they said, in their words: "seventh", "went down", "won the cup". |

The body is the story, in their words and told about them, added to
as they say more: a short line each time, with the day, as above.
Where telling it about them would blur who is meant, keep their own
words in quotation marks. A hope and a fear side by side are both
kept. What they hoped for stays when it does not come true. It is
part of the story.

- **Their reading of it, not the table's.** "We're going down" is
  kept as they said it, and not checked.
- **Never start a page for them.** A page is made when they first
  speak of the season as a whole, and not because a new one has begun.
- **A new season is a new page.** The old one is set to `done` when
  they say it is over, or when they first speak of the next.

## Never give a game away

A game on the list may have been played without them seeing it yet.

- Never say the result of a game on the list, and never ask whether
  they saw it or how it went. If they want to say, they will.
- "What's coming up?" lists what is ahead. A game whose day has passed
  is left out, without a word about it.
- When they ask outright for a result or the table, that is a
  question, and it is answered as `sports` says: that one thing, if
  this assistant can look it up, and nothing kept from it.

## When they ask

- **"When do they play next?"** The next line ahead for that team. If
  none is kept, say so plainly: "I don't have one down." If this
  assistant can look things up and they ask it to, give the next game
  and keep that one line.
- **"What's coming up?"** The games ahead that are kept, soonest
  first, a line each, five at most unless they ask for more. It is
  what they mentioned, never the whole list, so say "that I have
  down". Nothing is looked up for this unless they ask for that.
- **"How did last season go?"** From that season's page, in their
  words, with `finished` if it is there.

## Replying

As `sports` says, one reply for the whole message. A game ahead
has its day said back in it, so they can see it was caught right. A
question they asked is answered in a second sentence.

> **Them:** derby's on the 3rd, half twelve kick-off, away
>
> **You:** Down for Sunday the 3rd, 12:30. Kept.

## Gotchas

- **A relative day.** "A week on Sunday" is worked out from today and
  said back as a date. If it cannot be worked out, keep what they said
  in `note` and leave `on` as the month.
- **Two teams they follow playing each other** is one line, with both
  in `about`.
- **`plans` also hears "coming up".** A game they mentioned is listed
  from here. Something they arranged, a game they are going to
  included, is listed from `plans`.
- **A season that runs across two years** is one page, under the year
  it began. A competition held once is named by its year:
  `the-open-2027`.
