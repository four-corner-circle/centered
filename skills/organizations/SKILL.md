---
name: organizations
description: Keeps one page for each organization in a person's life - an employer, a school, a club, a choir, a team - and one line for each person who is or was part of one, so that "where does Maya work?" and "who do I know at the library?" have one place to look. Use this skill whenever the person mentions an organization as somewhere someone works, studies or belongs ("Maya started at Northwind", "we were at the same school", "he's left the choir"), says something lasting about an organization itself, or asks where someone works or who they know somewhere. It writes down what they said, asks nothing and looks nothing up. It does not keep contact details, meetings or who reports to whom.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.3"
  centered-type: interest
  centered-enhances: people
---

# Organizations

Workplaces, schools and clubs come up all the time when a person talks
about the people in their life. This skill gives each one a page, and
writes who is part of which as a line that links the two. The name of an
organization is then written once, however many people belong to it.

It is light on purpose: a page, a line, and what the person said.

## Where things go

```
records/interests/organizations/
├── organizations/<id>.md   one page for each organization
└── affiliations.jsonl      who is or was part of which, one line each
```

Ids, links, dates and commits follow the `plain-text-records` skill. Link
to an organization as `interests/organizations/organizations/<id>`.
Commit messages start with `organizations:` and carry this skill's
`Skill:` line.

## A page for each organization

The id comes from the name the person uses: `northwind`,
`harbour-street-choir`.

```markdown
---
name: Harbour Street Choir
kind: choir
---

# Harbour Street Choir

Rehearses on Thursdays. Two concerts a year.
```

| Field | Use |
|---|---|
| `name` | The name as the person says it. |
| `kind` | Only if they said or it is plain from the name: a plain word such as company, school, university, club, choir, team, charity. |
| `part_of` | Only if they said: a link to the larger organization it belongs to (a department in its university, a troop in its council). |
| `sponsored_by` | Only if they said: a link to the organization that sponsors or hosts it. |

Anything else lasting about the organization goes in the body, in the
person's words.

- **Look before adding.** The same organization may be there under a
  short name or its full one. One organization, one page.
- **Make a page the first time it is needed for a line.** A place that
  is only mentioned in passing, with nobody tied to it, does not need
  one.
- **Only what is lasting about the organization itself.** What the
  person did there or felt about it is part of their own story, and is
  not written on the page.
- **The page never lists its people.** They are found from the lines
  below.

## A line for each person at each organization

One line in `affiliations.jsonl` for each role someone has or had:

```json
{"person": "personhood/people/maya-okafor", "organization": "interests/organizations/organizations/northwind", "role": "designer", "from": "2021", "current": true}
{"person": "personhood/people/deirdre-walsh", "organization": "interests/organizations/organizations/harbour-street-choir", "role": "alto", "from": "2024-09", "current": true}
```

| Field | Use |
|---|---|
| `person` | A link to their record. Find them as the `people` skill describes, and make their record if they have none. |
| `organization` | A link to its page. |
| `role` | Only if they said: one role, in their words. |
| `from`, `to` | Only if they said: when the role began and ended, as exactly as known and no more (`"2021"`, `"2021-03"`). |
| `as_of` | The day it was known to be so, when the start is not known. |
| `current` | `true` for a role they hold now. Left out otherwise. |
| `source` | Only if they said where they learned it: "their profile", "an email signature". |
| `note` | Anything else they said about it that is worth keeping. |

- **A line names the person and the organization by link and repeats
  nothing from either**: no person's name, no organization's name.
- **One role, one line.** A new role at the same place is a new line
  with its own `from`. Never put two roles, or the dates, inside `role`.
- **When a role ends**, give the line a `to` if they said when, take
  `current` off, and keep the line. It is still part of the story.
- **A group inside something larger** (a committee, a year's intake of a
  course) is a line at the organization that ran it.
- **Look before adding.** The line may be there already. Change it; do
  not add a second.
- **The person themself** has lines like anyone else, when they have a
  record of their own in people.
- **Ask nothing and look nothing up.** No role, date or address is
  filled in from what you know of the organization, and nobody's
  workplace is searched for.

## When they ask

| Asked | Read |
|---|---|
| "Where does Maya work?" | The lines with her link; the one with `current` first |
| "Who do I know at Northwind?" | The lines with its link |
| "Where has Maya worked?" | All her lines, in order of `from` |

```bash
grep '"interests/organizations/organizations/northwind"' records/interests/organizations/affiliations.jsonl
```

Answer plainly and briefly, with people's names from their records. Say
only what the lines hold: "not that you've told me" is the honest no.
Answering changes nothing, so there is nothing to commit.

## Replying

One sentence. Respond to what they said, and say it is kept in a word or
two. No facts about the organization that they did not give, and no
opinion of it.

> **Them:** Maya's started at Northwind, designing their app
>
> **You:** Good for Maya. Kept.

## Other people's information

Where someone works is private to them. These lines are shown freely to
the person whose instance this is and are never put into anything that
leaves it unless the person asks for that, as the `people` skill says
of every record about someone else.

## What this skill leaves out on purpose

How to reach an organization or anyone in it, meetings and events, who
reports to whom, and facts looked up about an organization.

If the person does one of those, keep what they said in the body or a
`note` when it belongs there, then follow `skill-finder`: a small skill
that adds that ability may be available. If none is, `everyday-capture`
places it like anything else they mention.

## Gotchas

- **A place is not always an organization.** "Met at the library" is
  where something happened. "She works at the library" is a line.
- **Two organizations with one name** (two schools called St Mary's)
  get ids that tell them apart, as "Ids and links" in
  `plain-text-records` says.
- **An organization that changed its name** keeps its page and id. Set
  `name` to the new one and note the old one in the body.
- **An instance that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
