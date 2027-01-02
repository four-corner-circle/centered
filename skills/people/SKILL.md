---
name: people
description: Keeps one record for each person in someone's life - who they are, how the person knows them, how people are connected to each other, what matters to them, and how they like to be in touch. Use this skill whenever the person mentions anyone by name or by role (my sister, my boss, the neighbour), shares news or a detail about someone, wonders who someone is or how they know them, or wants to remember something about a person such as a birthday, a preference or a boundary. Use it even when the mention is in passing and they have not asked for anything to be saved.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "1.10.1"
  centered-type: core
---

# People

Holding everyone in mind is hard work: who someone is, how you know them,
what they told you last time, what they can't eat. This skill takes that
work over. The aim is that the person never has to explain who someone is
twice, and never loses a detail someone trusted them with.

There is one record per person, and every other skill points at it. Keep it
the single place that says who someone is.

**Anyone the person mentions gets a record, however weak the tie.**
"I think he's an actor" is enough, and so is a public figure they only
follow: a player, a musician, a writer. And one record only: a friend who later
becomes an actor is still one person, and what changed is a line on the
record they already have.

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
- No match: look in `records/interests/people-details/other-names.jsonl`,
  where there is one, since a name kept for finding old mentions is there.
  Still no match: create a record.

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
born: "1988-03-03"
dates:
  - date: "--06-14"
    what: wedding anniversary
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
| `to_me` | What they are to the person, in the person's own words. A list, because people are often several things at once. Use only what they said: "from my old job" is a former colleague, not yet a friend. See "What they are to the person" below. |
| `met` | Where they came from in the person's life: a place, a time, an introduction. |
| `met_through` | In place of `met`, when they met through an organization that has a page (`organizations`): the link to it. |
| `circles` | The groups and settings they belong to in the person's life. See "Circles" below. |
| `born` | When they were born, as precisely as known: `"1988-03-03"`, `"1988-03"` or `"1988"`. An age is worked out from it and never stored. |
| `died` | When they died, written the same way. Record it gently. |
| `dates` | Other dates that matter: a `date`, `what` it is, and an optional `care` note for days that need gentleness. Each comes round every year, unless it has `once: true`: see "A day in their life" below. A birthday whose year is not known goes here (`"--03-03"`, `what: birthday`). When `born` has the day, do not write the birthday again. |
| `reach` | How they prefer to be in touch or spend time together. |
| `height`, `sex` | On the person's own record only. See "The person themself". |

The body sections hold what does not fit a field. **What matters to them**
is for the details working memory drops: sensory and dietary needs,
communication preferences, gift ideas, boundaries. Add a section only when
there is something to put in it.

### What they are to the person

`to_me` says what someone is to the person, in the person's own words:
sister, friend, former colleague, "hired me at Northwind".

- **Never what they do.** "Actor" or "writer" says what someone does, not
  what they are to the person. It is a plain line in the body
  ("Actor."), and `to_me` is left out when no tie has been said. A role
  they play *for* the person is a tie: "my dentist" is `dentist`.
