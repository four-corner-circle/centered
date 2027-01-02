# The catalog and the manifest

4C² Centered needs to know two things at all times: which skills are published,
and which skills a particular instance uses. Two small JSON files answer those
questions.

| File | Where it lives | What it answers |
|---|---|---|
| `skills/catalog.json` | The published repository, `centered`, and so the plugin | Which skills does 4C² Centered publish, and at what version? |
| `manifest.json` | A person's instance: the `.centered` folder of their own repository | Which skills are in use here, at what version, and where did each come from? |

Every published skill, of every kind, is in the one catalog.

A published skill is never in a person's instance. It is in
4C² Centered's folder: the plugin the assistant's app installed.
`manifest.json` lists the skills in use. The list starts with the core
and method skills, and others join it as they are wanted.
[What a personal instance holds](personal-instance.md) says more.

Both files are built from the skills themselves. Each skill describes itself
in its `SKILL.md`, and the files gather those descriptions in one place.
Neither file is edited by hand, with one exception: an assistant writes
`manifest.json` itself where a skill says to, as one that cannot run the
programs does.

Neither file records when each skill arrived, changed or left: git history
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
| `taken_in` | The ids of offers from people's instances that have become part of this skill, copied from [`skills/taken-in.json`](../skills/taken-in.json), the one list a reviewer adds to by hand. An instance that finds the id of its own offer here puts its own version of the skill away. Left out when empty. |
| `path` | The skill's folder, from the top of the repository. |
| `digest` | A fingerprint of the skill's files. See [Digests](#digests). |
| `pages` | The pages an assistant reads first, `AGENTS.md` and `CLAUDE.md`. Each has its `path` and a `digest` of that one file, so a change to either changes the catalog. No instance holds them: they are read from 4C² Centered's folder. |

The catalog is how an instance learns of a newer version of a skill it uses,
and of a skill published since it last looked.

