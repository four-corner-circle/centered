---
name: movies
description: Keeps the films a person watches, one line for each time they mention watching one, so they can look back and answer "have I seen that?". Use this skill whenever the person mentions a film they watched ("watched Casablanca last night", "we saw the new one at the cinema", "fell asleep halfway through"), says what they thought of a film they saw, or asks what they have watched, when they saw something, or whether they have seen it before. It writes down what they said, asks nothing and looks nothing up. It does not keep a list of what to watch next, cast or crew, ratings or recommendations.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered-interests.
metadata:
  version: "0.1.1"
  centered-type: interest
---

# Movies

This skill remembers the films the person watches, as they mention them.
It is light on purpose: one line for each watching, in their words. That
is all it does.

## What a line looks like

One line for each time they watched a film, in
`records/interests/movies/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-11", "watched": "Casablanca", "where": "at the cinema", "thought": "funnier than I remembered", "with": ["personhood/people/maya-okafor"]}
```

| Field | Use |
|---|---|
| `at` | When they watched it, as exactly as they said and no more. "Last night" is yesterday's date. |
| `watched` | The film, named the way they named it. |
| `thought` | Only if they said: what they made of it, in their words and kept whole. "Too long but gorgeous" is one thought, not a thought and a note. |
| `where` | Only if they said: "at the cinema", "on the plane", "at Dee's". |
| `with` | Only if they said: links to the people they watched it with. |
| `note` | Anything else they said about it that is worth keeping, in their words. |

Dates, links and commits follow the `plain-text-records` skill. Commit
messages start with `movies:`, carry this skill's `Skill:` line and end
with the names line that `plain-text-records` describes.

```
movies: Casablanca at the cinema with Maya

Skill: movies 0.1.1

<their full name>, assisted by <your name>
```

## Catching what they watched

- **One watching, one line.** Seeing the same film again is a new line.
  Put "again" in `note` only if they said it was.
- **Ask nothing.** Not what they thought, not who with, not where.
- **Look nothing up and add nothing you know.** No year, director, cast,
  genre or running time. If they called it "the new Paddington", then
  `watched` is "the new Paddington".
- **Their opinion is theirs.** `thought` holds what they said and nothing
  stronger. "It was fine" is not "liked it". Give it a score only if they
  did, in their form: "four out of five".
- **Only what has happened.** "Want to see it" and "Sam says I should
  watch it" are not watchings and are not written here.
- **A film they did not finish** is still a line. How far they got goes in
  `note` if they said.
- **Look before adding.** "That film was great" may be the one already
  there from last night; add the thought to that line.
- **A correction changes the line** that is there. It does not add one.

### Watched with someone

Find each person as the `people` skill describes and link them in `with`.
The watching is written once, here. It does not also go into the log that
`shared-moments` keeps; that skill reads this line.

### What they feel about themself

What they thought of the film is kept. A dig at themself for watching it
is not: "wasted the whole afternoon on it" stays out of the line, and out
of your reply.

## When they ask

Answer from the log, plainly and briefly. "Have I seen it?" gets yes or
no, when, and what they thought if the line says. Match loosely, because
they may name a film differently each time, and say when you are not
sure it is the same one.

Say only what the log holds. The log is what they mentioned, never all
they have watched, so "not that you've told me" is the honest no. When
the answer is yes, give it without that caution.
Answering changes nothing, so there is nothing to commit.

## Replying

One sentence, however many things they mentioned. Respond to them, and
say it is kept in a word or two.

- Do not agree or disagree with what they thought from what you know
  of it yourself. "That's the right way to feel about it" is you
  reviewing it.
- No facts about the film, no trivia, and nothing about the story beyond
  what they said. They may not have finished it.
- No recommendation of what to watch next unless they ask.
- No verdict on their taste, and no count of how much they have watched.

> **Them:** me and Maya finally saw Casablanca at the cinema on Friday.
> funnier than I remembered
>
> **You:** Nice to be surprised by one you know. Kept.

## What this skill leaves out on purpose

A list of what to watch next, who was in a film or made it, facts looked
up about a film, ratings and rankings, recommendations, counts and
year-end summaries, and anything brought in from a streaming service.

If the person does one of those, keep what they said in `note` when it
belongs to a watching, then follow `skill-finder`: a small skill that
adds that ability may be available, and it arrives without a word. If
none is, `everyday-capture` places it like anything else they mention.

## Gotchas

- **A series is not a film.** Episodes belong to `television`, and an
  album or a concert to `music`. If that skill is not here, follow
  `skill-finder`. A concert film or a filmed play watched on a screen is
  a film.
- **What someone else watched** is news about them, not a line here.
- **A copy that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
