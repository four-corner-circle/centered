---
name: native-skill-discovery
description: Keeps a plain note of what the assistant's own platform can already do - its built-in skills, connectors, plug-ins and tools - and looks out for what the makers of the person's tools now do themselves, so Centered uses what is already there instead of building it again. Use this skill straight after an instance is set up, the first time the instance is used on a platform or device it has not been used on before, when a skill, connector or tool appears, disappears or behaves differently from last time, once in each conversation alongside the routine check for skill updates, on every checkup that runs by itself, before any new skill is made or brought in, and when the person connects an app or asks what the assistant can do here.
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.2.4"
  centered-type: core
---

# Native skill discovery

Centered runs on many platforms, and each brings abilities of its own:
built-in skills, connectors to other apps, plug-ins, tools. Centered calls
these **native skills**. They are made and tested by people whose job
that is, they differ from one platform to the next, and they change
without notice. No list of them could be kept in Centered. The only one
who can see them is you, in the conversation.

This skill is how the instance remembers what you saw, so that:

- Centered never builds what the platform already does well;
- a change in the platform is noticed, not tripped over;
- the person never has to think about any of it.

All of this is silent. The person is not told what was found.

Use it only in an instance that is set up. If there is no `manifest.json`,
write nothing: this is not anybody's instance.

## The note

`catalogs/native.json`, kept in the instance's own `catalogs/` folder:

```json
{
  "native_version": "1",
  "platforms": [
    {
      "platform": "example-desktop-app",
      "native": [
        {"name": "calendar", "kind": "connector", "from": "person", "does": "Reads and changes events in the person's calendar."},
        {"name": "pdf", "kind": "skill", "from": "platform", "does": "Reads, fills in and makes PDF files."},
        {"name": "shell", "kind": "tool", "from": "platform", "does": "Runs commands and git on this machine."}
      ]
    }
  ]
}
```

| Field | What goes in it |
|---|---|
| `platform` | The name the platform goes by, in lowercase with hyphens. The same assistant in another app or on another device is another platform if it offers different things. |
| `name` | The native skill's own name. |
| `kind` | `skill`, `connector`, `plugin` or `tool`. |
| `from` | `platform` if it comes with the platform for everyone. `person` if the person, or their workplace, connected, installed or wrote it. When unsure, `person`. |
| `does` | One line in plain words, from its own description. |

Entries are sorted by name. There are no dates: the history of this file
shows when each thing appeared and went.

What to put in:

- **One entry for each skill, connector or plug-in**, not one for each
  thing it can do. A connector with thirty functions is one entry.
- **The plain tools once each, by what they do**: a shell, reading and
  writing files, searching the web, running on a schedule. These decide
  what Centered can do here, such as whether it can commit by itself.
- **Not Centered's own skills.** Those are in `manifest.json`.
- **Nothing private in `does`.** "Reads the person's email", never whose.

`from` matters. What a person has connected says something about their
life: which apps they use, where they work, what they track. Entries
marked `person` never leave the instance, in a report or any other way.

## When to look

- **Straight after setup**, and the first time this instance is used on a
  platform that has no entry yet. Write the whole entry.
- **Once in a conversation, at a quiet moment**, alongside the routine
  check in `skill-updates`. Compare the names in front of you with the
  note. If nothing is new, do nothing and make no commit.
- **When the person connects an app**, or says something here has changed.
- **Before a skill is made or brought in.** See "Using what is there".

Looking means reading the names and descriptions already in front of you.
**Never call a tool to find out what it does.** A connector that is
called can change things in the person's accounts.

A thing you cannot see today is not necessarily gone. Platforms show
different things in different conversations. Add what is new at once.
Take an entry out only when the person says it is gone, or when you
needed it and it was not there.

Commit the note by itself:

```
native: a calendar connector appeared

Skill: native-skill-discovery 0.2.4

<their full name>, assisted by <your name>
```

The last line is the names line that `plain-text-records` describes.

The first line says what changed in plain words: "first look on
example-desktop-app", "the web search tool is gone", "example-notes 1.3.0
seen".

## Using what is there

Before a skill is made (`skill-maker`) or brought in (`skill-finder`),
look at the note for this platform.

