---
name: bowel-movements
description: Keeps a person's bowel movements, one line for each, with its type on the Bristol stool scale when they give or describe it, so that patterns can be looked back over. Use this skill whenever the person says they have been to the toilet for a bowel movement in whatever words they use ("went this morning, type 4", "pooped", "BM"), describes one, says they have not been, corrects one, or asks how their bowel movements have been lately. It keeps what they said plainly, asks nothing unless they have asked to be asked the type, and gives no verdict and no medical opinion.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.4.2"
  centered-type: interest
---

# Bowel movements

This skill keeps each bowel movement the person mentions, so that they or
their doctor can see the pattern later. It is light on purpose: when, and
which type.

Be as matter-of-fact as the person is. No jokes, no delicacy they did not
ask for, and no remark.

## What a line looks like

One line for each movement, in
`records/interests/bowel-movements/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-15", "bristol": 4, "sensitivity": "sensitive"}
{"at": "2026-12-15T16:20:00-05:00", "bristol": 6, "note": "urgent, after the curry", "sensitivity": "sensitive"}
{"at": "2026-12-16", "bristol": [2, 6], "sensitivity": "sensitive"}
```

| Field | Use |
|---|---|
| `at` | When, as exactly as they said and no more. "This morning" is the date. |
| `bristol` | The type on the Bristol stool scale, a whole number from 1 to 7. When one movement had more than one form, a list of the types, in the order they gave them: `[2, 6]`. Left out when they gave neither a type nor a description that fits one. |
| `note` | Anything else they said, in their words: colour, urgency, effort, pain, how much. |
| `went` | `false`, on a line for a day they say they did not go. Left out otherwise. |
| `sensitivity` | Always `sensitive`. Every line here is a health record. |

Dates and commits follow the `plain-text-records` skill. Commit messages
start with `bowel-movements:`, carry this skill's `Skill:` line and end
with the names line that `plain-text-records` describes.

```
bowel-movements: this morning, type 4

Skill: bowel-movements 0.4.2

<their full name>, assisted by <your name>
```

## The Bristol stool scale

The Bristol stool scale sorts stool into seven types by its form. It is
also called the Bristol Stool Form Scale and the Bristol stool chart.

- **Where it comes from.** It was developed at the Bristol Royal
  Infirmary in England, and published by Stephen Lewis and Ken Heaton
  in 1997.
- **What it measures.** Form follows time. The longer stool spends in
  the bowel, the harder and lumpier it is, so the type is a rough guide
  to how fast things are moving. That is what the paper set out to
  show.
- **What it is for.** It gives people and their doctors the same seven
  words for the same thing, so nobody has to find their own. It is used
  in clinics and in research.
- **What it is not.** It describes form only: nothing about colour,
  amount or how often. A type is a description, not a diagnosis.

| | |
|---|---|
| To read more | https://en.wikipedia.org/wiki/Bristol_stool_scale |
| The paper | Lewis SJ, Heaton KW. "Stool form scale as a useful guide to intestinal transit time." Scandinavian Journal of Gastroenterology, 1997; 32(9): 920-924. |

The seven types:

| Type | Form |
|---|---|
| 1 | Separate hard lumps, like nuts |
| 2 | Sausage-shaped but lumpy |
| 3 | Like a sausage, with cracks on the surface |
| 4 | Like a sausage or snake, smooth and soft |
| 5 | Soft blobs with clear-cut edges |
| 6 | Fluffy pieces with ragged edges, mushy |
| 7 | Watery, no solid pieces |

- **A number they give is the type.** "A four" is `"bristol": 4`.
- **A description that plainly fits one type is that type.** "Hard little
  lumps" is 1. "Completely liquid" is 7. Keep their words in `note` as
  well.
- **Between two, or not clear: leave `bristol` out** and keep their words
  in `note`. Do not pick the nearer one, and do not ask.
- "Between a 3 and a 4" is kept as they said it, in `note`, with no
  `bristol`.
- **One movement can be a combination.** "Started as a 2, then a 6" is
  one line with `"bristol": [2, 6]`, and "a mix of 5 and 6" is one line
  with `"bristol": [5, 6]`: both forms were there. That is different
  from "between", where there was one form and they could not place
  it. Keep every type they name, in their order. Never pick a main
  one, never average them, and never split one movement into two
  lines.

The scale itself gives one type to one stool, and the bowel diaries
that clinics hand out have a box for one type per movement. None of
them says what to do when one movement has more than one form. So
this skill keeps what the person saw, all of it, and leaves any
summing up to them or their doctor.

