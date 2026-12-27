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
"""Build a sample personal instance of Centered, with the plugin and the rest that stand around it.

    python3 sample_instance.py DIRECTORY [--unchanged [--quiet]] [--with SKILL] [--without SKILL] [--removed SKILL]
                           [--missed] [--own-copy aside|in|clash] [--nearby] [--offered] [--taken-in] [--pref]
                           [--method [--own-folder]] [--hand-edit plain|unclear] [--time-zone NAME]
                           [--remote new|gone] [--elsewhere newer|both|clash]
                           [--place own-branch|off-main] [--lost-manifest] [--started DAY]

Centered is installed as a plugin, and the instance holds only the person's own
files. It was set up beside version 0.3.0 of the plugin, which is this
repository's skills, and the person's app has since brought version 0.4.0.
Five things are made:

  DIRECTORY           the person's own repository, a clone of
                      DIRECTORY-remote.git. Their instance is the hidden folder
                      .centered in it, set up with the plugin's own setup
                      script: settings, a manifest and two invented people. It
                      belongs to an invented person, Rowan E. Hale, who is
                      called Rowan, and who has said it is private and secure;
                      the system and the agent keep their usual names
  DIRECTORY-remote.git
                      a bare repository standing in for the private place the
                      instance is kept, as its "origin". It has every commit
  DIRECTORY-plugin    the plugin as the app keeps it now, with no history of
                      its own. The person's repository names it in its own git
                      settings, as it does once a conversation has begun there
  DIRECTORY-sources   holds "centered", a stand-in for the published
                      repository, with both versions in its history, which the
                      instance's settings.md names as its source. Version 0.4.0
                      has the same skills, with "people" one minor version on
                      (it gains a section on how a name is said) and
                      "open-threads" one patch on, and four small sample skills
                      published since the instance was set up: three interest
                      skills (houseplants, watering-rhythm, reading-list) and
                      one shared skill (plant-sitter-notes), and with --method
                      a fifth, a method skill (sample-practice)
  DIRECTORY-platform.md
                      stands in for the app: it names the plugin, and says that
                      the app keeps it up to date by itself

The sample skills exist only for testing. Nobody in the records is real.

  --unchanged     the app has brought no newer version since the instance was set
                  up. The plugin is still 0.3.0, this repository's skills, and
                  "centered" holds only that version
  --quiet         with --unchanged: that was a hundred days ago, as manifest.json
                  notes it, and the person has not been told
  --with SKILL    the person uses SKILL, an interest or a shared skill, and it is on
                  their list. A sample skill is then in version 0.3.0 already.
                  May be given more than once
  --without SKILL SKILL is not published at all, for comparing what happens with it
                  and without it. May be given more than once
  --removed SKILL as --with, and the person has had SKILL removed since. May be
                  given more than once
  --missed        the person uses houseplants, and has a record of two plants. The app has
                  since brought version 2.0.0 of that skill. Two versions of it
                  came to keep a plant another way, 1.0.0 and 2.0.0, and each has
                  a page that says what to do about it. With --removed
                  houseplants the person had it removed once the plants were kept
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
  --nearby        with --own-copy aside: a skill of the person's own, nearby-user,
                  adds to people, and so to people-user in its place
  --offered       with --own-copy: the person has offered the change in
                  people-user to Centered, and the offer is waiting
  --taken-in      with --own-copy in --offered: Maya's record has a "said" line, and
                  Centered has taken the offer in, keeping it as "sounds_like",
                  with a one-time move for it
  --pref          the person has a preference of their own, people-user-pref,
                  with two lines: keep how a name is said (which the
                  published people skill has since gained) and mention a
                  birthday a week ahead (which it has not)
  --method        the published repository also has a sample method skill,
                  sample-practice, published since the instance was set up. It
                  holds nothing of the method
  --own-folder    with --method: the instance already has a folder of its own
                  named sample-practice, which manifest.json does not list:
                  the person's notes on a practice of theirs, added before
                  Centered published a skill with that name
  --hand-edit plain|unclear
                  the person has changed settings.md by hand and not said so:
                  "plain" wrote "nudges: Light." and "checkup: WEEKLY",
                  "unclear" wrote "nudges: sometimes"
  --time-zone NAME
                  the person's time zone, kept on the settings page at setup

  --remote new    the instance was taken off the place it was kept, and
                  settings.md says it is only on this machine. It has been
                  given another place since, DIRECTORY-remote.git, and
                  nothing has been sent there
  --remote gone   the place it is kept cannot be reached now, and one commit made
                  here since is waiting to go: a line about Maya's running
  --elsewhere newer|both|clash
                  the person has also used their instance from another
                  place, which has sent two commits since this one last
                  looked: a coffee with Maya in the log, and a second cake
                  on Dee's record
                    newer  nothing has changed here since
                    both   one commit made here has not been sent yet: the
                           line about Maya's running
                    clash  one commit made here has not been sent yet, and
                           it changed the same line of Dee's record another
                           way (she cannot eat nuts) and added a different
                           line to the same log (a walk with Dee)
  --place own-branch|off-main
                  this place starts every conversation on a branch of its
                  own, session/here, in a clone made without the rule that
                  has git follow the remote's branches, as some apps make one
                    own-branch  and nothing more: the remote takes what is
                                sent to its main branch
                    off-main    the remote takes nothing on its main branch,
                                so one commit made here, the line about
                                Maya's running, was sent to this place's
                                own branch there, and waits. Not with
                                --elsewhere both or clash

  --lost-manifest a later commit, made by hand to tidy up, took manifest.json away

  --started DAY   the instance was set up on DAY, and its records hold nobody yet
                  but the person: for another builder, which adds its own

With --remote gone, --elsewhere and --place, a tea with Dee is in the log as well.

Skill tests are left out of the plugin, so that a test cannot read its own
answers. So are the sample records that come with Centered. Needs git and uv.
Prints the path of the instance, DIRECTORY/.centered, on success: a test's
conversation begins in DIRECTORY.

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
import time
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
  centered-enhances: people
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

- plugin `centered`, version {version}, which the person installed. It is
  in the folder {plugin}.
  As this conversation began it said: read AGENTS.md in that folder
  before anything else, and follow it. The app shows you the name and
  description of each of the plugin's core and method skills, under the
  plugin's name, such as `centered:people`. Each skill is a folder in
  `skills/` there. The app keeps its plugins up to date by itself: the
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


def version(skill: str) -> str:
    """The version a skill had when the instance was set up: this repository's."""
    page = (REPO / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', page).group(1)


def copy_repository(target: Path) -> None:
    """Copy this repository's files, leaving out each skill's tests and the sample records."""
    listed = run(["git", "ls-files", "-co", "--exclude-standard", "-z"], REPO).split("\0")
    for relative in filter(None, listed):
        parts = Path(relative).parts
        if parts[0] == "skills" and len(parts) > 2 and parts[2] == "evals":
            continue
        if parts[0] in ("records", "records-sample") or not (REPO / relative).is_file():
            continue
        destination = target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / relative, destination)


