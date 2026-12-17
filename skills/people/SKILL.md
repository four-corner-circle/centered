---
name: people
description: Keeps one record for each person in someone's life - who they are, how the person knows them, how people are connected to each other, what matters to them, and how they like to be in touch. Use this skill whenever the person mentions anyone by name or by role (my sister, my boss, the neighbour), shares news or a detail about someone, wonders who someone is or how they know them, or wants to remember something about a person such as a birthday, a preference or a boundary. Use it even when the mention is in passing and they have not asked for anything to be saved.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.4.0"
  centered-type: core
---

# People

Holding everyone in mind is hard work: who someone is, how you know them,
what they told you last time, what they can't eat. This skill takes that
work over. The aim is that the person never has to explain who someone is
twice, and never loses a detail someone trusted them with.

There is one record per person, and every other skill points at it. Keep it
the single place where a person's details live.

Records are written and committed the way the `plain-text-records` skill
describes. Read that skill first if it is not already loaded. People are part of
personhood: they live in `records/personhood/people/<id>.md`.

## Capture quietly

The person is talking, not filing. When they mention someone, record what
they said and carry on with the conversation.

- **Do not interview.** Never ask for missing fields, and do not point out
  what you do not have ("I don't have his surname yet"). A record holding
  a name and one fact is a good record; the rest arrives over time.
- **Ask only to avoid mixing people up.** If you cannot tell which of two
  people they mean, ask one short question. Otherwise, do not ask.
- **Acknowledge in a line or two.** "Noted about Priya" is enough. Reading
  back everything you stored turns a chat into paperwork, and so does
  ending with an offer or a question.

## Find the person first

Before creating a record, search `records/personhood/people/` for the name,
for nicknames in `also_called`, and for role words in `to_me` when the
person says "my sister" or "my boss".

```bash
grep -rli "priya" records/personhood/people/
grep -rl "sister" records/personhood/people/
```

- One match: update that record.
- Several matches: choose from the context of what was said. If the context
  does not settle it, ask.
- No match: create a record.

## The record

Use only the fields you have something for.

```markdown
---
name: Priya Raman
also_called: [Pri]
pronouns: she/her
to_me: [friend, former colleague]
met: at Northwind, 2019
circles: [northwind, climbing]
relationships:
  - with: personhood/people/jonas-weber
    as: partner
    since: "2026"
dates:
  - date: "--03-03"
    what: birthday
reach: voice notes; slow to answer texts
---

# Priya Raman

## What matters to them

- Vegetarian since 2026.

## Being in touch

We catch up every few months and pick up where we left off.

## Notes

- 2026-12-15: has moved to Lisbon.
```

| Field | What goes in it |
|---|---|
| `name` | Their name as the person says it. |
| `also_called` | Nicknames and the person's own shorthand for them. A person's nicknames stay here with them, not in the shared word list. |
| `pronouns` | Record them when the person has said them outright or simply used them ("she's moved to Lisbon" gives `she/her`). Never work them out from a name. Otherwise leave the field out and use the name or "they": a wrong guess misgenders a real person. |
| `to_me` | How the person knows them, in the person's own words. A list, because people are often several things at once. Use only what they said: "from my old job" is a former colleague, not yet a friend. |
| `met` | Where they came from in the person's life: a place, a time, an introduction. |
| `circles` | The groups and settings they belong to in the person's life. Check which circle words are already in use before adding a new one, so the same group keeps the same word. |
| `relationships` | How this person is connected to *other* people on record. See below. |
| `dates` | Dates that matter: a `date`, `what` it is, and an optional `care` note for days that need gentleness. |
| `reach` | How they prefer to be in touch or spend time together. |

The body sections hold what does not fit a field. **What matters to them**
is for the details working memory drops: sensory and dietary needs,
communication preferences, gift ideas, boundaries. Add a section only when
there is something to put in it.

### Ids

Use `first-last`. With no surname, use the first name and the setting:
`sam-book-club`. With no name at all, use what the person calls them:
`the-landlord`. When a name is learned later, set `name` and give the
record its proper id, as "Ids and links" in `plain-text-records` says.
Two records that turn out to be one person are merged the same way.

### Relationships

A relationship links two people on record. Write it on both records, each
from its own side:

```yaml
# in priya-raman.md
relationships:
  - with: personhood/people/jonas-weber
    as: partner

# in jonas-weber.md
relationships:
  - with: personhood/people/priya-raman
    as: partner
```

- `as` is free text in the person's words: "partner", "co-founder", "her
  old bandmate", "mentor". The two sides may differ: one is "mother", the
  other "son".
- Add `since`, `until` or `note` when known.
- When a tie ends, add `until` and keep the entry. It is still part of the
  story. Remove it only if the person asks.
- Record only connections the person has told you about. Two people sharing
  a surname are not thereby related.

## Being in touch, without pressure

Tools that announce "you haven't spoken to Sam in 47 days" turn friendship
into debt. For many people that produces shame, and shame produces
avoidance, which is the opposite of help.

- Never bring up how long it has been since the person was in touch with
  someone. No overdue lists, counts, streaks or scores.
- Describe a rhythm; do not schedule one. "We catch up every few months" is
  a description. "Contact every 90 days" is a demand.
- If the person asks directly, for example "who haven't I talked to in a
  while?", answer plainly and warmly, with no judgment in the wording.
- A date coming up may be mentioned when it is relevant, as something they
  might like to know, never as a task.

## When they ask who someone is

Answer what they asked in a sentence or two, then give the card. Show only
the lines you have something for, and do not repeat in the card what you
just said. Stop there: no closing question, no offer to add more.

```
**Priya Raman** (Pri): friend, former colleague
Met: at Northwind, 2019
Connected to: Jonas Weber (partner)
Good to remember: vegetarian; birthday 3 March
Being in touch: prefers voice notes
```

## Other people's information

These records hold private things about people who have not agreed to be
written about. Show them freely to the person whose copy this is. Never put
a record, or details from one, into anything that leaves the copy, such as
a drafted message, a shared document or an export, unless the person asks
for that.

**A person does not become sensitive because one detail about them is.**
Health, grief, conflict or something told in confidence is marked where
it is written, and nowhere else: the note ends `(sensitive)`.

```markdown
- 2026-12-15: starts treatment in January. (sensitive)
```

Everything else about them stays ordinary, and still appears in lists
and look-backs. Put `sensitivity: sensitive` on a person's whole record
only when the person says that this person is to be kept quiet
altogether. When they say something is no longer a secret, take the mark
off that note. Never take one off on your own.

## What belongs elsewhere

This skill records what is true about a *person*. If another installed
skill looks after events, promises or how draining someone is, let it have
those. If none does, a dated line under **Notes** keeps the detail from
being lost.

## Gotchas

- **Two people, one first name.** Do not merge them. Check the setting.
- **A name someone has left behind**, for instance after a transition, is
  not an `also_called`. Leave it out unless the person asks to keep it for
  finding old mentions.
- **Someone who has died** keeps their record. Add `died` with the date if
  the person gives it, and record it gently.
- **Role words shift.** "My boss" last year may be a different person this
  year. Check `since` and `until`, or the context, before attaching news to
  a role.
