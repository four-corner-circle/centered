# A small skill

Read this when you are about to write or change a skill of the person's
own.

## The layout

```
skills/
└── sourdough-bakes-user/
    └── SKILL.md
```

One folder, named the same as the skill, holding one `SKILL.md`. That is
all a first version needs. Every file is plain text: `.md`, `.json`,
`.jsonl` or `.py`.

## The file

```markdown
---
name: sourdough-bakes-user
description: Keeps each sourdough bake the same way, so bakes can be compared. Use whenever the person mentions baking a loaf, feeding or using their starter, or asks how a past bake went.
metadata:
  version: "0.1.0"
  centered-type: user
---

# Sourdough bakes

Each bake is one line in `records/interests/sourdough/log/`, by month:

| Field | What goes in it |
|---|---|
| `at` | The day of the bake. |
| `what` | `bake` |
| `hydration` | As they say it: `"78%"`. |
| `bulk` | How long the bulk went: `"5 hours"`. |
| `crumb` | Their own words: `"a bit tight"`. |

Leave out whatever was not said. Do not ask for the missing ones.

When asked how bakes have been going, read the log and answer in a
sentence or two.

Records are written the way the `plain-text-records` skill describes.
```

Keep the frontmatter in exactly this simple form: one `key: value` per
line, with `metadata` values indented beneath it. Put double quotes around
the version, and around a description that contains a colon.

To hold the person's preferences for an existing skill, name it after that
skill with `-user-pref` on the end, and add one line under `metadata`:

```yaml
  centered-enhances: people
```

Several names are separated by spaces. `centered-overrides` is never
written by hand: it marks a copy of a whole skill, which `SKILL.md` says
how to make.

## The description does the most work

The description is all that is seen when deciding whether to use the
skill, so it has to say both what the skill does and when to use it.

- Write the "when" as things the person would say or do, including the
  loose ways they say it: "baked", "another loaf", "fed Gerald".
- Lean towards being used. A skill that is not picked up helps nobody.
- Up to 1024 characters, and no angle brackets.

## The body

- **Short.** Say what an assistant would not already know: where the
  records go, which fields, the person's preferences. Leave out anything
  it would do anyway.
- **Say why** where it matters. "Do not ask for missing fields; being
  asked is what made them stop logging last time" lets the next reader
  handle a case you did not think of. A bare rule does not.
- **Their words.** Field names, categories and examples use the words the
  person uses.
- **No pressure built in.** No required fields, streaks, targets, scores
  or reminders unless they asked for exactly that.
- **Point, do not repeat.** Dates, ids, links, commits and privacy are in
  `plain-text-records`. Name it and move on.

## Before it is listed

The `register` step checks these. Without a shell, check them by hand.

- The folder name and `name` match: lowercase letters, numbers and single
  hyphens, at most 64 characters.
- The name ends in `-user`, or in `-user-pref` when it holds preferences
  for an existing skill, which `centered-enhances` then names. No other
  skill has the name.
- There is a description, of at most 1024 characters, with no angle
  brackets.
- `metadata` has `version` (three numbers, in quotes) and
  `centered-type: user`.
- Anything named by `centered-enhances` is a skill that exists, published
  or another of the person's own. Where they have a copy of a published
  skill, it names the published one and not the copy, and nothing adds to
  a skill that adds back to it. There is no `centered-overrides`, except
  in a copy of a whole skill, where it and the version are left as they
  were written.
- `SKILL.md` is under 500 lines, and every file is plain text.

## As it grows

A skill earns its next version by being used. When the person corrects
how something was kept, or asks for one more thing, change the skill so
that the next time goes right, and raise its version.

If `SKILL.md` gets long, move detail into `references/<topic>.md` and say
in `SKILL.md` exactly when to read it. If the same fiddly step keeps being
done by hand, a short Python script under `scripts/` can do it; say how to
run it. Neither is needed at the start.

To test a skill more carefully than by using it, try it on two or three
things the person might really say, once with the skill and once without,
and compare. If the result is as good without it, the skill is not
needed.
