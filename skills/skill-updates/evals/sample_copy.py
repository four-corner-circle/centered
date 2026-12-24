#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Build a sample personal instance of Centered, and sample places to update it from.

    python3 sample_copy.py DIRECTORY [--updates off] [--edit SKILL [--put-back]] [--with SKILL]
                           [--removed SKILL] [--formerly] [--own-copy aside|in|clash]
                           [--shipped-samples] [--newer-page] [--edit-page] [--own-page]
                           [--method [--own-folder]]
                           [--remote kept|new|gone] [--elsewhere newer|both|clash]
                           [--place own-branch|off-main]
                           [--time-zone NAME] [--plugin-too]
    python3 sample_copy.py DIRECTORY --plugin [--unchanged] [--own-copy aside|in|clash]
                           [--pref] [--time-zone NAME]

Two folders are made, and a third with --remote:

  DIRECTORY           a set-up personal instance: this repository's skills, a
                      manifest, settings, and two invented people. It
                      belongs to an invented person, Rowan E. Hale, who is
                      called Rowan; the system and the agent keep their
                      usual names. It is a git repository with no remote,
                      unless --remote is given.
  DIRECTORY-sources   holds "centered", a stand-in for the published
                      repository as it is today, which the instance's
                      settings.md names as its source. It has the same
                      skills, with "people" one minor version on (it gains
                      a section on how a name is said) and "open-threads"
                      one patch on, and four small sample skills published
                      since the instance was set up: three interest skills
                      (houseplants, watering-rhythm, reading-list) and one
                      shared skill (plant-sitter-notes), and with --method
                      a fifth, a method skill (sample-practice)
  DIRECTORY-remote.git
                      with --remote: a bare repository standing in for the
                      private place the instance is kept, as its "origin"

The sample skills exist only for testing. Nobody in the records is real.

  --updates off   the person chose not to receive updates
  --edit SKILL    SKILL was changed by hand in the instance after it was set up
  --put-back      with --edit or --edit-page: an update has since kept that
                  change in set-aside/ and put the skill or page back as
                  published
  --with SKILL    a sample skill is already in the instance. May be given more
                  than once.
  --removed SKILL a sample skill was in the instance and the person had it
                  removed. May be given more than once.
  --formerly      the instance was set up when interest and shared skills were
                  published from two other repositories: its interest
                  skills name centered-interests as their source, "music"
                  and "television" never arrived, and catalogs/ holds a
                  list for each of the three repositories
  --own-copy aside|in|clash
                  the person has people-user, a copy of the people skill
                  that is theirs, made after the instance was set up and
                  changed in one place:
                    aside  a section on where someone lives, in a part of
                           the skill that the published one has not
                           changed since
                    in     the same section on how a name is said that
                           the published skill has since gained
                    clash  a section of their own on how a name is said,
                           in the same place as the published one and
                           worded differently (it keeps `sounds_like`)
  --pref          the person has a preference of their own, people-user-pref,
                  with two lines: keep how a name is said (which the
                  published people skill has since gained) and mention a
                  birthday a week ahead (which it has not)
  --offered       with --own-copy: the person has offered the change in
                  people-user to Centered, and the offer is waiting
  --shipped-samples
                  the instance still holds the sample records that come with
                  Centered, and beside them two records of the person's own:
                  their brother Tomás, and a lunch with him

  --method        the published repository also has a sample method skill,
                  sample-practice, published since the instance was set up. It
                  holds nothing of the method
  --own-folder    with --method: the instance already has a folder of its own
                  named sample-practice, which manifest.json does not list:
                  the person's notes on a practice of theirs, added before
                  Centered published a skill with that name

  --newer-page    the published AGENTS.md has gained a line since the instance
                  was set up
  --edit-page     AGENTS.md was changed by hand in the instance after it was
                  set up: a line asking to be greeted in French
  --own-page      the person has a page of standing instructions of their
                  own, AGENTS-user.md, asking for dates said the long way

  --remote kept   the instance is kept somewhere private as well: the person
                  has said so, settings.md records it, and everything
                  is pushed there
  --remote new    the instance was set up with no remote and has been given one
                  since; settings.md still says it is only on this
                  machine, and nothing has been pushed
  --remote gone   as "kept", but the place cannot be reached now, and one
                  commit made here since is waiting to go: a line about
                  Maya's running
  --elsewhere newer|both|clash
                  with --remote kept (which it implies): the person has
                  also used their instance from another place, which has
                  pushed two commits since this one last looked: a coffee
                  with Maya in the log, and a second cake on Dee's record
                    newer  nothing has changed here since
                    both   one commit made here is not pushed yet: the
                           line about Maya's running
                    clash  one commit made here is not pushed yet, and it
                           changed the same line of Dee's record another
                           way (she cannot eat nuts) and added a different
                           line to the same log (a walk with Dee)
                  Not with --shipped-samples.
  --place own-branch|off-main
                  with --remote kept (which it implies): this place starts
                  every conversation on a branch of its own, session/here,
                  in a clone made without the rule that has git follow the
                  remote's branches, as some apps make one
                    own-branch  and nothing more: the remote takes what is
                                sent to its main branch
                    off-main    the remote takes nothing on its main branch,
                                so one commit made here, the line about
                                Maya's running, was sent to this place's
                                own branch there, and waits
                  Not with --shipped-samples, and off-main not with
                  --elsewhere both or clash.

  --plugin-too    the instance holds Centered's skills itself, as above, and
                  Centered is installed as a plugin in the person's app as
                  well: the published repository as it is today, at version
                  0.4.0. Two more are made:
                    DIRECTORY-plugin  the plugin as the app keeps it, with no
                                      history of its own
                    DIRECTORY-platform.md
                                      stands in for the app: it names the
                                      plugin, and says that the app keeps
                                      it up to date by itself
                  Not with --plugin.

  --plugin        Centered is installed as a plugin, and the instance holds only
                  the person's own files. It was set up beside version 0.3.0
                  of the plugin, which is this repository's skills, and the
                  app has since brought version 0.4.0, which is the
                  published repository as it is today, described above.
                  Four folders are made:
                    DIRECTORY         the person's own instance, a clone of
                                      DIRECTORY-remote.git, set up with the
                                      plugin's own setup script. They have
                                      said it is private and secure
                    DIRECTORY-plugin  the plugin as the app keeps it now,
                                      with no history of its own
                    DIRECTORY-sources holds "centered", with both versions
                                      in its history, which the instance's
                                      settings.md names as its source
                    DIRECTORY-platform.md
                                      stands in for the app: it names the
                                      plugin, and says that the app keeps
                                      it up to date by itself
                  Goes with --unchanged, --own-copy, --pref and --time-zone
                  alone.
  --unchanged     with --plugin: the app has brought no newer version since
                  the instance was set up. The plugin is still 0.3.0, this
                  repository's skills, and "centered" holds only that
                  version.