## The manifest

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
  "removed": ["skill-the-person-had-removed"]
}
```

| Field | Meaning |
|---|---|
| `manifest_version` | The version of this file format. |
| `accepted` | The page of terms the person accepted, `page`, and the day they accepted it, `on`. An instance set up before acceptance was asked for has none until they accept. Two more are there only when the terms have changed since: `again`, the days on which they agreed once more, and `asked`, the day they were last asked whether they still agree, which goes once they do. A no to changed terms is not noted here: it is a line in the person's preference beside `plain-text-records`. |
| `plugin` | What carries the published skills: its `name`, its `version` when it gives one, and `source`, the repository it is published from. Where it is kept on a computer is not recorded: that differs from one computer to the next, and each script finds the others from its own folder. `since` is the day on which what it carries last changed, as an update saw it, and `reminded` the day the person was last told that updates may not be reaching their app. `clone` is `true` in an instance that was set up earlier with a clone of 4C² Centered's repository, and is left out otherwise. |
| `skills` | One entry per skill in use, sorted by name. |
| `name`, `type`, `version` | As in the catalog. |
| `source` | The repository the skill comes from, or `local` for a user skill. |
| `digest` | The fingerprint the catalog gave the skill when it joined the list or was last updated. User skills have none: they are yours to change. |
| `copy_of` | Only in a user skill that is the person's own copy of a published skill: that skill's name, and its version and fingerprint when the copy was last in step with it. The copy's own `version` is the same version. |
| `apart_from` | Only in a user skill that was written apart from a published skill and is used in its place, as an earlier update noted in some instances: that published skill's name. It is never kept in step with that skill, and never dropped by itself. |
| `offered` | Only in a user skill that was offered to 4C² Centered: the id of the offer, the fingerprint of the skill as it was then, and for a whole skill the name it was offered under. A copy loses it when the person changes the copy afterwards. |
| `moves` | One-time moves still to make. One that a version of a skill asks of every instance already in use has the published `skill`, its `version` and `read`, the page in that skill that says how (`references/moves/VERSION.md`). One for an offer 4C² Centered took in, whose skill of the person's own was put away, has the `offer` id, the published `skill`, `from`, the person's skill it came from, `read` (`references/moves/ID.md`) when there is such a page, and `offered_at`, the commit in which the instance made the offer: its skill as offered is its folder there. Taken off by `skill_sync.py moved` once the move is made. |
| `moved` | One-time moves of versions that were made here, each with the published `skill` and its `version`, so that none is asked for twice. Left out when there are none. |
| `saved_along` | The day on which the person had heard that what else they keep in their repository is saved along with their records, and had said what should stay out. `sync_instance.py push --told` writes it. Left out until then, and nothing of theirs is saved along. |
| `removed` | Names of published skills the person asked to have removed. An update does not bring one back. Left out when empty. |

The published repository has no manifest. One is created when a personal
instance is set up.

### How the list is kept

- Each published skill in use is listed with the version and fingerprint
  that the catalog in 4C² Centered's folder gives it. Its folder is there,
  not in the instance. The person's own skills are in the instance's `skills/`
  folder.
- The versions listed are the ones in use, except in an app that is
  behind, as below, so `Skill:` lines and the checkup go by them. When
  4C² Centered is updated, its entry and its skills' entries change
  together, in one commit, and the instance's history shows when the
  software changed.
- The list starts with the core and method skills, the ones an app lists
  itself where 4C² Centered is a plugin. The interest and shared skills
  join the list one at a time, when one is wanted, and an update adds a
  newly published skill only if it is core or method, or if a skill of
  the person's own was offered under its name. So an app's own list of
  skills stays short, and the descriptions of the skills in use are all
  there. Some apps leave the `SKILL.md` of a skill they do not list out
  of the plugin they install, so the plugin carries the page of each of
  those skills in `when-wanted/` as well. In such an app a person's own
  copy of one of those skills can be neither made nor kept in step,
  since the skill's folder there is not whole: that is done from an app
  that installs the whole plugin.
- An instance may be used from several apps, and one of them may carry an
  earlier 4C² Centered than the others. That app leaves the list as it
  is, so the versions listed are always those of the latest one. Every
  app does the same when everyone is set back to an earlier release,
  until the next one is out.
- A published skill that is named under `removed` is not used. One that
  4C² Centered no longer carries is taken off the list.
- An instance keeps no catalog of its own. It goes by the one in
  4C² Centered's folder, `skills/catalog.json`.
- No page of 4C² Centered's is kept in an instance. The assistant reads
  the `AGENTS.md` in 4C² Centered's folder. The page of that name at the
  top of a person's repository is a short one of another kind, which
  only leads there.
- A manifest with no `plugin` is from an instance that held 4C² Centered's
  skills itself, as an instance made from 4C² Centered's repository once did.
  That way of keeping an instance is no longer kept current, and
  `skill-updates` changes nothing there.
  [What a personal instance is not](personal-instance.md#what-a-personal-instance-is-not)
  says how to go on with one.

## What the two files make possible

- **Finding a newer version.** A skill has an update when its `version` in
  the catalog is higher than in the manifest.
- **Missing nothing in between.** The version noted for a skill says which
  versions this instance has been through. When the plugin carries a
  newer one, `skill-updates` notes under `moves` what each version since
  asks of an instance already in use. The version a skill had when it was
  taken off the list is in the history of `manifest.json`, so one that
  comes back later misses nothing either.
- **Finding a new skill.** A core or method skill in the catalog that
  the manifest does not list has been published since the instance last
  looked, and joins the list with the next update. A new interest or
  shared skill waits until it is wanted, and one the person had removed
  stays away.
- **Keeping a person's own copy in step.** When a published skill's
  fingerprint differs from the one under `copy_of`, the skill has changed
  since the copy was last in step. What changed is folded into the copy.
  When the copy and the published skill say the same, the copy is
  removed. See
  [A person's own copy of a published skill](skills.md#a-persons-own-copy-of-a-published-skill).
- **Choosing between skills.** The `type` of each skill in use gives the
  order in which skills are considered. See
  [Kinds of skill and their order](skills.md#kinds-of-skill-and-their-order).

The catalog these go by is the one in 4C² Centered's folder, never one
fetched for the purpose. A newer version or a new skill arrives with
the plugin, and the manifest is brought in step with what it carries.
Nothing of 4C² Centered's is in the instance, so no skill or page is
ever put back there.

A person's own standing instructions live in preferences beside the
skills they are about, which are user skills and are never replaced.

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

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
