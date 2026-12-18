---
name: television
description: Keeps the television a person watches, one line for each time they mention watching a show, so they can look back and answer "what was I watching?" or "where had I got to?". Use this skill whenever the person mentions a series, show or programme they watched ("two more episodes of Happy Valley", "finished the series last night", "had the cooking show on all afternoon"), says what they thought of one, or asks what they have been watching, when they watched something, or how far they said they had got. It writes down what they said, asks nothing and looks nothing up. It does not keep a list of what to watch next, episode guides, cast, ratings or recommendations.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.1"
  centered-type: interest
---

# Television

This skill remembers the television the person watches, as they mention
it. It is light on purpose: one line for each sitting with a show, in
their words. That is all it does.

## What a line looks like

One line for each sitting with one show, in
`records/interests/television/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-14", "watched": "Happy Valley", "episode": "the last two", "thought": "what an ending"}
```

| Field | Use |
|---|---|
| `at` | When they watched it, as exactly as they said and no more. "Last night" is yesterday's date. |
| `watched` | The show, named the way they named it. |
| `episode` | Only if they said: which or how many, in their words. "The finale", "three episodes", "series 2 episode 4". |
| `thought` | Only if they said: what they made of it, in their words and kept whole. "Slow but worth it" is one thought, not a thought and a note. |
| `where` | Only if they said: "at Dee's", "on the train". |
| `with` | Only if they said: links to the people they watched it with. |
| `note` | Anything else they said about it that is worth keeping, in their words. |

Dates, links and commits follow the `plain-text-records` skill. Commit
messages start with `television:`, carry this skill's `Skill:` line and
end with the names line that `plain-text-records` describes.

```
television: the last two of Happy Valley

Skill: television 0.2.1

<their full name>, assisted by <your name>
```

## Catching what they watched

- **One sitting with one show, one line.** Three episodes in an evening
  is one line with `"episode": "three episodes"`. Two shows in an evening
  are two lines.
- **Ask nothing.** Not which episode, not what they thought, not who with.
- **Look nothing up and add nothing you know.** No episode titles or
  numbers they did not give, no series count, cast, channel or year. Do
  not work out which episode they must be on.
- **Their opinion is theirs.** `thought` holds what they said and nothing
  stronger. Give it a score only if they did, in their form.
- **Only what has happened.** "Want to start it" and "Sam says I should
  watch it" are not watchings and are not written here.
- **Giving up on a show** is worth a line when they say so: put what they
  said in `note`.
- **Look before adding.** "That episode was great" may be the sitting
  already there from last night; add the thought to that line.
- **A correction changes the line** that is there. It does not add one.

### Watched with someone

Find each person as the `people` skill describes and link them in `with`.
The sitting is written once, here. It does not also go into the log that
`shared-moments` keeps; that skill reads this line.

### What they feel about themself

What they thought of the show is kept. A dig at themself for watching it
is not: "wasted the whole evening" stays out of the line, and out of
your reply. How much anyone watches is never remarked on, and hours are
never added up.

## When they ask

Answer from the log, plainly and briefly: one short line for each show,
the most recent first, with where they said they had got to if the lines
say. "Lately" is the last two or three weeks. Leave out dates and the
earlier sittings unless they ask for them. Match loosely, because they
may name a show differently each time.

Say only what the log holds. The log is what they mentioned, never all
they have watched, so "the last you told me was the end of the second
series" is as far as you go. Do not add that there may be more; that
caution is for when the answer is no. Answering changes nothing, so there
is nothing to commit.

## Replying

One sentence, however many things they mentioned. Respond to them, and
say it is kept in a word or two.

- Do not agree or disagree with what they thought from what you know
  of it yourself. "That's the right way to feel about it" is you
  reviewing it.
- Nothing about the story beyond what they said, and nothing about what
  comes next. They are probably partway through.
- No facts or trivia about the show.
- No recommendation of what to watch next unless they ask.
- No remark on how much or how long, and a kind one is still a remark:
  not "three in a night is a good night".

> **Them:** stayed up for the last two Happy Valleys, which was stupid of
> me on a work night. what an ending though
>
> **You:** A proper ending is worth having. Kept.

## What this skill leaves out on purpose

A list of what to watch next, which episode comes next, episode guides,
who was in a show or made it, facts looked up about a show, ratings and
rankings, recommendations, counts of hours or episodes, and anything
brought in from a streaming service.

If the person does one of those, keep what they said in `note` when it
belongs to a sitting, then follow `skill-finder`: a small skill that adds
that ability may be available, and it arrives without a word. If none
is, `everyday-capture` places it like anything else they mention.

## Gotchas

- **A film is not television**, even when it was on the television. It
  belongs to `movies`, and an album or a concert to `music`. If that
  skill is not here, follow `skill-finder`.
- **Anything that comes in episodes or goes out as a broadcast** is
  television: a drama, a documentary series, the news, a quiz.
- **A game of sport is not television**, whether they watched it on a
  screen or went to see it. It belongs to `sports`, which keeps every
  game they watched in one place. A programme about sport, such as a
  documentary series, stays here. If `sports` is not here, follow
  `skill-finder`.
- **What someone else watched** is news about them, not a line here.
- **A copy that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