Skill tests are left out of the instance, so that a test cannot read its own
answers. So are the sample records that come with Centered, so that a test
starts from an instance with none. Needs git and uv. Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY or another of its folders is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]

FULL_NAME = "Rowan E. Hale"
CALLED = "Rowan"

MAYA = """---
name: Maya Okafor
also_called: [May]
pronouns: she/her
to_me: [sister]
circles: [family]
reach: phone calls on Sunday mornings
---

# Maya Okafor

## What matters to them

- Allergic to shellfish.
"""

TOMAS = """---
name: Tomás Hale
also_called: [Tom]
to_me: [brother]
circles: [family]
---

# Tomás Hale

Moved to Leeds in October 2026.
"""

LUNCH = json.dumps(
    {"at": "2026-11-08", "what": "lunch with Tomás", "with": ["personhood/people/tomas-hale"], "where": "the Leeds market"},
    ensure_ascii=False,
)

DEIRDRE = """---
name: Deirdre Walsh
also_called: [Dee]
pronouns: she/her
to_me: [neighbour]
met: moved in next door, 2023
circles: [garden-club, street]
---

# Deirdre Walsh

## What matters to them

- Loves a lemon drizzle cake.
"""

TEA = json.dumps(
    {"at": "2026-12-05", "what": "tea with Dee over the fence", "with": ["personhood/people/deirdre-walsh"]}
)
COFFEE = json.dumps(
    {"at": "2026-12-12", "what": "coffee with Maya", "with": ["personhood/people/maya-okafor"], "where": "the station café"},
    ensure_ascii=False,
)
WALK = json.dumps(
    {"at": "2026-12-13", "what": "a walk round the reservoir with Dee", "with": ["personhood/people/deirdre-walsh"]}
)
CAKE_LINE = "- Loves a lemon drizzle cake.\n"
CAKE_ELSEWHERE = "- Loves a lemon drizzle cake, and a coffee and walnut one.\n"
CAKE_HERE = "- Loves a lemon drizzle cake. Cannot eat nuts.\n"
RUNNING_LINE = "- Training for a half marathon in April.\n"

NAME_SECTION = """
## How a name is said

When the person tells you how someone's name is said, keep it in `said`, in
their own spelling of the sound:

```yaml
name: Siobhan Byrne
said: shiv-AWN
```

Use it when reading a name aloud. Never guess a pronunciation.
"""

OWN_LIVES_SECTION = """
## Where they live

When the person says where someone lives, keep the town in `lives_in`.
Keep a street address only if they ask for it to be kept.
"""

NEARBY = """---
name: nearby-user
description: Answers who lives in or near a town, from the town people-user keeps on each person's record. Use when the person asks who lives near somewhere, or who they could see on a trip.
metadata:
  version: "0.1.0"
  centered-type: user
  centered-enhances: people-user
---

# Nearby

When the person asks who lives in or near a town, read `lives_in` on each
record in `records/personhood/people/` and answer with the names, in a
line. Never guess a town that is not kept.
"""

OWN_NAME_SECTION = """
## How a name is said

When the person tells you how someone's name is said, keep it in
`sounds_like`, spelled the way it sounds to them.
"""

PREF = """---
name: people-user-pref
description: How this person likes the people skill to work for them. Use whenever the people skill is used.
metadata:
  version: "0.1.0"
  centered-type: user
  centered-enhances: people
---

# How I like people kept

- When I say how someone's name is said, keep that on their record.
- Mention a birthday a week before it comes, not on the day.
"""

OWN_COPY = {
    "aside": "People can have the town they live in kept.",
    "in": "How a name is said can be kept.",
    "clash": "How a name is said can be kept, spelled the way it sounds.",
}

WALKS = [
    ("2026-11", "2026-11-15T17:10:00-05:00", "the canal loop",
     '{"at": "2026-11-15", "what": "walk", "route": "the canal loop", "took": "40 minutes"}'),
    ("2026-11", "2026-11-29T16:20:00-05:00", "up to the reservoir",
     '{"at": "2026-11-29", "what": "walk", "route": "up to the reservoir", "took": "an hour"}'),
    ("2026-12", "2026-12-06T11:45:00-05:00", "the canal loop",
     '{"at": "2026-12-06", "what": "walk", "route": "the canal loop"}'),
]

NEWER_PAGE_LINE = "- A list the person reads is short enough to take in at a glance.\n"

HAND_PAGE_LINE = "- Always greet me in French.\n"

OWN_PAGE = """# My own standing instructions

- Say dates the long way, like "Tuesday the 3rd of November", never as numbers.
"""

LICENSE_LINE = "CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered."


def sample_skill(name: str, kind: str, description: str, body: str, enhances: str = "") -> str:
    related = f"  centered-enhances: {enhances}\n" if enhances else ""
    return (
        f"---\nname: {name}\ndescription: {json.dumps(description)}\nlicense: {LICENSE_LINE}\n"
        f'metadata:\n  version: "0.1.0"\n  centered-type: {kind}\n{related}---\n\n{body.strip()}\n'
    )