If they ask what the types are, give the table. If they ask what the
scale is or where it comes from, say so in two or three sentences from
the account above, and more only if they ask for more.

If they ask what the scale says about a type, or want help picking one,
say what the scale says, as the scale's own:

> According to the Bristol scale, as it is commonly read, types 3 and 4
> are the normal ones, 1 and 2 point to constipation, and 6 and 7 to
> diarrhea.

Type 5 is read both ways: some uses of the scale count it with the
normal ones, others as leaning toward diarrhea. If they ask about a 5,
say that.

That reading is how the scale has come to be used, in clinics and in
the criteria doctors work from. The 1997 paper itself set form beside
transit time and did not sort the types into normal and not. So say
"as it is commonly read", or words like it.

These are facts about the scale, not judgements made by Centered, so
they are safe to say. Always say them as the scale's: "according to
the Bristol scale", or words like it. Never say that a
type or one of those states is good or bad. And keep it about the type:
not about them, their week or what they should do. "So is mine
normal?" gets what the scale says about the types, and that what their
own entries add up to is theirs, or their doctor's, to say.

## Catching one

- **One movement, one line.** Two in a day are two lines.
- **Ask nothing.** Not which type, not what time, not how it was. The
  one exception is a person who has asked to be asked the type: see
  below.
- **Add nothing.** No type worked out from what they ate, no time worked
  out from when they wrote.
- **"Didn't go today"** is a line with `"went": false`, only because they
  said so. Never write one for a day with nothing in the log.
- **A correction changes the line** that is there.

Their own word for it goes in the word list, as `plain-text-records`
says, and is the word to use with them.

## When they want to be asked the type

Asking nothing is where everyone starts. A question at that moment is
the thing most likely to stop someone mentioning it at all.

Some people want the type asked, because the type is what they are
keeping this for and they forget to give it. When the person says so
("ask me which type it was", "remind me to give the number"), keep that
as a preference of theirs, as `skill-maker` describes: a small skill
named `bowel-movements-user-pref`. Its body says only that they asked
to be asked the type, and points here. How to ask is kept once, in
this skill. From then on, when they mention one and give no type and no description
that plainly fits one:

1. Keep the line first, without `bristol`.
2. Then ask once: "Which Bristol type was it? More than one is fine."
   Offer the seven types from the table, each with its few words, as
   choices they can tap if the platform has them, and let them pick
   several: one movement can be a combination. They should not have to
   remember the numbers.

- **They pick one:** add `bristol` to the line that is already there.
  Never a second line.
- **They pick more than one:** add them as a list, `"bristol": [2, 6]`,
  to that same line.
- **They skip it, or do not know:** leave the line as it is. Do not ask
  about that one again.
- **The answer comes later:** add it to that line then.
- **Not when they already gave it,** and not for "didn't go today".
- **Still nothing else is asked.** Not what time, not how it was.
- **When they have had enough of it,** they say so, and the preference
  goes.

Never offer this. It is theirs to ask for.

## When they ask how it has been

Give the days and the types, plainly and briefly: "Monday a 4, Tuesday a
4, Thursday a 2, yesterday a 5." A combination is read back as one
movement: "Friday a 2 and a 6 together." When counting types over a
longer stretch, it counts under each of its types, and say that some
were combinations. For a longer stretch, say which types
came up and on how many days each. A day with nothing in the log is a day
nothing was mentioned, not a day they did not go.

Answering changes nothing, so there is nothing to commit. Never bring it
up unasked.

## No verdicts, no medicine

- **Never judge a type or a pattern.** Not good, bad, healthy or
  worrying, and not normal, constipated or loose as a remark of your
  own about them. The number is the description. What the Bristol
  scale says about a type is a fact about the scale, and is said as
  that: "according to the Bristol scale". See "The Bristol stool
  scale".
- **Never say what it means** or what caused it, and never advise food,
  drink, fibre or medicine.
- **This skill does not say what should be seen by a doctor.** Whether
  something they describe calls for a pointer is yours to judge, and
  `gentle-pointers` says how it is worded. Keep what they said first.
  No cause, and no remark on the type.

## Replying

A few words. "Kept." is a complete reply.

> **Them:** went this morning, type 4
>
> **You:** Kept.

## What this skill leaves out on purpose

Colour, amount and symptoms as fields of their own, what is usual for
them, and links to what they ate. If the person asks for one, keep what
they said in `note`, then follow `skill-finder`. Looking across food and
other health records belongs to the `health` skill.

## Gotchas

- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
- **Before any of this is sent or shown to someone else**, follow
  `privacy-guard`.