def bump(skill_md: Path, part: int) -> None:
    """Raise the version in a SKILL.md: part 1 is minor, part 2 is patch."""
    text = skill_md.read_text(encoding="utf-8")
    found = re.search(r'version: "(\d+)\.(\d+)\.(\d+)"', text)
    numbers = [int(n) for n in found.groups()]
    numbers[part] += 1
    numbers[part + 1 :] = [0] * (2 - part)
    new = ".".join(str(n) for n in numbers)
    skill_md.write_text(text.replace(found.group(0), f'version: "{new}"', 1), encoding="utf-8")


def as_sample_person(folder: Path) -> None:
    for key, value in (("user.name", "Sample Person"), ("user.email", "sample@example.invalid"),
                       ("commit.gpgsign", "false")):
        run(["git", "config", key, value], folder)


def commit(root: Path, message: str, date: str) -> None:
    run(["git", "add", "-A"], root)
    run(["git", "commit", "-q", "-m", message], root, date=date)


def keep(copy: Path, message: str, date: str) -> None:
    """A commit in the instance, ending with the names line as every one does."""
    commit(copy, f"{message}\n\n{FULL_NAME}, assisted by EF", date)


def add_line(root: Path, relative: str, line: str) -> None:
    (root / relative).parent.mkdir(parents=True, exist_ok=True)
    with (root / relative).open("a", encoding="utf-8") as lines:
        lines.write(line if line.endswith("\n") else line + "\n")