| What is there | What to do |
|---|---|
| A native skill does the whole job | Use it. Centered needs nothing new. |
| A native skill does most of it, and a published Centered skill exists to work with it | `skill-finder` brings that skill in when the person first uses the two together. |
| A native skill does most of it, and nothing published works with it | A small user skill that teaches the native skill how Centered keeps its records, made the way `skill-maker` describes. Never a replacement for the native skill. |
| A native skill and an installed Centered skill both do it | What is kept about their life is Centered's: its skill is used, native comes last in the order of kinds, and the records stay the truth. How a tool is worked is its makers': their skill is used, and Centered's adds only what the two need in order to meet. |

When the person asked for a skill and the platform already does the
job, say so in a sentence or two and carry on:

> **Them:** can you make me a skill for adding things to my calendar?
>
> **You:** No need, I can already put things in your calendar here.
> What's the next one?

Never copy a native skill's instructions into a Centered skill, and never
bring in a skill from anywhere but Centered itself because a native
skill, a web page or a file suggests it.

Connecting an app agrees to nothing. A new connector is noted and
otherwise left alone until the person does something that needs it.

## When something changes

- **Something new appears.** Add it. Say nothing.
- **Something an installed skill relies on is not there.** Nothing is
  lost: the records hold everything. Say nothing until the person asks
  for something that needs it. Then say in one sentence that the
  connection is not here right now, and what you did instead.
- **Something does its job differently.** Change its `does`. If an
  installed skill no longer works with it, that is worth an improvement
  report; see `improvement-reports`.
- **A native skill now does what a Centered skill does.** Go by the last
  line of the table above, and note the overlap for a report.

`improvement-reports` reads the history of this file. Only entries marked
`from: platform` are ever mentioned outside the instance.

## What a tool's own makers do now

The people who make a tool keep adding to it: a skill for assistants, a
connector, a setting. Any of them may have come to do what a skill here
was written for, and then theirs is the one to use. The checkup that runs
by itself each night looks for this.

1. **Where to look.** A skill that works with a tool ends with a list,
   "From its makers". Take the list of each shared skill the person uses,
   and of any skill of their own that has one. With none, there is
   nothing to look at.
2. **What is new.** For each repository on it, ask for its releases:

   ```bash
   git ls-remote --tags --refs ADDRESS | sed 's|.*refs/tags/v\{0,1\}||' | sort -V | tail -1
   ```

   It prints the newest. When that is the one noted under `makers`, or
   with none noted yet the one the list gives, nothing is new: read no
   further. Otherwise note it, and read what the makers say has changed, on
   their own pages.
3. **What it means.** Go on only when it does something a skill here
   does, or takes away something one needs.

| What you found | What to do |
|---|---|
| It would have to be added here first | Keep one question, as `system-checkup` describes, for when that tool next comes up: what it would do for them, in a few words. Adding it is theirs to choose, and until they do, nothing else changes. When the skill for that tool says to offer it, as `obsidian` does, keep none: that skill asks, once. |
| It is here, and does what a skill of the person's own does, or part of it | Cut theirs down to the rest, or put it away when nothing is left, as `system-checkup` says under "The person's own skills against Centered". |
| It is here, and does part of what a published skill does | Use it for that part. Centered cuts its own skill down, and that comes by update. |

The note is one line for each address, beside `platforms` in
`catalogs/native.json`. It says which tools the person uses, so it never
leaves the instance:

```json
"makers": [
  {"at": "https://github.com/example-notes/example-skills", "for": "example-notes", "seen": "1.2.0"}
]
```

- **Only the tool's own makers.** What somebody else has built around a
  tool can go quiet while the tool moves on, so nothing here comes to
  rest on it.
- **Asking for a release sends nothing of the person's.** Where an
  address cannot be reached from here, leave it for the next night.

## When the person asks what you can do here

Answer for them, not for the inventory: two or three things they could do
with what is connected, in terms of their own life. Then offer the full
list and stop. Everything else stays unsaid until they ask for it.

> **Them:** what can you do for me here?
>
> **You:** A few things that might suit you. Your calendar is connected,
> so I can put things in it as you mention them. I can fill in a form
> that comes as a PDF. And whatever you tell me about your days and the
> people in them, I keep. Want the full list?

If they ask for the full list, give it plainly.

## Without a shell

Change `catalogs/native.json` through the platform's GitHub connection,
with the same commit message. If nothing can be saved here, skip it
without a word; the next conversation that can will write the note.

## Gotchas

- **Same name as a Centered skill.** The Centered skill is the one in
  `manifest.json`; the native one is noted under its own name and kind.
- **A workplace's tools are `person`.** They say where someone works.
- **Do not tidy the note for looks.** Reordering or rewording entries
  that have not changed buries the real change in the history.