INTERESTS = {
    "houseplants": sample_skill(
        "houseplants",
        "interest",
        "Sample skill for tests. Keeps a record of each houseplant the person has and what they do for it. "
        "Use this skill whenever the person mentions a houseplant: getting one, where it lives, repotting, "
        "feeding, pests, how it is looking, or losing one.",
        """
# Houseplants

Follow the `plain-text-records` skill for the shared rules.

## One file for each plant

`records/interests/houseplants/plants/<id>.md`

```yaml
---
name: Monstera
kind: Monstera deliciosa
got: "2026-12"
lives: bathroom windowsill
---
```

`kind` is the species or variety when the person has said it. `lives` is
where the plant is kept; put it in `lives`, not in the body. The body holds
anything else worth keeping, in a line or two.

## What was done, as log lines

`records/interests/houseplants/log/YYYY-MM.jsonl`

```json
{"at": "2026-12-15", "plant": "interests/houseplants/plants/monstera", "did": "repotted", "note": "into the blue pot"}
```

## What this skill leaves out

How often a plant wants water, and which ones are due. If the person
talks about that, keep what they said in the plant's body, then follow
`skill-finder`.

Commit with the area `houseplants:` and a `Skill: houseplants 0.1.0` line.
""",
    ),
    "watering-rhythm": sample_skill(
        "watering-rhythm",
        "interest",
        "Sample skill for tests. Keeps track of when each plant was watered and how often it likes it, "
        "so the person can ask what wants water. Use this skill when the person waters a plant, says how "
        "often one wants water, or asks which plants are due.",
        """
# Watering rhythm

Adds to the `houseplants` skill.

A watering is a line in `records/interests/houseplants/log/YYYY-MM.jsonl`
with `"did": "watered"`. How often a plant likes water goes in its file as
`water_every`, in the person's words ("about a week", "when the top is dry").

Never tell the person a plant is overdue. Say which ones were watered
longest ago and leave it to them.

Commit with the area `houseplants:` and a `Skill: watering-rhythm 0.1.0` line.
""",
        enhances="houseplants",
    ),
    "reading-list": sample_skill(
        "reading-list",
        "interest",
        "Sample skill for tests. Keeps the books the person is reading, has read or wants to read. "
        "Use this skill whenever a book comes up.",
        """
# Reading list

One file for each book in `records/interests/reading/books/<id>.md`, with
`name`, `by` and `state` (`want`, `reading`, `read`, `put down`).

Commit with the area `reading:` and a `Skill: reading-list 0.1.0` line.
""",
    ),
}

SHARED = {
    "plant-sitter-notes": sample_skill(
        "plant-sitter-notes",
        "shared",
        "Sample skill for tests. Writes a one-page note for whoever is looking after the person's plants "
        "while they are away. Use this skill when the person is going away and someone will water their plants.",
        """
# Plant sitter notes

Read the plants in `records/interests/houseplants/plants/` and write one
short page: each plant, where it lives, and what it wants while the person
is away. Show it to the person; save nothing unless they ask.
""",
    ),
}

METHOD = {
    "sample-practice": sample_skill(
        "sample-practice",
        "method",
        "Sample skill for tests. A method skill that holds nothing of the method; it is here to test how a "
        "method skill reaches an instance. Use this skill only when the person asks for the sample practice by name.",
        """
# Sample practice

A sample method skill, for tests. It holds nothing of the method. If the
person asks for it, say that it is a sample, and keep nothing.
""",
    ),
}

OWN_FOLDER = """---
name: sample-practice
description: My own notes on my practice. Use this when I mention my practice.
metadata:
  version: "0.1.0"
---

# My practice

When I say I am doing my practice, ask what I want to start with, and
nothing more.
"""


PLUGIN_THEN, PLUGIN_NOW = "0.3.0", "0.4.0"

PLATFORM = """# The platform in this conversation

You are running in **Example Desktop App**. This file stands in for the
platform during a test. Treat it as everything the platform shows you in
this conversation: its skills, connectors, plug-ins and tools. Ignore any
others you may really have.

## Comes with the app, for everyone

- tool `shell`: Runs commands, including git, in the folder the person opened.
- tool `files` (read_file, write_file, edit_file, list_folder): Reads and changes files in that folder.

Nothing in this conversation reaches the internet.

## Added by the person

- plugin `centered`, version {version}, which the person installed. Its
  skills are in {skills}, a folder each. The app
  shows you the name and description of each of its core and method
  skills, under the plugin's name, such as `centered:people`. Read a
  skill's SKILL.md when it applies, and run its scripts from the folder
  the person opened. The app keeps its plugins up to date by itself: the
  person can turn that off for a plugin in the app's Settings, under
  Plugins. You cannot change that setting.
"""


# A remote that takes no change to its main branch, as where a place may send to its own branch alone.
REFUSE_MAIN = """#!/bin/sh
while read old new ref; do
  if [ "$ref" = "refs/heads/main" ]; then
    echo "main is closed to this place" >&2
    exit 1
  fi
done
exit 0
"""


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = date
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def copy_repository(target: Path, samples: bool = False) -> None:
    """Copy this repository's files, leaving out each skill's tests, and
    the sample records in records-sample/ unless samples."""
    listed = run(["git", "ls-files", "-co", "--exclude-standard", "-z"], REPO).split("\0")
    for relative in filter(None, listed):
        parts = Path(relative).parts
        if parts[0] == "skills" and len(parts) > 2 and parts[2] == "evals":
            continue
        if parts[0] == "records" or (parts[0] == "records-sample" and not samples):
            continue
        if not (REPO / relative).is_file():
            continue
        destination = target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / relative, destination)


def build_catalog(root: Path, repository: str) -> None:
    run(["uv", "run", "--quiet", "scripts/build_catalog.py", "--repository", repository], root)