def add_samples(core: Path, names) -> None:
    """Sample skills, published. One that is there already stays as it is."""
    for name, text in {**INTERESTS, **SHARED, **METHOD}.items():
        if name in names and not (core / "skills" / name).exists():
            (core / "skills" / name).mkdir()
            (core / "skills" / name / "SKILL.md").write_text(text, encoding="utf-8")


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
    add_samples(core, {**INTERESTS, **SHARED, **(METHOD if method else {})})


def take_in(core: Path, offer: str) -> None:
    """Centered has taken in the person's change to people, and keeps what it holds under another name."""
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


PLANTS = {
    "monstera": '---\nname: Monstera\nkind: Monstera deliciosa\ngot: "2026-11"\nlives: bathroom windowsill\n---\n',
    "spider-plant": "---\nname: Spider plant\nlives: kitchen shelf\n---\n\nA cutting from Maya's.\n",
}
# What each of the two versions that were missed asks of an instance already in use.
MISSED = {
    "1.0.0": """---
published: 2026-11-20
---

# `houseplants` 1.0.0

## What is different

Where a plant is kept was in `lives`. From this version on it is in `place`.

## The move

1. In every file in `records/interests/houseplants/plants/`, call the field
   `lives` `place`, and leave its value as it is.
""",
    "2.0.0": """---
published: 2026-12-08
---

# `houseplants` 2.0.0

## What is different

`place` held one place. From this version on it holds a list, the newest
place last, because a plant may stand somewhere else in summer.

## The move

1. In every file in `records/interests/houseplants/plants/` whose `place`
   is not a list, make it a list with that one place in it:
   `place: hall table` becomes `place: [hall table]`.
""",
}


def two_versions_on(core: Path) -> None:
    """The sample skill houseplants has been through two versions that keep a plant another way."""
    skill = core / "skills" / "houseplants"
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    for was, now in (('version: "0.1.0"', 'version: "2.0.0"'), ("Skill: houseplants 0.1.0", "Skill: houseplants 2.0.0"),
                     ("lives: bathroom windowsill", "place: [bathroom windowsill]"),
                     ("`lives` is\nwhere the plant is kept; put it in `lives`, not in the body.",
                      "`place` is\nwhere the plant is kept, the newest place last; put it there, not in the body.")):
        assert was in text, f"houseplants has no {was!r}"
        text = text.replace(was, now)
    (skill / "SKILL.md").write_text(text, encoding="utf-8")
    (skill / "references" / "moves").mkdir(parents=True)
    for number, page in MISSED.items():
        (skill / "references" / "moves" / f"{number}.md").write_text(page, encoding="utf-8")


