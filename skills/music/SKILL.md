---
name: music
description: Keeps the music a person listens to, one line for each time they mention it, so they can look back and answer "what was that album I had on all of last month?". Use this skill whenever the person mentions music they heard or put on ("had Kind of Blue on all week", "been listening to a lot of Nina Simone", "saw a band at the Old Fire Station on Saturday"), says what they thought of a song, an album, an artist or a concert, or asks what they have been listening to, when they heard something, or what concerts they have been to. It writes down what they said, asks nothing and looks nothing up. It does not keep playlists, a list of what to hear next, facts about artists, ratings or recommendations.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.3"
  centered-type: interest
---

# Music

This skill remembers the music the person listens to, as they mention it.
It is light on purpose: one line for each mention, in their words. That
is all it does.

Most listening is never mentioned, and that is fine. This is not a count
of plays. It keeps what mattered enough to say.

## What a line looks like

One line for each mention, in
`records/interests/music/log/YYYY-MM.jsonl`:

```json
{"at": "2026-12-15", "heard": "Kind of Blue", "note": "on most evenings this week"}
```

| Field | Use |
|---|---|
| `at` | When they heard it, as exactly as they said and no more. For something that ran over days ("all week"), the day they told you. |
| `heard` | What it was, named the way they named it: a song, an album, an artist, a band, a playlist, a station. |
| `by` | Only if they said who it is by. |
| `live` | `true` only when they were there in person: a concert, a gig, a recital. |
| `thought` | Only if they said: what they made of it, in their words and kept whole. "Bit long but lovely" is one thought, not a thought and a note. |
| `where` | Only if they said: the venue, "in the car", "at Dee's". |
| `with` | Only if they said: links to the people they heard it with. |
| `note` | Anything else they said about it that is worth keeping, in their words. |

Dates, links and commits follow the `plain-text-records` skill. Commit
messages start with `music:`, carry this skill's `Skill:` line and end
with the names line that `plain-text-records` describes.

```
music: Kind of Blue most evenings

Skill: music 0.1.2

<their full name>, assisted by <your name>
```

## Catching what they heard

- **One mention, one line.** "On most evenings this week" is one line
  with those words in `note`. It is never seven lines.
- **Ask nothing.** Not who it is by, not which album, not what they
  thought.
- **Look nothing up and add nothing you know.** If they said "Kind of Blue",
  `heard` is "Kind of Blue" and there is no `by`, however sure you are. No
  year, genre, track list or band members. Do not work out whether it is
  a song or an album.
- **Their opinion is theirs.** `thought` holds what they said and nothing
  stronger. Give it a score only if they did, in their form.
- **Only what has happened.** "Want to see them live" and "Sam says I
  should listen to it" are not listenings and are not written here.
- **Look before adding.** "Still on that album" may be the line already
  there from Monday; add to its `note`.
- **A correction changes the line** that is there. It does not add one.

### Heard with someone

Find each person as the `people` skill describes and link them in `with`.
A concert with a friend is written once, here. It does not also go into
the log that `shared-moments` keeps; that skill reads this line.

### What they feel about themself

What they thought of the music is kept. A dig at themself for liking it
or playing it too much is not: "embarrassing, I know" stays out of the
line, and out of your reply.

## When they ask

Answer from the log, plainly and briefly. Name a thing as the lines have
it, with who it is by when a line says. Match loosely, because they may
name a thing differently each time, and say when you are not sure it is
the same one.

Say only what the log holds. The log is what they mentioned, never all
they have listened to. Answering changes nothing, so there is nothing to
commit.

## Replying

One sentence, however many things they mentioned. Respond to them, and
say it is kept in a word or two.

- Do not agree or disagree with what they thought from what you know
  of it yourself. "They are the best at that" is you reviewing it.
- No facts or trivia about the music or the people who made it.
- No recommendation of what to hear next unless they ask.
- No verdict on their taste, and no remark on how much they have played
  something.

> **Them:** Kind of Blue has been on most evenings this week
>
> **You:** Good company for an evening. Kept.

## What this skill leaves out on purpose

Playlists, a list of what to hear next or concerts to go to, who the
members of a band are, facts looked up about a song, an album or an
artist, ratings and rankings, recommendations, play counts and year-end
summaries, and anything brought in from a music service.

If the person does one of those, keep what they said in `note` when it
belongs to a listening, then follow `skill-finder`: a small skill that
adds that ability may be available, and it arrives without a word. If
none is, `everyday-capture` places it like anything else they mention.

## Gotchas

- **A film or a show about music is not music.** A concert film belongs
  to `movies` and a music programme to `television`. Playing the
  soundtrack afterwards is a line here. If that skill is not here, follow
  `skill-finder`.
- **Playing an instrument or singing** is not listening and is not kept
  here. It belongs to `making-music`; if that skill is not here, follow
  `skill-finder`.
- **What someone else was listening to** is news about them, not a line
  here.
- **A copy that is not set up.** Nothing is written until it is. See
  `plain-text-records`.
