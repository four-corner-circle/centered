---
name: bowel-movements
description: Keeps a person's bowel movements, one line for each, with its type on the Bristol stool scale when they give or describe it, so that patterns can be looked back over. Use this skill whenever the person says they have been to the toilet for a bowel movement in whatever words they use ("went this morning, type 4", "pooped", "BM"), describes one, says they have not been, corrects one, or asks how their bowel movements have been lately. It keeps what they said plainly, asks nothing, and gives no verdict and no medical opinion.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered-interests.
metadata:
  version: "0.1.1"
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
```

| Field | Use |
|---|---|
| `at` | When, as exactly as they said and no more. "This morning" is the date. |
| `bristol` | The type on the Bristol stool scale, a whole number from 1 to 7. Left out when they gave neither a type nor a description that fits one. |
| `note` | Anything else they said, in their words: colour, urgency, effort, pain, how much. |
| `went` | `false`, on a line for a day they say they did not go. Left out otherwise. |
| `sensitivity` | Always `sensitive`. Every line here is a health record. |

Dates and commits follow the `plain-text-records` skill. Commit messages
start with `bowel-movements:`, carry this skill's `Skill:` line and end
with the names line that `plain-text-records` describes.

```
bowel-movements: this morning, type 4

Skill: bowel-movements 0.1.1

<their full name>, assisted by <your name>
```

## The Bristol stool scale

Seven types, by form:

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

If they ask what the types are, give the table.

## Catching one

- **One movement, one line.** Two in a day are two lines.
- **Ask nothing.** Not which type, not what time, not how it was.
- **Add nothing.** No type worked out from what they ate, no time worked
  out from when they wrote.
- **"Didn't go today"** is a line with `"went": false`, only because they
  said so. Never write one for a day with nothing in the log.
- **A correction changes the line** that is there.

Their own word for it goes in the word list, as `plain-text-records`
says, and is the word to use with them.

## When they ask how it has been

Give the days and the types, plainly and briefly: "Monday a 4, Tuesday a
4, Thursday a 2, yesterday a 5." For a longer stretch, say which types
came up and on how many days each. A day with nothing in the log is a day
nothing was mentioned, not a day they did not go.

Answering changes nothing, so there is nothing to commit. Never bring it
up unasked.

## No verdicts, no medicine

- **Never judge a type or a pattern.** Not normal, healthy, good, bad,
  constipated or loose. The number is the description.
- **Never say what it means** or what caused it, and never advise food,
  drink, fibre or medicine.
- **Blood, black stools, or pain they call severe:** keep what they said,
  then say once, plainly and without alarm, that it is worth telling a
  doctor. Nothing more.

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

- **A copy that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
- **Before any of this is sent or shown to someone else**, follow
  `privacy-guard`.