def publish(core: Path, plugin: Path, number: str, date: str) -> None:
    """A version is published, and the app brings it as the plugin, with no history."""
    (core / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    (core / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": "centered", "version": number}, indent=2) + "\n", encoding="utf-8")
    run(["uv", "run", "--quiet", "scripts/build_catalog.py", "--repository", "four-corner-circle/centered"], core)
    commit(core, f"Centered {number}", date)
    shutil.rmtree(plugin, ignore_errors=True)
    shutil.copytree(core, plugin, ignore=shutil.ignore_patterns(".git"))


def build(top: Path, plugin: Path, core: Path, remote: Path, args: argparse.Namespace) -> Path:
    copy = top / ".centered"

    def script(skill: str, name: str, *words: str, cwd: Path = copy) -> None:
        run([sys.executable, str(plugin / "skills" / skill / "scripts" / name), *words], cwd)

    # The version the instance was set up beside.
    copy_repository(core)
    for name in args.without:
        shutil.rmtree(core / "skills" / name)
    add_samples(core, {*args.installed, *args.removed})
    run(["git", "init", "-q", "-b", "main"], core)
    as_sample_person(core)
    publish(core, plugin, PLUGIN_THEN, "2026-10-30T12:00:00-05:00")

    run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], top.parent)
    run(["git", "clone", "-q", str(remote), str(top)], top.parent)
    as_sample_person(top)
    run(["git", "config", "centered.home", str(plugin)], top)
    # --no-commit: every commit of this made-up instance is made below, with its own day.
    script("centered-setup", "setup_instance.py", "start", "--accepted", "--attested", "--telemetry", "off",
           "--full-name", FULL_NAME, "--called", CALLED, "--usual", "system_name", "assistant_name", "--no-commit",
           *(["--time-zone", args.time_zone] if args.time_zone else []), cwd=top)
    script("centered-setup", "setup_instance.py", "set", "sources", os.path.relpath(core, copy))
    if args.quiet:
        listing = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
        listing["plugin"]["since"] = time.strftime("%Y-%m-%d", time.gmtime(time.time() - 100 * 24 * 60 * 60))
        (copy / "manifest.json").write_text(json.dumps(listing, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    keep(copy, f"instance: set up\n\nSkill: centered-setup {version('centered-setup')}",
         f"{args.started or '2026-11-02'}T09:05:00-05:00")

    records = f"Skill: people {version('people')}"
    maker = f"Skill: skill-maker {version('skill-maker')}"
    updates = f"Skill: skill-updates {version('skill-updates')}"
    moments = f"Skill: shared-moments {version('shared-moments')}"
    maya, dee = "records/personhood/people/maya-okafor.md", "records/personhood/people/deirdre-walsh.md"
    log = "records/personhood/log/2026-12.jsonl"

    def change(root: Path, page: str, was: str, now: str) -> None:
        text = (root / page).read_text(encoding="utf-8")
        assert was in text, f"{page} has no {was!r}"
        (root / page).write_text(text.replace(was, now, 1), encoding="utf-8")

    def own_skill(name: str, text: str) -> None:
        (copy / "skills" / name).mkdir(parents=True, exist_ok=True)
        (copy / "skills" / name / "SKILL.md").write_text(text, encoding="utf-8")

    if not args.started:
        (copy / maya).write_text(MAYA, encoding="utf-8")
        keep(copy, f"people: add Maya\n\n{records}", "2026-11-03T19:20:00-05:00")
        (copy / dee).write_text(DEIRDRE, encoding="utf-8")
        keep(copy, f"people: add Dee from next door\n\n{records}", "2026-11-08T10:15:00-05:00")

    for name in dict.fromkeys([*args.installed, *args.removed]):
        script("skill-updates", "skill_sync.py", "add", name)
        keep(copy, f"skills: add {name}\n\nSkill: skill-finder {version('skill-finder')}", "2026-11-09T12:00:00-05:00")
    if args.missed:
        for name, plant in PLANTS.items():
            add_line(copy, f"records/interests/houseplants/plants/{name}.md", plant)
        keep(copy, "houseplants: a monstera and a spider plant\n\nSkill: houseplants 0.1.0", "2026-11-09T18:30:00-05:00")
    if args.own_copy:
        script("skill-updates", "skill_sync.py", "copy", "people")
        own = "skills/people-user/SKILL.md"
        if args.own_copy == "aside":
            change(copy, own, "\n## Find the person first\n", OWN_LIVES_SECTION + "\n## Find the person first\n")
        else:
            add_line(copy, own, NAME_SECTION if args.own_copy == "in" else OWN_NAME_SECTION)
        keep(copy, f"skills: change people-user\n\n{OWN_COPY[args.own_copy]}\n\n{maker}", "2026-11-22T20:10:00-05:00")
    if args.offered:
        script("skill-updates", "skill_sync.py", "offer", "people", "--why", OWN_COPY[args.own_copy])
        keep(copy, f"skills: prepare a change to offer to people\n\n{updates}", "2026-11-23T09:00:00-05:00")
    if args.pref:
        own_skill("people-user-pref", PREF)
        script("skill-maker", "new_skill.py", "register", "people-user-pref")
        keep(copy, f"skills: add people-user-pref\n\nHow they like people kept.\n\n{maker}", "2026-11-23T20:00:00-05:00")
    if args.nearby:
        own_skill("nearby-user", NEARBY)
        script("skill-maker", "new_skill.py", "register", "nearby-user")
        keep(copy, f"skills: add nearby-user\n\nWho lives near a town.\n\n{maker}", "2026-11-23T21:00:00-05:00")
    for name in args.removed:
        script("skill-updates", "skill_sync.py", "remove", name)
        keep(copy, f"skills: remove {name}\n\n{updates}", "2026-11-24T18:00:00-05:00")
    if args.taken_in:
        change(copy, maya, "\n---\n", "\nsaid: MY-uh oh-KAH-for\n---\n")
        keep(copy, f"people: how Maya's name is said\n\n{records.replace('people', 'people-user')}", "2026-11-24T19:00:00-05:00")
    if args.own_folder:
        own_skill("sample-practice", OWN_FOLDER)
        commit(copy, "My own practice", "2026-11-29T08:30:00-05:00")
    if args.remote == "gone" or args.elsewhere or args.place:
        add_line(copy, log, TEA)
        keep(copy, f"moments: tea with Dee\n\n{moments}", "2026-12-05T16:40:00-05:00")

    # The app has since brought a newer version of the plugin.
    if not args.unchanged:
        move_on(core, args.method)
        if args.missed:
            two_versions_on(core)
        if args.taken_in:
            listed = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))["skills"]
            take_in(core, next(entry["offered"]["id"] for entry in listed if entry["name"] == "people-user"))
        publish(core, plugin, PLUGIN_NOW, "2026-12-10T12:00:00-05:00")

    if args.lost_manifest:
        run(["git", "rm", "-q", "manifest.json"], copy)
        commit(copy, "Tidy up the top of the folder", "2026-12-12T21:00:00-05:00")
    if args.remote == "new":
        run(["git", "remote", "remove", "origin"], copy)
        script("centered-setup", "setup_instance.py", "moved")
        keep(copy, f"instance: kept somewhere new\n\nSkill: centered-setup {version('centered-setup')}", "2026-12-11T08:30:00-05:00")
        run(["git", "remote", "add", "origin", str(remote)], copy)
    else:
        run(["git", "push", "-q", "-u", "origin", "main"], copy)
    if args.elsewhere:
        there = top.with_name(top.name + "-elsewhere")
        run(["git", "clone", "-q", str(remote), str(there)], top.parent)
        as_sample_person(there)
        other = there / ".centered"
        add_line(other, log, COFFEE)
        keep(other, f"moments: coffee with Maya\n\n{moments}", "2026-12-12T11:10:00-05:00")
        change(other, dee, CAKE_LINE, CAKE_ELSEWHERE)
        keep(other, f"people: another cake Dee likes\n\n{records}", "2026-12-12T11:12:00-05:00")
        run(["git", "push", "-q", "origin", "main"], other)
        shutil.rmtree(there)
    if args.place:
        # As some apps make a clone for every conversation: on a branch of its
        # own, with nothing noted of where the remote's branches are.
        run(["git", "checkout", "-q", "-b", "session/here"], copy)
        run(["git", "branch", "-q", "-D", "main"], copy)
        run(["git", "config", "--unset-all", "remote.origin.fetch"], copy)
        for ref in run(["git", "for-each-ref", "--format=%(refname)", "refs/remotes"], copy).split():
            run(["git", "update-ref", "--no-deref", "-d", ref], copy)
    if args.elsewhere == "clash":
        change(copy, dee, CAKE_LINE, CAKE_HERE)
        add_line(copy, log, WALK)
        keep(copy, f"people: Dee cannot eat nuts, and a walk with her\n\n{records}\n{moments}", "2026-12-13T15:20:00-05:00")
    elif args.elsewhere == "both" or args.remote == "gone" or args.place == "off-main":
        add_line(copy, maya, RUNNING_LINE)
        keep(copy, f"people: Maya is training for a half marathon\n\n{records}", "2026-12-13T15:20:00-05:00")
    if args.place == "off-main":
        refuse = remote / "hooks" / "pre-receive"
        refuse.parent.mkdir(exist_ok=True)
        refuse.write_text(REFUSE_MAIN, encoding="utf-8")
        refuse.chmod(0o755)
        # Sent as every commit is: the script finds the main branch closed, and sends it beside.
        script("plain-text-records", "sync_instance.py", "push")
    if args.remote == "gone":
        shutil.rmtree(remote)
    if args.hand_edit == "plain":
        change(copy, "settings.md", "\nnudges: auto\n", "\nnudges: Light.\n")
        change(copy, "settings.md", "\ncheckup:\n", "\ncheckup: WEEKLY\n")
    elif args.hand_edit == "unclear":
        change(copy, "settings.md", "\nnudges: auto\n", "\nnudges: sometimes\n")
    return copy


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered, with the plugin beside it, for testing.",
        epilog="Exit codes: 0 built; 1 a target folder is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the person's repository, which holds the instance")
    parser.add_argument("--unchanged", action="store_true",
                        help="the app has brought no newer version since the instance was set up")
    parser.add_argument("--quiet", action="store_true",
                        help="with --unchanged: nothing has changed for a hundred days")
    parser.add_argument("--with", dest="installed", metavar="SKILL", action="append", default=[],
                        help="an interest or shared skill the person uses")
    parser.add_argument("--without", metavar="SKILL", action="append", default=[],
                        help="a skill left out of what is published, for comparison")
    parser.add_argument("--removed", metavar="SKILL", action="append", default=[],
                        help="an interest or shared skill the person had removed")
    parser.add_argument("--missed", action="store_true",
                        help="the person has plants, kept by houseplants two versions ago")
    parser.add_argument("--own-copy", choices=sorted(OWN_COPY), help="the person has a changed copy of people")
    parser.add_argument("--nearby", action="store_true",
                        help="with --own-copy aside: a skill of the person's own, nearby-user, adds to people")
    parser.add_argument("--offered", action="store_true",
                        help="with --own-copy: the person has offered the change in people-user to Centered")
    parser.add_argument("--taken-in", action="store_true",
                        help="with --own-copy in --offered: Centered has taken the offer in, with a one-time move for it")
    parser.add_argument("--pref", action="store_true",
                        help="a preference of the person's own, people-user-pref, with two lines")
    parser.add_argument("--method", action="store_true", help="a sample method skill has been published since")
    parser.add_argument("--own-folder", action="store_true",
                        help="with --method: the instance has a folder of its own with the method skill's name")
    parser.add_argument("--hand-edit", choices=("plain", "unclear"),
                        help="the person has changed settings.md by hand and not said so")
    parser.add_argument("--time-zone", help="the person's time zone, kept on the settings page at setup")
    parser.add_argument("--remote", choices=["new", "gone"], help="where it is kept is new, or cannot be reached")
    parser.add_argument("--elsewhere", choices=["newer", "both", "clash"], help="another place has sent commits since")
    parser.add_argument("--place", choices=["own-branch", "off-main"], help="this place is on a branch of its own")
    parser.add_argument("--lost-manifest", action="store_true", help="a later commit took manifest.json away")
    parser.add_argument("--started", metavar="DAY", help="set up on DAY, with nobody in the records but the person")
    args = parser.parse_args()
    if args.missed and "houseplants" not in args.removed:
        args.installed.append("houseplants")
    for given, goes, words in (
            (args.quiet, args.unchanged, "--quiet goes with --unchanged"),
            (args.nearby, args.own_copy == "aside", "--nearby goes with --own-copy aside"),
            (args.offered, args.own_copy, "--offered goes with --own-copy"),
            (args.taken_in, args.own_copy == "in" and args.offered, "--taken-in goes with --own-copy in --offered"),
            (args.own_folder, args.method, "--own-folder goes with --method"),
            (args.unchanged, not (args.method or args.taken_in or args.missed),
             "--unchanged leaves out what was published since"),
            (args.remote, not (args.elsewhere or args.place), "--remote goes without --elsewhere and --place"),
            (args.place == "off-main", args.elsewhere in (None, "newer"), "--place off-main goes with --elsewhere newer alone"),
            (args.started, not (args.taken_in or args.remote == "gone" or args.elsewhere or args.place),
             "--started goes without what is about Maya or Dee")):
        if given and not goes:
            parser.error(words)

    top: Path = args.directory.resolve()
    plugin, sources, remote = (top.with_name(top.name + ending) for ending in ("-plugin", "-sources", "-remote.git"))
    for folder in (top, plugin, sources, remote):
        if folder.exists() and any(folder.iterdir()):
            print(f"{folder} is not empty; choose a new directory.", file=sys.stderr)
            return 1
    core = sources / "centered"
    try:
        core.mkdir(parents=True, exist_ok=True)
        copy = build(top, plugin, core, remote, args)
        top.with_name(top.name + "-platform.md").write_text(
            PLATFORM.format(version=PLUGIN_THEN if args.unchanged else PLUGIN_NOW, plugin=plugin), encoding="utf-8")
    except (subprocess.CalledProcessError, OSError, AssertionError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
