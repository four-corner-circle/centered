# The catalog and the manifest

Centered needs to know two things at all times: which skills are published,
and which skills a particular copy uses. Two small JSON files answer those
questions.

| File | Where it lives | What it answers |
|---|---|---|
| `skills/catalog.json` | The published repository, `centered` | Which skills does Centered publish, and at what version? |
| `manifest.json` | The top of a personal copy | Which skills are in use here, at what version, and where did each come from? |

Every published skill, of every kind, is in the one catalog.

A copy has the published skills in one of two ways, and `manifest.json`
lists them the same way in both:

- **In a plugin**, the way we strongly recommend. Where Centered is
  installed as a plugin, the copy holds only the person's own files, and
  the plugin carries the published skills and its own catalog. The list
  starts with the core and method skills, and others join it as they are
  wanted. See
  [Where a plugin carries the published skills](#where-a-plugin-carries-the-published-skills).
- **In the copy.** A copy of the template keeps every published skill in
  its own `skills/` folder, beside the person's own skills, from the
  start. It keeps the latest catalog it has seen as
  `catalogs/centered.json`, so it can tell what has been published
  since.

[What a personal copy holds](personal-copy.md) says more about both.

Both files are built from the skills themselves. Each skill describes itself
in its `SKILL.md`, and the files gather those descriptions in one place.
Neither file is edited by hand.

Neither file records when a skill arrived, changed or left: git history
already holds that.

## The catalog

```json
{
  "catalog_version": "1",
  "repository": "four-corner-circle/centered",
  "skills": [
    {
      "name": "skill-name",
      "type": "core",
      "version": "0.1.0",
      "description": "What the skill does and when to use it.",
      "path": "skills/skill-name",
      "digest": "sha256:…"
    }
  ],
  "pages": [
    {
      "path": "AGENTS.md",
      "digest": "sha256:…"
    }
  ]
}
```

| Field | Meaning |
|---|---|
| `catalog_version` | The version of this file format. |
| `repository` | The repository the catalog describes, as `owner/name`. |
| `skills` | One entry per skill, sorted by name. |
| `name`, `description` | Copied from the skill's `SKILL.md`. |
| `type`, `version` | Copied from the skill's metadata (`centered-type`, `version`). |
| `overrides`, `enhances` | Lists of skill names, copied from the skill's metadata. Left out when empty. |
| `taken_in` | The ids of offers from people's copies that have become part of this skill, copied from [`skills/taken-in.json`](../skills/taken-in.json), the one list a reviewer adds to by hand. A copy that finds the id of its own offer here puts its own version of the skill away. Left out when empty. |
| `path` | The skill's folder, from the top of the repository. |
| `digest` | A fingerprint of the skill's files. See [Digests](#digests). |
| `pages` | The pages at the top of the repository that a copy of the template keeps up to date beside its skills: `AGENTS.md` and `CLAUDE.md`. Each has its `path` and a `digest` of that one file. |

The catalog is how a copy of Centered learns of a skill published after
the copy was made, and of a newer version of one it holds.

## The manifest

```json
{
  "manifest_version": "1",
  "accepted": {"page": "docs/at-your-own-risk.md", "on": "2026-03-14"},
  "skills": [
    {
      "name": "skill-name",
      "type": "core",
      "version": "0.1.0",
      "source": "four-corner-circle/centered",
      "digest": "sha256:…"
    },
    {
      "name": "sourdough-bakes-user",
      "type": "user",
      "version": "0.1.0",
      "source": "local"
    },
    {
      "name": "skill-name-user",
      "type": "user",
      "version": "0.1.0",
      "source": "local",
      "copy_of": {
        "name": "skill-name",
        "version": "0.1.0",
        "digest": "sha256:…"
      }
    }
  ],
  "removed": ["skill-the-person-had-removed"],
  "pages": [
    {
      "path": "AGENTS.md",
      "source": "four-corner-circle/centered",
      "digest": "sha256:…"
    }
  ]
}
```

| Field | Meaning |
|---|---|
| `manifest_version` | The version of this file format. |
| `accepted` | The page of terms the person accepted, `page`, and the day they accepted it, `on`. A copy set up before acceptance was asked for has none until they accept. |
| `plugin` | Only where a plugin carries the published skills: the plugin's `name`, its `version` when it gives one, and `source`, the repository it is published from. Left out in a copy that holds the published skills itself. |
| `skills` | One entry per skill in use, sorted by name. |
| `name`, `type`, `version` | As in the catalog. |
| `source` | The repository the skill comes from, or `local` for a user skill. |
| `digest` | The fingerprint recorded when the skill was installed or last updated. User skills have none: they are yours to change. |
| `copy_of` | Only in a user skill that is the person's own copy of a published skill: that skill's name, and its version and fingerprint when the copy was last in step with it. The copy's own `version` is the same version. |
| `apart_from` | Only in a user skill that was written apart from a published skill and is used in its place, as an earlier update noted in some copies: that published skill's name. It is never kept in step with that skill, and never dropped by itself. |
| `offered` | Only in a user skill that was offered to Centered: the id of the offer, the fingerprint of the skill as it was then, and for a whole skill the name it was offered under. Dropped when the person changes the skill afterwards. |
| `moves` | One-time moves still to make, each for an offer Centered took in whose skill of the person's own was put away: the offer id, the published skill, the person's skill it came from, and `read`, the page in the published skill that says how (`references/moves/ID.md`), when it has one, and `offered_at`, the commit in which the copy made the offer: its skill as offered is its folder there. Taken off by `skill_sync.py moved` once the move is made. |
| `removed` | Names of published skills the person asked to have removed. An update does not bring one back. Left out when empty. |
| `pages` | The pages that came with a copy of the template, each with the repository it came from and the fingerprint recorded when it arrived or was last updated. Left out when the copy holds none, as beside a plugin. |

The published repository has no manifest. One is created when a personal
copy is set up.

### Where a plugin carries the published skills

Where Centered is installed as a plugin, the copy holds only the
person's own files, and the plugin carries the published skills.
`manifest.json` has the same shape there, with `plugin` added and no
`pages`:

```json
{
  "manifest_version": "1",
  "accepted": {"page": "docs/at-your-own-risk.md", "on": "2026-03-14"},
  "plugin": {
    "name": "centered",
    "version": "0.3.0",
    "source": "four-corner-circle/centered"
  },
  "skills": [
    {
      "name": "skill-name",
      "type": "core",
      "version": "0.1.0",
      "source": "four-corner-circle/centered",
      "digest": "sha256:…"
    },
    {
      "name": "sourdough-bakes-user",
      "type": "user",
      "version": "0.1.0",
      "source": "local"
    }
  ]
}
```

- `plugin` names the plugin. Where it is kept on a computer is not
  recorded: that differs from one computer to the next, and each script
  finds the others from its own folder.
- Each published skill in use is listed as in a copy of the template, with
  the version and fingerprint the plugin's catalog gives it. Its folder is
  in the plugin, not in the copy. The person's own skills are in the
  copy's `skills/` folder, as always.
- The versions listed are the ones in use, so `Skill:` lines and the
  checkup work the same way in both kinds of copy. When the plugin is
  updated, its entry and its skills' entries change together, in one
  commit, and the copy's history shows when the software changed.
- The list starts with the plugin's core and method skills, the ones the
  app lists itself. Its interest and shared skills join the list one at a
  time, when one is wanted, and an update adds a newly published skill
  only if it is core or method, or if a skill of the person's own was
  offered under its name. So the app's own list of skills stays
  short, and the descriptions of the skills in use are all there. Some
  apps leave the `SKILL.md` of a skill they do not list out of the plugin
  they install, so the plugin carries the page of each of those skills in
  `when-wanted/` as well.
- A skill the plugin carries that is named under `removed` is not used.
  One it no longer carries is taken off the list.
- The plugin's own catalog, `skills/catalog.json` in the plugin, stands in
  for `catalogs/centered.json`, which such a copy does not keep.
- There is no `pages`. No page is kept beside a plugin: the assistant
  reads the plugin's own `AGENTS.md` in its place.

A copy of the template can move to this shape once, when the person asks:
`skill_sync.py to-plugin`, run from the plugin, rewrites `manifest.json`
as setup would have written it beside the plugin. `plugin` is added and
`pages` goes. The list holds every core and method skill the plugin
carries, and of its interest and shared skills those the copy has used:
named on a `Skill:` line in its history, keeping records in a folder of
their name under `records/interests/`, named by a skill of the person's
own, or with a move under `moves` still to make. Each entry takes the
version and fingerprint the plugin's catalog gives. `accepted`,
`removed`, `moves` and the person's own skills stay as they were. A
published skill the plugin does not carry leaves the list. One whose
plugin version is a major version behind the copy's stops the move
before anything changes, since its records may be kept differently.
[What a personal copy holds](personal-copy.md#moving-to-the-plugin) says
what else the move does.

## What the two files make possible

- **Finding a newer version.** A skill has an update when its `version` in
  the published catalog is higher than in the manifest.
- **Finding a new skill.** A skill in the published catalog that the
  manifest neither lists nor names under `removed` has been published
  since the copy last looked, and arrives with the next update, whatever
  its kind. If a folder with its name is already in the copy, most often a
  skill of the person's own, that folder keeps its place and the
  published skill does not arrive.
- **Noticing a changed skill.** Published skills are not edited in a
  personal copy. If an installed skill's files no longer match the
  `digest` in the manifest, it has been changed.
- **Keeping a person's own copy in step.** When a published skill's
  fingerprint differs from the one under `copy_of`, the skill has changed
  since the copy was last in step. What changed is folded into the copy.
  When the copy and the published skill say the same, the copy is
  removed. See
  [A person's own copy of a published skill](skills.md#a-persons-own-copy-of-a-published-skill).
- **Keeping the first pages current.** A page has an update when its
  `digest` in the published catalog differs from the one in the
  manifest. If the page in the copy no longer matches the manifest, it has
  been changed by hand. Only `AGENTS.md` and `CLAUDE.md` are ever
  replaced this way, and only from `centered`. A person's own standing
  instructions live in preferences beside the skills they are about, which
  are user skills and are never replaced.
- **Choosing between skills.** The `type` of each skill in use gives the
  order in which skills are considered. See
  [Kinds of skill and their order](skills.md#kinds-of-skill-and-their-order).

Where a plugin carries the published skills, these go by the plugin's
own catalog in place of the latest one fetched. A newer version or a new
skill arrives with the plugin, and the manifest is brought in step with
what it carries, except that a new interest or shared skill waits until
it is wanted. Nothing of Centered's is in the copy there, so no skill or
page is put back, and no page is kept current.

## Digests

A digest is `sha256:` followed by a SHA-256 hash in lowercase hexadecimal.
It is computed over every file in the skill's folder that git tracks, or
would track. Where the folder is not in git, it is every file in it but
Python's caches:

1. List the files by their path inside the skill folder, using `/` between
   folders, and sort the paths.
2. For each file, write one line: the SHA-256 of the file's bytes in
   lowercase hexadecimal, two spaces, the path, and a newline.
3. The digest is the SHA-256 of those lines together, encoded as UTF-8.

A page's digest is simpler: the SHA-256 of that one file's bytes.

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
