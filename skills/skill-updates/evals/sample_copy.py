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
"""Build a sample personal copy of Centered, and sample places to update it from.

    python3 sample_copy.py DIRECTORY [--updates off] [--edit SKILL [--put-back]] [--with SKILL]
                           [--shipped-samples] [--newer-page] [--edit-page] [--own-page]

Two folders are made:

  DIRECTORY           a set-up personal copy: this repository's skills, a
                      manifest, settings, and two invented people. It
                      belongs to an invented person, Rowan E. Hale, who is
                      called Rowan; the system and the agent keep their
                      usual names. It is a git repository with no remote.
  DIRECTORY-sources   three stand-ins for the published repositories, which
                      the copy's settings.json names as its sources:
                        centered            the same core skills, with "people"
                                            one minor version on (it gains a
                                            section on how a name is said) and
                                            "open-threads" one patch on
                        centered-interests  three small sample interest skills
                        centered-shared     one small sample shared skill

The sample skills exist only for testing. Nobody in the records is real.

  --updates off   the person chose not to receive updates
  --edit SKILL    SKILL was changed by hand in the copy after it was set up
  --put-back      with --edit or --edit-page: an update has since kept that
                  change in set-aside/ and put the skill or page back as
                  published
  --with SKILL    a sample interest or shared skill is already installed
  --shipped-samples
                  the copy still holds the sample records that come with
                  Centered, and beside them two records of the person's own:
                  their brother Tomás, and a lunch with him

  --newer-page    the published AGENTS.md has gained a line since the copy
                  was set up
  --edit-page     AGENTS.md was changed by hand in the copy after it was
                  set up: a line asking to be greeted in French
  --own-page      the person has a page of standing instructions of their
                  own, AGENTS-user.md, asking for dates said the long way

Skill tests are left out of the copy, so that a test cannot read its own
answers. So are the sample records that come with Centered, so that a test
starts from a copy with none. Needs git and uv. Prints the copy's path on success.

Exit codes: 0 built; 1 DIRECTORY or DIRECTORY-sources is not empty; 2 a step failed.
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


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = date
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def copy_repository(target: Path, samples: bool = False) -> None:
    """Copy this repository's files, leaving out each skill's tests."""
    listed = run(["git", "ls-files", "-co", "--exclude-standard", "-z"], REPO).split("\0")
    for relative in filter(None, listed):
        parts = Path(relative).parts
        if parts[0] == "skills" and len(parts) > 2 and parts[2] == "evals":
            continue
        if parts[0] == "records" and not samples:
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


def small_repository(root: Path, repository: str, skills: dict[str, str]) -> None:
    (root / "scripts").mkdir(parents=True)
    shutil.copyfile(REPO / "scripts" / "build_catalog.py", root / "scripts" / "build_catalog.py")
    (root / "docs").mkdir()
    shutil.copyfile(REPO / "docs" / "skills.md", root / "docs" / "skills.md")
    (root / "skills").mkdir()
    shutil.copyfile(REPO / "skills" / "README.md", root / "skills" / "README.md")
    for name, text in skills.items():
        (root / "skills" / name).mkdir()
        (root / "skills" / name / "SKILL.md").write_text(text, encoding="utf-8")
    build_catalog(root, repository)


def commit(root: Path, message: str, date: str) -> None:
    run(["git", "add", "-A"], root)
    run(["git", "commit", "-q", "-m", message], root, date=date)


def keep(copy: Path, message: str, date: str) -> None:
    """A commit in the set-up copy, ending with the names line as every one does."""
    commit(copy, f"{message}\n\n{FULL_NAME}, assisted by EF", date)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal copy of Centered and sample sources, for testing.",
        epilog="Exit codes: 0 built; 1 a target folder is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--updates", choices=["on", "off"], default="on")
    parser.add_argument("--edit", metavar="SKILL", help="a skill changed by hand in the copy")
    parser.add_argument("--put-back", action="store_true", help="with --edit or --edit-page: the change was set aside")
    parser.add_argument("--with", dest="installed", metavar="SKILL", action="append", default=[])
    parser.add_argument("--shipped-samples", action="store_true", help="keep the sample records that come with Centered")
    parser.add_argument("--newer-page", action="store_true", help="the published AGENTS.md has gained a line")
    parser.add_argument("--edit-page", action="store_true", help="AGENTS.md was changed by hand in the copy")
    parser.add_argument("--own-page", action="store_true", help="the person has an AGENTS-user.md of their own")
    args = parser.parse_args()

    copy: Path = args.directory.resolve()
    sources = copy.with_name(copy.name + "-sources")
    for folder in (copy, sources):
        if folder.exists() and any(folder.iterdir()):
            print(f"{folder} is not empty; choose a new directory.", file=sys.stderr)
            return 1
        folder.mkdir(parents=True, exist_ok=True)

    try:
        # The copy, as it was when the person copied Centered.
        copy_repository(copy, args.shipped_samples)
        build_catalog(copy, "four-corner-circle/centered")
        run(["git", "init", "-q", "-b", "main"], copy)
        run(["git", "config", "user.name", "Sample Person"], copy)
        run(["git", "config", "user.email", "sample@example.invalid"], copy)
        run(["git", "config", "commit.gpgsign", "false"], copy)
        commit(copy, "Copy of Centered", "2026-11-02T09:00:00-05:00")

        # The published repositories, as they are today.
        core = sources / "centered"
        shutil.copytree(copy, core, ignore=shutil.ignore_patterns(".git"))
        people = core / "skills" / "people" / "SKILL.md"
        people.write_text(people.read_text(encoding="utf-8") + NAME_SECTION, encoding="utf-8")
        bump(people, 1)
        threads = core / "skills" / "open-threads" / "SKILL.md"
        text = threads.read_text(encoding="utf-8")
        threads.write_text(text.replace("# Open threads\n", "# Open threads\n\n<!-- wording tidied -->\n", 1), encoding="utf-8")
        bump(threads, 2)
        if args.newer_page:
            add_always_line(core / "AGENTS.md", NEWER_PAGE_LINE)
        build_catalog(core, "four-corner-circle/centered")
        small_repository(sources / "centered-interests", "four-corner-circle/centered-interests", INTERESTS)
        small_repository(sources / "centered-shared", "four-corner-circle/centered-shared", SHARED)

        # Set the copy up with its own setup script, then point it at the samples.
        run(
            [sys.executable, "skills/centered-setup/scripts/setup_copy.py", "start", "--updates", "on",
             "--telemetry", "off", "--full-name", FULL_NAME, "--called", CALLED],
            copy,
        )
        settings_path = copy / "settings.json"
        settings = json.loads(settings_path.read_text(encoding="utf-8"))
        settings["sources"] = [f"../{sources.name}/{name}" for name in ("centered", "centered-interests", "centered-shared")]
        settings_path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
        version = re.search(r'version: "([^"]+)"', (copy / "skills/centered-setup/SKILL.md").read_text()).group(1)
        keep(copy, f"copy: set up\n\nSkill: centered-setup {version}", "2026-11-02T09:05:00-05:00")

        for name in ("centered-interests", "centered-shared"):
            shutil.copyfile(sources / name / "skills" / "catalog.json", copy / "catalogs" / f"{name}.json")
        updates = re.search(r'version: "([^"]+)"', (copy / "skills/skill-updates/SKILL.md").read_text()).group(1)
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
        for name in args.installed:
            run([*sync, "add", name], copy)
            keep(copy, f"skills: add {name}\n\nSkill: skill-finder {updates}", "2026-11-20T12:00:00-05:00")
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
        if args.own_page:
            (copy / "AGENTS-user.md").write_text(OWN_PAGE, encoding="utf-8")
            keep(copy, f"copy: a page of standing instructions of their own\n\nSkill: centered-setup {version}",
                 "2026-11-28T08:30:00-05:00")
        if args.updates == "off":
            settings["updates"] = "off"
            settings_path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
            keep(copy, f"copy: turn updates off\n\nSkill: centered-setup {version}", "2026-11-26T08:30:00-05:00")
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2

    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