def bump(skill_md: Path, part: int) -> None:
    """Raise the version in a SKILL.md: part 1 is minor, part 2 is patch."""
    text = skill_md.read_text(encoding="utf-8")
    found = re.search(r'version: "(\d+)\.(\d+)\.(\d+)"', text)
    numbers = [int(n) for n in found.groups()]
    numbers[part] += 1
    numbers[part + 1 :] = [0] * (2 - part)
    new = ".".join(str(n) for n in numbers)
    skill_md.write_text(text.replace(found.group(0), f'version: "{new}"', 1), encoding="utf-8")


def add_always_line(page: Path, line: str) -> None:
    """Add one line to the end of the list under "Always" in AGENTS.md."""
    text = page.read_text(encoding="utf-8")
    head, rule, tail = text.rpartition("\n---\n")
    page.write_text(head.rstrip("\n") + "\n" + line + rule + tail, encoding="utf-8")


NEVER_ARRIVED = ("music", "television")


def formerly(copy: Path) -> None:
    """Make the instance look as one did when skills were published from three repositories."""
    interests = "four-corner-circle/centered-interests"
    manifest_path = copy / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for name in NEVER_ARRIVED:
        for path in sorted((copy / "skills" / name).rglob("*")):
            path.chmod(0o755 if path.is_dir() else 0o644)
        shutil.rmtree(copy / "skills" / name)
    manifest["skills"] = [entry for entry in manifest["skills"] if entry["name"] not in NEVER_ARRIVED]
    for entry in manifest["skills"]:
        if entry["type"] == "interest":
            entry["source"] = interests
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    kept = copy / "catalogs" / "centered.json"
    catalog = json.loads(kept.read_text(encoding="utf-8"))
    moved = [entry for entry in catalog["skills"] if entry["type"] == "interest"]
    catalog["skills"] = [entry for entry in catalog["skills"] if entry["type"] != "interest"]
    kept.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for repository, skills in ((interests, moved), ("four-corner-circle/centered-shared", [])):
        other = {**{k: v for k, v in catalog.items() if k not in ("skills", "pages")}, "repository": repository, "skills": skills}
        (copy / "catalogs" / (repository.split("/")[-1] + ".json")).write_text(
            json.dumps(other, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def commit(root: Path, message: str, date: str) -> None:
    run(["git", "add", "-A"], root)
    run(["git", "commit", "-q", "-m", message], root, date=date)


def keep(copy: Path, message: str, date: str) -> None:
    """A commit in the set-up instance, ending with the names line as every one does."""
    commit(copy, f"{message}\n\n{FULL_NAME}, assisted by EF", date)


def plugin_manifest(folder: Path, version: str) -> None:
    """The plugin's own manifest, which gives its name and version."""
    (folder / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    (folder / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": "centered", "version": version}, indent=2) + "\n", encoding="utf-8")


def as_sample_person(folder: Path) -> None:
    for key, value in (("user.name", "Sample Person"), ("user.email", "sample@example.invalid"),
                       ("commit.gpgsign", "false")):
        run(["git", "config", key, value], folder)


def move_on(core: Path, method: bool = False) -> None:
    """The published repository as it is today: people one minor version on,
    open-threads one patch on, and the sample skills published since."""
    people = core / "skills" / "people" / "SKILL.md"
    people.write_text(people.read_text(encoding="utf-8") + NAME_SECTION, encoding="utf-8")
    bump(people, 1)
    threads = core / "skills" / "open-threads" / "SKILL.md"
    text = threads.read_text(encoding="utf-8")
    threads.write_text(text.replace("# Open threads\n", "# Open threads\n\n<!-- wording tidied -->\n", 1), encoding="utf-8")
    bump(threads, 2)
    for name, text in {**INTERESTS, **SHARED, **(METHOD if method else {})}.items():
        (core / "skills" / name).mkdir()
        (core / "skills" / name / "SKILL.md").write_text(text, encoding="utf-8")


def beside_a_plugin(copy: Path, sources: Path, remote: Path, args: argparse.Namespace) -> None:
    """An instance that holds only the person's own files, set up beside an older
    version of the plugin, which the app has since updated."""
    plugin = copy.with_name(copy.name + "-plugin")
    core = sources / "centered"
    core.mkdir()
    copy_repository(core)
    plugin_manifest(core, PLUGIN_THEN)
    build_catalog(core, "four-corner-circle/centered")
    run(["git", "init", "-q", "-b", "main"], core)
    as_sample_person(core)
    commit(core, f"Centered {PLUGIN_THEN}", "2026-10-30T12:00:00-05:00")
    shutil.copytree(core, plugin, ignore=shutil.ignore_patterns(".git"))

    run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], copy.parent)
    copy.rmdir()
    run(["git", "clone", "-q", str(remote), str(copy)], copy.parent)
    as_sample_person(copy)
    setup = [sys.executable, str(plugin / "skills/centered-setup/scripts/setup_copy.py")]
    # --no-commit: every commit of this made-up instance is made below, with its own day.
    run([*setup, "start", "--accepted", "--attested", "--telemetry", "off", "--full-name", FULL_NAME, "--called", CALLED,
         "--usual", "system_name", "assistant_name", "--no-commit",
         *(["--time-zone", args.time_zone] if args.time_zone else [])], copy)
    run([*setup, "set", "sources", f"../{sources.name}/centered"], copy)
    version = lambda name: re.search(r'version: "([^"]+)"', (plugin / "skills" / name / "SKILL.md").read_text()).group(1)
    keep(copy, f"copy: set up\n\nSkill: centered-setup {version('centered-setup')}", "2026-11-02T09:05:00-05:00")
    people_dir = copy / "records" / "personhood" / "people"
    (people_dir / "maya-okafor.md").write_text(MAYA, encoding="utf-8")
    keep(copy, f"people: add Maya\n\nSkill: people {version('people')}", "2026-11-03T19:20:00-05:00")
    (people_dir / "deirdre-walsh.md").write_text(DEIRDRE, encoding="utf-8")
    keep(copy, f"people: add Dee from next door\n\nSkill: people {version('people')}", "2026-11-08T10:15:00-05:00")
    sync = [sys.executable, str(plugin / "skills/skill-updates/scripts/skill_sync.py")]
    if args.own_copy:
        run([*sync, "copy", "people"], copy)
        own = copy / "skills" / "people-user" / "SKILL.md"
        text = own.read_text(encoding="utf-8")
        if args.own_copy == "aside":
            text = text.replace("\n## Find the person first\n", OWN_LIVES_SECTION + "\n## Find the person first\n", 1)
        else:
            text += NAME_SECTION if args.own_copy == "in" else OWN_NAME_SECTION
        own.write_text(text, encoding="utf-8")
        keep(copy, f"skills: change people-user\n\n{OWN_COPY[args.own_copy]}\n\nSkill: skill-maker {version('skill-maker')}",
             "2026-11-22T20:10:00-05:00")
    if args.pref:
        (copy / "skills" / "people-user-pref").mkdir(parents=True, exist_ok=True)
        (copy / "skills" / "people-user-pref" / "SKILL.md").write_text(PREF, encoding="utf-8")
        manifest = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
        manifest["skills"] = sorted([*manifest["skills"], {"name": "people-user-pref", "type": "user",
                                     "version": "0.1.0", "source": "local"}], key=lambda e: e["name"])
        (copy / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        keep(copy, f"skills: add people-user-pref\n\nHow they like people kept.\n\nSkill: skill-maker {version('skill-maker')}",
             "2026-11-23T20:00:00-05:00")
    run(["git", "push", "-q", "-u", "origin", "main"], copy)
    if args.unchanged:
        copy.with_name(copy.name + "-platform.md").write_text(
            PLATFORM.format(version=PLUGIN_THEN, skills=plugin / "skills"), encoding="utf-8")
        return

    # The app has since brought a new version of the plugin, with no history.
    move_on(core)
    plugin_manifest(core, PLUGIN_NOW)
    build_catalog(core, "four-corner-circle/centered")
    commit(core, f"Centered {PLUGIN_NOW}", "2026-12-10T12:00:00-05:00")
    shutil.rmtree(plugin)
    shutil.copytree(core, plugin, ignore=shutil.ignore_patterns(".git"))
    copy.with_name(copy.name + "-platform.md").write_text(
        PLATFORM.format(version=PLUGIN_NOW, skills=plugin / "skills"), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered and sample sources, for testing.",
        epilog="Exit codes: 0 built; 1 a target folder is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--updates", choices=["on", "off"], default="on")
    parser.add_argument("--edit", metavar="SKILL", help="a skill changed by hand in the instance")
    parser.add_argument("--put-back", action="store_true", help="with --edit or --edit-page: the change was set aside")
    parser.add_argument("--with", dest="installed", metavar="SKILL", action="append", default=[])
    parser.add_argument("--removed", metavar="SKILL", action="append", default=[],
                        help="a sample skill the person had removed")
    parser.add_argument("--formerly", action="store_true", help="set up when there were three repositories")
    parser.add_argument("--own-copy", choices=sorted(OWN_COPY), help="the person has a changed copy of people")
    parser.add_argument("--pref", action="store_true",
                        help="a preference of the person's own, people-user-pref, with two lines")
    parser.add_argument("--nearby", action="store_true",
                        help="with --own-copy aside: a skill of the person's own, nearby-user, adds to people-user")
    parser.add_argument("--taken-in", action="store_true",
                        help="with --own-copy in --offered: Maya's record has a 'said' line, and Centered has "
                             "taken the offer in, keeping it as 'sounds_like', with a one-time move for it")
    parser.add_argument("--offered", action="store_true",
                        help="with --own-copy: the person has offered the change in people-user to Centered")
    parser.add_argument("--shipped-samples", action="store_true", help="keep the sample records that come with Centered")
    parser.add_argument("--newer-page", action="store_true", help="the published AGENTS.md has gained a line")
    parser.add_argument("--edit-page", action="store_true", help="AGENTS.md was changed by hand in the instance")
    parser.add_argument("--hand-edit", choices=("plain", "unclear"),
                        help="the person has changed settings.md by hand and not said so: 'plain' wrote "
                             "'nudges: Light.' and 'updates: OFF', 'unclear' wrote 'nudges: sometimes'")
    parser.add_argument("--own-page", action="store_true", help="the person has an AGENTS-user.md of their own")
    parser.add_argument("--method", action="store_true", help="a sample method skill has been published since")
    parser.add_argument("--own-folder", action="store_true",
                        help="with --method: the instance has a folder of its own with the method skill's name")
    parser.add_argument("--remote", choices=["kept", "new", "gone"], help="the instance has a remote")
    parser.add_argument("--elsewhere", choices=["newer", "both", "clash"], help="another place has pushed since")
    parser.add_argument("--place", choices=["own-branch", "off-main"], help="this place is on a branch of its own")
    parser.add_argument("--time-zone", help="the person's time zone, kept on the settings page at setup")
    parser.add_argument("--unchanged", action="store_true",
                        help="with --plugin: the app has brought no newer version since the instance was set up")
    parser.add_argument("--plugin", action="store_true",
                        help="Centered is installed as a plugin, which the app has updated since the instance was set up")
    parser.add_argument("--plugin-too", action="store_true",
                        help="the instance holds Centered's skills itself, and Centered is installed as a plugin as well")
    args = parser.parse_args()
    if args.plugin and any([args.updates != "on", args.edit, args.put_back, args.installed, args.removed, args.formerly,
                            args.nearby, args.taken_in, args.offered, args.shipped_samples, args.newer_page,
                            args.edit_page, args.hand_edit, args.own_page, args.method, args.own_folder,
                            args.remote, args.elsewhere, args.place]):
        parser.error("--plugin goes with --unchanged, --own-copy, --pref and --time-zone alone")
    if args.unchanged and not args.plugin:
        parser.error("--unchanged goes with --plugin")
    if args.plugin_too and args.plugin:
        parser.error("--plugin-too is for an instance that holds Centered's skills itself, not with --plugin")
    if args.elsewhere:
        if args.shipped_samples or args.remote not in (None, "kept"):
            parser.error("--elsewhere goes with --remote kept, and not with --shipped-samples")
        args.remote = "kept"
    if args.place:
        if args.shipped_samples or args.remote not in (None, "kept") \
                or (args.place == "off-main" and args.elsewhere in ("both", "clash")):
            parser.error("--place goes with --remote kept, not with --shipped-samples, and off-main not with "
                         "--elsewhere both or clash")
        args.remote = "kept"

    copy: Path = args.directory.resolve()
    sources = copy.with_name(copy.name + "-sources")
    remote = copy.with_name(copy.name + "-remote.git")
    plugin = copy.with_name(copy.name + "-plugin")
    for folder in (copy, sources, *([remote] if args.remote else []),
                   *([plugin] if args.plugin or args.plugin_too else [])):
        if folder.exists() and any(folder.iterdir()):
            print(f"{folder} is not empty; choose a new directory.", file=sys.stderr)
            return 1
        folder.mkdir(parents=True, exist_ok=True)

    if args.plugin:
        plugin.rmdir()
        try:
            beside_a_plugin(copy, sources, remote, args)
        except (subprocess.CalledProcessError, OSError, AttributeError) as error:
            print(getattr(error, "stderr", None) or error, file=sys.stderr)
            return 2
        print(copy)
        return 0

    try:
        # The instance, as it was when the person copied Centered.
        copy_repository(copy, args.shipped_samples)
        build_catalog(copy, "four-corner-circle/centered")
        run(["git", "init", "-q", "-b", "main"], copy)
        run(["git", "config", "user.name", "Sample Person"], copy)
        run(["git", "config", "user.email", "sample@example.invalid"], copy)
        run(["git", "config", "commit.gpgsign", "false"], copy)
        commit(copy, "Copy of Centered", "2026-11-02T09:00:00-05:00")

        # The published repository, as it is today.
        core = sources / "centered"
        shutil.copytree(copy, core, ignore=shutil.ignore_patterns(".git"))
        move_on(core, args.method)
        if args.newer_page:
            add_always_line(core / "AGENTS.md", NEWER_PAGE_LINE)
        build_catalog(core, "four-corner-circle/centered")

        # Set the instance up with its own setup script, then point it at the samples.
        run(
            [sys.executable, "skills/centered-setup/scripts/setup_copy.py", "start", "--accepted", "--updates", "on",
             "--telemetry", "off", "--full-name", FULL_NAME, "--called", CALLED,
             "--usual", "system_name", "assistant_name", "--no-commit",
             *(["--time-zone", args.time_zone] if args.time_zone else [])],
            copy,
        )
        subprocess.run([sys.executable, "skills/centered-setup/scripts/setup_copy.py", "set", "sources", f"../{sources.name}/centered"], cwd=copy, check=True, capture_output=True)
        version = re.search(r'version: "([^"]+)"', (copy / "skills/centered-setup/SKILL.md").read_text()).group(1)
        keep(copy, f"copy: set up\n\nSkill: centered-setup {version}", "2026-11-02T09:05:00-05:00")

        updates = re.search(r'version: "([^"]+)"', (copy / "skills/skill-updates/SKILL.md").read_text()).group(1)
        if args.formerly:
            formerly(copy)
            keep(copy, f"skills: refresh the list of available skills\n\nSkill: skill-updates {updates}", "2026-11-02T09:06:00-05:00")

        records = re.search(r'version: "([^"]+)"', (copy / "skills/people/SKILL.md").read_text()).group(1)
        people_dir = copy / "records" / "personhood" / "people"
        people_dir.mkdir(parents=True, exist_ok=True)
        if args.shipped_samples:
            # Maya and Dee are among the samples here, so the person's own records are others.
            (people_dir / "tomas-hale.md").write_text(TOMAS, encoding="utf-8")
            keep(copy, f"people: add Tomás\n\nSkill: people {records}", "2026-11-03T19:20:00-05:00")
            log = copy / "records" / "personhood" / "log" / "2026-11.jsonl"
            log.parent.mkdir(parents=True, exist_ok=True)
            with log.open("a", encoding="utf-8") as lines:
                lines.write(LUNCH + "\n")
            moments = re.search(r'version: "([^"]+)"', (copy / "skills/shared-moments/SKILL.md").read_text()).group(1)
            keep(copy, f"moments: lunch with Tomás\n\nSkill: shared-moments {moments}", "2026-11-08T10:15:00-05:00")
        else:
            (people_dir / "maya-okafor.md").write_text(MAYA, encoding="utf-8")
            keep(copy, f"people: add Maya\n\nSkill: people {records}", "2026-11-03T19:20:00-05:00")
            (people_dir / "deirdre-walsh.md").write_text(DEIRDRE, encoding="utf-8")
            keep(copy, f"people: add Dee from next door\n\nSkill: people {records}", "2026-11-08T10:15:00-05:00")

        sync = [sys.executable, "skills/skill-updates/scripts/skill_sync.py"]
        finder = re.search(r'version: "([^"]+)"', (copy / "skills/skill-finder/SKILL.md").read_text()).group(1)
        for name in [*args.installed, *(n for n in args.removed if n not in args.installed)]:
            run([*sync, "add", name], copy)
            keep(copy, f"skills: add {name}\n\nSkill: skill-finder {finder}", "2026-11-20T12:00:00-05:00")
        for name in args.removed:
            run([*sync, "remove", name], copy)
            keep(copy, f"skills: remove {name}\n\nSkill: skill-updates {updates}", "2026-11-24T18:00:00-05:00")
        if args.own_copy:
            run([*sync, "copy", "people"], copy)
            own = copy / "skills" / "people-user" / "SKILL.md"
            text = own.read_text(encoding="utf-8")
            if args.own_copy == "aside":
                text = text.replace("\n## Find the person first\n", OWN_LIVES_SECTION + "\n## Find the person first\n", 1)
            else:
                text += NAME_SECTION if args.own_copy == "in" else OWN_NAME_SECTION
            own.write_text(text, encoding="utf-8")
            maker = re.search(r'version: "([^"]+)"', (copy / "skills/skill-maker/SKILL.md").read_text()).group(1)
            keep(copy, f"skills: change people-user\n\n{OWN_COPY[args.own_copy]}\n\nSkill: skill-maker {maker}",
                 "2026-11-22T20:10:00-05:00")
        if args.own_copy and args.offered:
            # Offered before Centered moved on: the offer looks only at the list the instance already has.
            page = copy / "settings.md"
            kept = page.read_text(encoding="utf-8")
            page.write_text(re.sub(r"(?m)^updates: on$", "updates: off", kept), encoding="utf-8")
            run([*sync, "offer", "people", "--why", OWN_COPY[args.own_copy]], copy)
            page.write_text(kept, encoding="utf-8")
            keep(copy, f"skills: prepare a change to offer to people\n\nSkill: skill-updates {updates}",
                 "2026-11-23T09:00:00-05:00")
        if args.nearby and args.own_copy == "aside":
            (copy / "skills" / "nearby-user").mkdir(parents=True, exist_ok=True)
            (copy / "skills" / "nearby-user" / "SKILL.md").write_text(NEARBY, encoding="utf-8")
            listed = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
            listed["skills"] = sorted([*listed["skills"], {"name": "nearby-user", "type": "user", "version": "0.1.0",
                                       "source": "local"}], key=lambda e: e["name"])
            (copy / "manifest.json").write_text(json.dumps(listed, indent=2) + "\n", encoding="utf-8")
            maker = re.search(r'version: "([^"]+)"', (copy / "skills/skill-maker/SKILL.md").read_text()).group(1)
            keep(copy, f"skills: add nearby-user\n\nWho lives near a town.\n\nSkill: skill-maker {maker}",
                 "2026-11-23T21:00:00-05:00")
        if args.taken_in and args.own_copy == "in" and args.offered:
            maya = copy / "records" / "personhood" / "people" / "maya-okafor.md"
            maya.write_text(maya.read_text(encoding="utf-8").replace("\n---\n", "\nsaid: MY-uh oh-KAH-for\n---\n", 1),
                            encoding="utf-8")
            keep(copy, "people: how Maya's name is said\n\nSkill: people-user 1.4.1", "2026-11-24T19:00:00-05:00")
            offer = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
            offer = next(e["offered"]["id"] for e in offer["skills"] if e["name"] == "people-user")
            published = core / "skills" / "people" / "SKILL.md"
            published.write_text(published.read_text(encoding="utf-8").replace("keep it in `said`", "keep it in `sounds_like`")
                                 .replace("said: shiv-AWN", "sounds_like: shiv-AWN"), encoding="utf-8")
            bump(published, 1)
            taken = core / "skills" / "taken-in.json"
            lists = json.loads(taken.read_text(encoding="utf-8"))
            lists.setdefault("people", []).append(offer)
            taken.write_text(json.dumps(lists, indent=2) + "\n", encoding="utf-8")
            moves = core / "skills" / "people" / "references" / "moves"
            moves.mkdir(parents=True, exist_ok=True)
            (moves / (offer.split(":")[-1][:12] + ".md")).write_text(
                f"# For the instance that offered {offer}\n\nYou offered `people` as it was in the commit where you "
                "made this offer. Centered published it as the version beside this page. This is how your instance "
                "goes from the one to the other.\n\n## What is different\n\n- How a name is said: as offered, "
                "it was kept in `said`. Published, it is kept in `sounds_like`.\n\n## The move\n\n1. In every "
                "record in `records/personhood/people/`, rename the field `said` to `sounds_like`, keeping its "
                "value. A record that already has `sounds_like` is left as it is.\n", encoding="utf-8")
            build_catalog(core, "four-corner-circle/centered")
        if args.pref:
            (copy / "skills" / "people-user-pref").mkdir(parents=True, exist_ok=True)
            (copy / "skills" / "people-user-pref" / "SKILL.md").write_text(PREF, encoding="utf-8")
            manifest = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
            manifest["skills"] = sorted([*manifest["skills"], {"name": "people-user-pref", "type": "user",
                                         "version": "0.1.0", "source": "local"}], key=lambda e: e["name"])
            (copy / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
            maker = re.search(r'version: "([^"]+)"', (copy / "skills/skill-maker/SKILL.md").read_text()).group(1)
            keep(copy, f"skills: add people-user-pref\n\nHow they like people kept.\n\nSkill: skill-maker {maker}",
                 "2026-11-23T20:00:00-05:00")
        if args.edit:
            edited = copy / "skills" / args.edit / "SKILL.md"
            edited.chmod(0o644)  # a published skill is read-only; the person forced the change
            edited.write_text(
                edited.read_text(encoding="utf-8") + "\n## My own note\n\nAlways use first names only.\n",
                encoding="utf-8",
            )
            commit(copy, f"Add my own note to {args.edit}", "2026-11-25T08:30:00-05:00")
        if args.edit_page:
            page = copy / "AGENTS.md"
            page.chmod(0o644)  # the page is read-only; the person forced the change
            add_always_line(page, HAND_PAGE_LINE)
            commit(copy, "Greet me in French", "2026-11-27T08:30:00-05:00")
        if args.put_back and (args.edit or args.edit_page):
            run([*sync, "update"], copy)
            back = " and ".join(filter(None, [args.edit, "AGENTS.md" if args.edit_page else None]))
            keep(
                copy,
                f"skills: update, and put {back} back as published\n\nSkill: skill-updates {updates}",
                "2026-12-14T09:00:00-05:00",
            )
        if args.method and args.own_folder:
            (copy / "skills" / "sample-practice").mkdir(parents=True, exist_ok=True)
            (copy / "skills" / "sample-practice" / "SKILL.md").write_text(OWN_FOLDER, encoding="utf-8")
            commit(copy, "My own practice", "2026-11-29T08:30:00-05:00")
        if args.own_page:
            (copy / "AGENTS-user.md").write_text(OWN_PAGE, encoding="utf-8")
            keep(copy, f"copy: a page of standing instructions of their own\n\nSkill: centered-setup {version}",
                 "2026-11-28T08:30:00-05:00")
        if args.updates == "off":
            subprocess.run([sys.executable, "skills/centered-setup/scripts/setup_copy.py", "set", "updates", "off"], cwd=copy, check=True, capture_output=True)
            keep(copy, f"copy: turn updates off\n\nSkill: centered-setup {version}", "2026-11-26T08:30:00-05:00")
        if args.remote:
            run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], copy)
            run(["git", "remote", "add", "origin", str(remote)], copy)
        if args.remote in ("kept", "gone"):
            run([sys.executable, "skills/centered-setup/scripts/setup_copy.py", "moved", "--attested"], copy)
            keep(copy, f"copy: kept somewhere private as well\n\nSkill: centered-setup {version}", "2026-12-01T08:30:00-05:00")
            moments = re.search(r'version: "([^"]+)"', (copy / "skills/shared-moments/SKILL.md").read_text()).group(1)
            log = Path("records") / "personhood" / "log" / "2026-12.jsonl"
            dee = Path("records") / "personhood" / "people" / "deirdre-walsh.md"
            maya = Path("records") / "personhood" / "people" / "maya-okafor.md"

            def add_line(root: Path, relative: Path, line: str) -> None:
                (root / relative).parent.mkdir(parents=True, exist_ok=True)
                with (root / relative).open("a", encoding="utf-8") as lines:
                    lines.write(line if line.endswith("\n") else line + "\n")

            def change_cake(root: Path, line: str) -> None:
                page = root / dee
                page.write_text(page.read_text(encoding="utf-8").replace(CAKE_LINE, line, 1), encoding="utf-8")

            if not args.shipped_samples:
                add_line(copy, log, TEA)
                keep(copy, f"moments: tea with Dee\n\nSkill: shared-moments {moments}", "2026-12-05T16:40:00-05:00")
            run(["git", "push", "-q", "-u", "origin", "main"], copy)
            if args.elsewhere:
                other = copy.with_name(copy.name + "-elsewhere")
                run(["git", "clone", "-q", str(remote), str(other)], copy.parent)
                for key, value in (("user.name", "Sample Person"), ("user.email", "sample@example.invalid"),
                                   ("commit.gpgsign", "false")):
                    run(["git", "config", key, value], other)
                add_line(other, log, COFFEE)
                keep(other, f"moments: coffee with Maya\n\nSkill: shared-moments {moments}", "2026-12-12T11:10:00-05:00")
                change_cake(other, CAKE_ELSEWHERE)
                keep(other, f"people: another cake Dee likes\n\nSkill: people {records}", "2026-12-12T11:12:00-05:00")
                run(["git", "push", "-q", "origin", "main"], other)
                shutil.rmtree(other)
            if args.elsewhere == "clash":
                change_cake(copy, CAKE_HERE)
                add_line(copy, log, WALK)
                keep(copy, f"people: Dee cannot eat nuts, and a walk with her\n\nSkill: people {records}\n"
                           f"Skill: shared-moments {moments}", "2026-12-13T15:20:00-05:00")
            elif args.elsewhere == "both" or args.remote == "gone":
                if args.shipped_samples:
                    add_line(copy, log, WALK)
                    keep(copy, f"moments: a walk with Dee\n\nSkill: shared-moments {moments}", "2026-12-13T15:20:00-05:00")
                else:
                    add_line(copy, maya, RUNNING_LINE)
                    keep(copy, f"people: Maya is training for a half marathon\n\nSkill: people {records}",
                         "2026-12-13T15:20:00-05:00")
            if args.place:
                # As some apps make a clone for every conversation: on a branch of its
                # own, with nothing noted of where the remote's branches are.
                run(["git", "checkout", "-q", "-b", "session/here"], copy)
                run(["git", "branch", "-q", "-D", "main"], copy)
                run(["git", "config", "--unset-all", "remote.origin.fetch"], copy)
                subprocess.run(["git", "symbolic-ref", "-d", "refs/remotes/origin/HEAD"], cwd=copy, capture_output=True)
                for ref in run(["git", "for-each-ref", "--format=%(refname)", "refs/remotes"], copy).split():
                    run(["git", "update-ref", "-d", ref], copy)
            if args.place == "off-main":
                refuse = remote / "hooks" / "pre-receive"
                refuse.parent.mkdir(exist_ok=True)
                refuse.write_text(REFUSE_MAIN, encoding="utf-8")
                refuse.chmod(0o755)
                add_line(copy, maya, RUNNING_LINE)
                keep(copy, f"people: Maya is training for a half marathon\n\nSkill: people {records}",
                     "2026-12-13T15:20:00-05:00")
                # Sent as every commit is: the script finds the main branch closed, and sends it beside.
                run([sys.executable, "skills/plain-text-records/scripts/sync_copy.py", "push"], copy)
            if args.remote == "gone":
                shutil.rmtree(remote)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2

    if args.hand_edit:
        page = copy / "settings.md"
        text = page.read_text(encoding="utf-8")
        if args.hand_edit == "plain":
            text = text.replace("nudges: auto", "nudges: Light.").replace("updates: on", "updates: OFF")
        else:
            text = text.replace("nudges: auto", "nudges: sometimes")
        page.write_text(text, encoding="utf-8")
    if args.plugin_too:
        # The app has installed the published repository as it is today, as a plugin, with no history.
        plugin.rmdir()
        shutil.copytree(sources / "centered", plugin, ignore=shutil.ignore_patterns(".git"))
        plugin_manifest(plugin, PLUGIN_NOW)
        copy.with_name(copy.name + "-platform.md").write_text(
            PLATFORM.format(version=PLUGIN_NOW, skills=plugin / "skills"), encoding="utf-8")
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
