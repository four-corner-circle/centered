---
name: people-details
description: Keeps what the person knows about people beyond who they are to them - how to reach them (email addresses, phone numbers, postal addresses), their profiles and pages online, and the other names they have gone by - in an interest of its own, one line for each fact, apart from the people records. Use with the people skill whenever any of these comes up, when the person asks how to reach someone or whether someone is on a site, and when contacts are brought in from somewhere else.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: interest
  centered-enhances: people
---

# People details

Everyone the person has any tie to has one record in people
(`records/personhood/people/<id>.md`), and only one. That record holds
who they are to the person, and the `people` skill looks after it.

What is kept *about* them beyond that lives in an interest,
`records/interests/people-details/`, started the way `plain-text-records`
describes. This skill looks after it, in place of the short default the
`people` skill gives.

## One fact, one line

Each kind of detail is a file of its own, with one line for each fact.
A line names the person it is about by their link and says nothing else
about them: not their name, and nothing that can be worked out from
another line or another record.

| File | One line is | Fields |
|---|---|---|
| `contact-information.jsonl` | One email address, phone number or postal address | `person`, `kind` (`email`, `phone`, `address`), `value`, and `label`, `since`, `source`, `note` when known |
| `social-media-links.jsonl` | One profile or page | `person`, `url`, and `label`, `since`, `source`, `note` when known. The site is not written down: the address says it |
| `other-names.jsonl` | One other name | `person`, `name`, `kind` (`birth`, `married`, `professional`, `former`, `legal`), and `note` when known |
| `details.jsonl` | One person, at most one line each | `person`, `added`, and any other fact there is only one of for each person |

A line of contact information or a link looks like the examples in
`people`, with `source` added when there is one ("their email signature",
"a contacts export"). An other name:

```json
{"person": "personhood/people/priya-raman", "name": "Priya R. Menon", "kind": "professional", "note": "the name on their published papers"}
```

A line of single details, where `added` is the day the person first
came into the records: written when their people record is made, or the
day they were brought in with others, and never guessed for someone
already there.

```json
{"person": "personhood/people/priya-raman", "added": "2026-11-28"}
```

- **Find the person first**, as the `people` skill says, and make their
  record in people if they have none. Never write a line for someone
  with no people record.
- **Look before adding a line.** The same address, link or name may be
  there already. Change that line; never add a second.
- **Keep what was given as it was given.** An address or a link is
  written as the person gave it, with `https` added to the front of a
  link that lacks it, and nothing else changed. When a name is two kinds at once,
  such as a married name used for work, use the kind the person called
  it and say the other in `note`.
- **A nickname is not an other name.** What friends call someone goes in
  `also_called` on their people record, as `people` says. This file is
  for names on paper: a birth name, a married name, a professional name.
- **A legal name** is an other name of kind `legal`, kept only when an
  official record needs it. It is never shown or said unless that record
  is the task.
- **Never keep a trans or nonbinary person's former name**, in any file,
  even if it turns up in something brought in. The one exception is the
  one `people` makes: the person asks to keep it for finding old
  mentions. It is then a line of kind `former`, and is never shown or
  said unless that is the task.
- **Where someone works, studies or belongs is not here.** If an
  installed skill looks after organizations, let it have that. If none
  does, it is a file of its own beside these, kept the same way.
- **Any other kind of detail** the person wants kept is also a file of
  its own beside these, one line for each fact.

## What stays on the person's record

Who they are to the person (`to_me`), how they met, their circles, when
they were born and died, and `reach`: how they like to be in touch,
which is not the address to use.

Ties between two people are not on either record and not here: they are
lines in the ties table, as `people` says.

## Answering

| Asked | Read |
|---|---|
| "How do I reach Priya?" | `contact-information.jsonl`, the lines with Priya's link, and `reach` on Priya's record |
| "Is Priya on LinkedIn?" | `social-media-links.jsonl` |
| "Did Priya go by another name before?" | `other-names.jsonl` |

```bash
grep -h '"personhood/people/priya-raman"' records/interests/people-details/*.jsonl
```

Answer with what is there, plainly. When there is nothing, say so; never
look an address or number up to fill the gap.

Commit under `people-details:` with this skill's `Skill:` line.

## The person themself

The person has a record in people like anyone else, as `people` says, so
their own details are kept the same way, in the same files, under their
own link: their home address, phone and email are lines in
`contact-information.jsonl`.

## Rules

- These are private details about people who did not agree to be written
  about: the `people` skill's care applies to every field here.
- Record what the person said or brought in, with its source when there
  is one. Never look up a phone number, an address or a profile to fill
  a field.
- When a batch of contacts is brought in, match each to a people record
  first, as `people` says, and keep only the kinds of detail listed
  here or kept already.