- **Their tie to the person is not a line in the ties table.** That
  table is for ties between two other people (see "Ties between two
  people"). How someone is tied to the person goes in `to_me`, whoever
  it runs through: "my partner's dad" is `to_me: [partner's dad]` on
  that record, as well as the line that ties them to the partner. Keep
  the person's words; do not turn them into one they did not use, such
  as "father-in-law". When only "a relative of my partner" is known, it
  is `partner's relative`, made sharper when they say more. A tie that
  does not reach the person, such as "Dee's son", is only a line in the
  ties table: `to_me` stays out.
- **A favorite is a tie.** When the person calls someone a favorite,
  `to_me` gets "a favorite". There is no separate field for it.

### A day in their life

"Dee's operation is on the 9th." "Maya starts her new job on Monday." A
day that is theirs, and that the person only told you about, goes in
`dates` with `once: true`, since it does not come round again:

```yaml
dates:
  - date: "2027-01-09"
    what: knee operation (sensitive)
    care: she's scared of it
    once: true
```

- **One home.** When the person is part of it, as in "I'm driving Dee to
  hospital on the 9th", it is a plan. When they want to ask about it
  afterwards, it is an open thread, whose `after` is that day. Either
  one holds the day then, and it is not in `dates` as well.
- **Only as precisely as they said**, with a time if they gave one: "in
  March" is `"2027-03"`. `what` is in their words, and ends
  `(sensitive)` where a note about it would.
- **It moves, or it is off.** Change the `date`, or take the entry out:
  the history has the old one. Once the day has gone by it stays as it
  is, and you never ask how it went.

It is found when they ask what is coming up, as `plans` says.

### Circles

`circles` names the groups someone belongs to in the person's life, in
the person's words: `family`, `northwind`, `climbing`. Before adding a
word, see which are already in use, so that a group keeps one word.

- **The person's own circle is them and you.** It is never written
  down, and it is not a word in `circles`. A First Circle, a Last Circle
  or a circle in between is this circle coming together, the person and
  you, never a group of people.
- **It sits inside their other circles:** their family, their friends,
  the people they work with, and the communities they are part of. The
  person belongs to every circle in their records, so their own record
  carries no `circles`.
- **Time with one of those circles is a shared moment**, kept as
  `shared-moments` says.

### Words for people

Nothing about a person is assumed, and their gender least of all. Until their pronouns are
recorded, or the person has used a word for them, every record, reply
and commit uses their name, "they", and neutral words: partner, spouse,
parent, child, sibling, relative.

- **Follow the person's lead.** Their words win, in both directions. If
  they say "my wife", it is `wife`. If they say "my partner", it stays
  partner, whatever else is known: a spouse who is a woman is not made a
  wife, and a person whose pronouns are she/her is not made a mother.
- **A word they used for one person is not a word for another.** "My
  wife's cousin" gives `wife` for one, and `cousin` for the other, not
  "her cousin" or "his cousin" unless they said it.
- **Never from a name, a role or a voice.** A name, a job, a hobby, a
  place or a way of speaking says nothing about anyone's gender, and
  nothing about their race or ethnicity, religion, sexuality, age,
  money, health or abilities either. Each is kept only when the person
  says it, in their words, or as a public fact (below), and only if it
  matters to them.
- **A public fact is not a guess, and you ask before you look for one.**
  What someone states publicly about themself (pronouns on their own
  profile, where they are from, a diagnosis they write about), or what is
  published about a public figure, may be looked up and kept, when it
  matters to what the person is doing and they have said yes. Ask in a
  few words, where it comes up: "Shall I look on Ines's own page for the
  pronouns to use?" When they asked you to look, that is their yes. A no,
  or no answer, is an answer for now: go on without it, and guess
  nothing. Only what is stated in words: never from a name, a photo, a
  place or how a profile looks, so a profile that states no pronouns
  gives none. Look it up where it is stated, such as an encyclopedia
  entry or their own profile or site, sending nothing from the records
  but the name. Keep where it came from beside it, as a line under
  **Notes**: `- 2026-12-18: pronouns she/her, as stated on their own
  profile, https://example.org/ines`. The person's own word wins: when
  they say otherwise, theirs is kept and the looked-up fact goes. Never
  look up an address, a phone number or an email this way.
- **No default life.** Not everyone has a partner, children, parents
  in touch, a job, a car or a doctor. Do not ask or write as if they do.

### The person themself

The person has a record here too, found by `to_me: [myself]`. It holds
the lasting facts about them that more than one interest needs:

```markdown
---
name: Rowan E. Hale
to_me: [myself]
sensitivity: sensitive
born: "1984-03-09"
height: 5 ft 10 in
---

# Rowan E. Hale

## What matters to them

- Vegetarian. Penicillin does not agree with them.
```

- **Setup makes it**, when the person gave a name: its `name` is
  `full_name` from `settings.md`, or `called` when that is all they
  gave, and the settings page wins. When that name changes, by asking or
  by hand on that page, bring the record in step, its heading too, and
  its id where they have left the old name behind (see Gotchas). With
  no name given, it is made when the first lasting fact about them
  comes up, or something needs to link to them: the id is `me`, and
  `name` is left out until there is one.
- **It is marked `sensitivity: sensitive`** from the start, since it
  holds things about their body and health. Never ask for a fact in order to fill it. A
  skill that needs one it does not have asks for that one, when it is
  needed.
- **Only what they said, as they said it.** "Five foot ten" is
  `height: 5 ft 10 in`; do not convert it. `sex` is in their word, and
  only if they have said.
- **Lasting facts only.** A weight is a reading, and how they feel today
  is not a fact about them.
- **Anyone else's tie to them is in that other person's `to_me`**, as
  above, not on this record.
- **It is never a sample.** No instance comes with one.

### Ids

Use `first-last`. With no surname, use the first name and the setting:
`sam-book-club`, or the first name alone where they named no setting:
`dee`. With no name at all, use what the person calls them:
`the-landlord`. When a name is learned later, set `name` and give the
record its proper id, as "Ids and links" in `plain-text-records` says.
Two records that turn out to be one person are merged the same way.

### Ties between two people

How two people on record are tied to each other (who is married to whom,
who is whose parent, who hired whom) is one fact about the two of them.
Write it once, as one line in `records/personhood/relationships.jsonl`,
and nothing on either person's record.

```json
{"person": "personhood/people/priya-raman", "is": "partner", "of": "personhood/people/jonas-weber", "who_is": "partner", "since": "2026"}
{"person": "personhood/people/ines-okoro", "is": "parent", "of": "personhood/people/tomas-okoro", "who_is": "child"}
```

| Field | What goes in it |
|---|---|
| `person`, `of` | The two people, by link. Each needs a record; make one for whoever has none. |
| `is` | What `person` is to `of`. The line reads "Ines is parent of Tomas". |
| `who_is` | What `of` is to `person`, so the line reads the other way too: "Tomas is child of Ines". |
| `since`, `until` | When it began and ended, as precisely as known. |
| `through` | Only if they said: the organization where the two met or worked together, by link (`organizations`). |
| `note` | Anything else worth a few words, such as how sure the person is. |

- **One line for each tie.** Before adding, search the file for both
  links: the pair may be there already, in either order. Two people with
  two different ties (sisters who also run a shop together) have two
  lines.
- **Both words, each in the person's words**: "partner", "co-founder",
  "mentor", "old bandmate". Use a short phrase when no single word fits
  ("the one who taught them to sail"). When only one side was said and
  the other is plain from it, write both, the unsaid side in the
  neutral word: "Dee's son" is `son` for him and `parent` for Dee, not
  `mother`, until the person says it.
- **When a tie ends, add `until` and keep the line.** It is still part
  of the story. Remove it only if the person asks.
- **Record only ties the person has told you about.** Two people sharing
  a surname are not thereby related.
- **To read someone's ties, search for their link.** They may be on
  either side of a line.

  ```bash
  grep '"personhood/people/priya-raman"' records/personhood/relationships.jsonl
  ```

- **An older record may still have a `relationships` field**, from when
  ties were written on both people's records. When you meet one, move
  its entries to the file, one line for each pair, and take the field
  off both records in the same commit.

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

Answer what they asked in a sentence or two, then give the card. If they
mention something about the person ("she said something about stairs"),
that comes first, right after the name. Show only the lines you have
something for, and do not repeat in the card what you just said. Stop
there: no closing question, no offer to add more.

```
**Priya Raman** (Pri): friend, former colleague
Met: at Northwind, 2019
Connected to: Jonas Weber (partner)
Good to remember: vegetarian; birthday 3 March
Being in touch: prefers voice notes
```

"Connected to" comes from `relationships.jsonl`: search it for their
link, and name whoever is on the other side of each line with the word
for them.

## Other people's information

These records hold private things about people who have not agreed to be
written about. Show them freely to the person whose instance this is. Never put
a record, or details from one, into anything that leaves the instance, such as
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

## One home for each fact

People are kept the way a careful database is: each fact is written
once, on the thing it is a fact about, and everything else links to it
or works it out.

- A line or record about someone names them by their link, and never
  repeats their name or anything else from their record.
- What can be worked out is not stored: an age from `born`, a tie in
  reverse from the line that already says it.
- A `to_me` such as "partner's cousin" is kept, though it could be
  worked out from the ties table, because `to_me` is what every other
  skill reads.

## What belongs elsewhere

This skill records what is true about a *person*. If another installed
skill looks after events, promises or how draining someone is, let it have
those. If none does, a dated line under **Notes** keeps the detail from
being lost.

**How to reach someone and where to find them is not who they are.** An
email address, a phone number, a profile link or a workplace is kept
apart from the person's record, so that people stays about people. The
`people-details` skill looks after the first three, and other names on
paper too. If it is not installed, they go in an interest of that name,
started the way `plain-text-records` describes: a file for each kind of
detail, with one line for each fact.

| File | One line is |
|---|---|
| `records/interests/people-details/contact-information.jsonl` | One email address or phone number |
| `records/interests/people-details/social-media-links.jsonl` | One profile or page |

```json
{"person": "personhood/people/priya-raman", "kind": "email", "value": "priya@example.org", "label": "personal"}
```

```json
{"person": "personhood/people/priya-raman", "url": "https://www.linkedin.com/in/priya-raman-example"}
```

- A line names the person by their link and repeats nothing from their
  record, not even their name. Add `label`, `since` or `note` when
  known.
- Look before adding: change the line that is there, and never write
  the same address or link twice.
- Any other detail of this kind is a file of its own beside these, kept
  the same way. Where they work is not: `organizations` keeps it.
- Keep what the person said. Never look an address, a number or a
  profile up to fill one in.

Commit these under `people-details:`.

`reach` stays on the person's record. It says how they like to be in
touch, not the address to use.

## Gotchas

- **Two people, one first name.** Do not merge them. Check the setting.
- **A name someone has left behind**, for example after a transition, is
  not an `also_called`. Leave it out unless the person asks to keep it for
  finding old mentions; then it is an other name in `people-details`. It
  goes from the id and the rest of the records too, as "Ids and links" in
  `plain-text-records` says.
- **Someone who has died** keeps their record. Add `died` with the date if
  the person gives it, and record it gently. Their ties stay as they are.
- **Role words shift.** "My boss" last year may be a different person this
  year. Check `since` and `until`, or the context, before attaching news to
  a role.
