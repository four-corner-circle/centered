# What a personal copy holds

A personal copy of Centered is a private git repository that belongs to one
person. It starts as a copy of `four-corner-circle/centered` and becomes
theirs when the `centered-setup` skill has run.

| Path | What it is | Who changes it |
|---|---|---|
| `manifest.json` | The skills installed in this copy. Its presence marks a copy that has been set up. See [The catalog and the manifest](catalog-and-manifest.md). | Setup, and the skills that add, update and remove skills. |
| `settings.json` | The person's choices. | Setup, and the person, by asking. |
| `catalogs/` | The latest list of skills each published repository offers, one file per repository. This is how a copy knows about every available skill without holding it. | The `skill-updates` skill. |
| `skills/` | The skills themselves: core skills from the start, interest and shared skills as they are needed, and the person's own user skills. | Updates, and the person's own user skills. |
| `records/` | Everything the person has told Centered. A fresh copy starts with sample records in it. | The person, by talking. |

The published repositories have none of `manifest.json`, `settings.json`
or `catalogs/`.

## Sample records

Centered comes with a small set of invented records in `records/`, so that
a person can try it before any of it is about them. Each is marked
`sample: true`. What the person records about their own life is never
marked, so the samples can be removed in one go at any time, leaving
everything of theirs in place. See
[`records/README.md`](../records/README.md).

## Settings

```json
{
  "settings_version": "1",
  "updates": "on",
  "telemetry": "off",
  "privacy": "checked"
}
```

| Setting | Values | Meaning |
|---|---|---|
| `settings_version` | `"1"` | The version of this file format. |
| `updates` | `on`, `off` | Whether newer versions of skills, and skills not yet installed, may arrive. `off` freezes the copy as it is. |
| `telemetry` | `on`, `off` | Whether short summaries of how skills were used may be sent to the people who make Centered. It is `off` unless the person turns it on. |
| `privacy` | `local`, `checked`, `attested` | How it was established that the copy is private: it has no remote, GitHub reports it private, or the person has said so. |
| `sources` | A list of repositories | Optional, and meant for testing. Where skills come from, in place of the three Four-Corner Circle repositories. |

The file records no dates. The git history shows when each choice was made
and changed.

## What a personal copy is not

- **Not a fork.** A fork of a public repository is public. Make a copy
  instead: on GitHub, "Use this template", set to Private.
- **Not public.** Everything in `records/` is private. Setup will not write
  records anywhere it cannot establish as private.
- **Not a place to edit published skills.** Core, interest and shared
  skills change only by update. A personal variation is a user skill that
  overrides or enhances the original. See
  [Kinds of skill and their order](skills.md#kinds-of-skill-and-their-order).

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
