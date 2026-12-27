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
"""Build a small sample Centered instance for testing the shared-moments skill.

The instance is the one the skill-updates skill's builder makes, with the plugin
beside it, set up in February. It holds four invented people and a year of
invented moments with them. Nobody in it is real.

    python3 sample_instance.py DIRECTORY                the full sample instance
    python3 sample_instance.py DIRECTORY --people-only  the people and nothing else

DIRECTORY must not exist yet, or must be empty. Prints the path of the
instance, DIRECTORY/.centered, on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
NAMES = "Rowan E. Hale, assisted by EF"

PEOPLE = "records/personhood/people"
LOG = "records/personhood/log"

MAYA = """---
name: Maya Okafor
also_called: [May]
pronouns: she/her
to_me: [sister]
circles: [family]
dates:
  - date: "--07-22"
    what: birthday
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
reach: knock on the door; she doesn't like the phone
---

# Deirdre Walsh

## What matters to them

- Finds stairs hard since her knee operation.
- Loves a lemon drizzle cake.
"""

SAM_GARDEN = """---
name: Sam
to_me: [friend]
circles: [garden-club]
---

# Sam

## Notes

- Grows dahlias. Runs the seed swap.
"""

SAM_WORK = """---
name: Sam Pereira
to_me: [colleague]
circles: [work]
reach: email
---

# Sam Pereira

## Notes

- Sits on the data team.
"""

LISBON = """---
name: The Lisbon trip
when: "2026-10-03"
until: "2026-10-07"
with: [personhood/people/maya-okafor]
where: Lisbon
---

# The Lisbon trip

Got lost in Alfama the first night and found the tiny place with the
grilled sardines.
"""


def moment(at: str, what: str, people: list, **more: str) -> str:
    line = {"at": at, "what": what, "with": [link(p) for p in people], **more}
    return json.dumps(line) + "\n"

def people() -> list:
    return [
        (
            "2026-02-01T18:52:00-05:00",
            "people: add Maya, Dee and the two Sams",
            "people",
            {
                f"{PEOPLE}/maya-okafor.md": MAYA,
                f"{PEOPLE}/deirdre-walsh.md": DEIRDRE,
                f"{PEOPLE}/sam-garden-club.md": SAM_GARDEN,
                f"{PEOPLE}/sam-pereira.md": SAM_WORK,
            },
        ),
    ]


def history() -> list:
    return people() + [
        (
            "2026-03-14T16:10:00-05:00",
            "moments: lunch with Maya at the noodle place",
            "shared-moments",
            {f"{LOG}/2026-03.jsonl": moment("2026-03-14", "lunch at the noodle place", ["maya-okafor"])},
        ),
        (
            "2026-07-22T20:30:00-05:00",
            "moments: Maya's birthday picnic in the park",
            "shared-moments",
            {
                f"{LOG}/2026-07.jsonl": moment(
                    "2026-07-22",
                    "Maya's birthday picnic",
                    ["maya-okafor", "deirdre-walsh"],
                    where="the park",
                )
            },
        ),
        (
            "2026-09-05T17:45:00-05:00",
            "moments: seed swap with Dee and Sam",
            "shared-moments",
            {
                f"{LOG}/2026-09.jsonl": moment(
                    "2026-09-05",
                    "garden club seed swap",
                    ["deirdre-walsh", "sam-garden-club"],
                    where="the allotment hall",
                )
            },
        ),
        (
            "2026-10-09T19:05:00-05:00",
            "moments: the Lisbon trip with Maya",
            "shared-moments",
            {"records/personhood/moments/the-lisbon-trip.md": LISBON},
        ),
        (
            "2026-11-01T12:20:00-05:00",
            "moments: long phone call with Maya",
            "shared-moments",
            {
                f"{LOG}/2026-11.jsonl": moment(
                    "2026-11-01", "long phone call", ["maya-okafor"], note="two hours, mostly laughing"
                )
            },
        ),
    ]


def link(person: str) -> str:
    return f"personhood/people/{person}"


def git(root: Path, *args: str, date: str | None = None) -> None:
    env = dict(os.environ)
    if date:
        env["GIT_AUTHOR_DATE"] = date
        env["GIT_COMMITTER_DATE"] = date
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True, env=env)


def version(skill: str) -> str:
    page = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', page).group(1)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample Centered instance, with invented data, for testing.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument(
        "--people-only",
        action="store_true",
        help="leave out everything except the people, as in an instance just starting out",
    )
    args = parser.parse_args()

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), "--started", "2026-02-01", "--unchanged"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        for date, message, skill, files in people() if args.people_only else history():
            for path, content in files.items():
                target = copy / path
                target.parent.mkdir(parents=True, exist_ok=True)
                # A path that appears again in a later commit gains lines.
                with target.open("a", encoding="utf-8") as handle:
                    handle.write(content)
                git(copy, "add", path)
            git(copy, "commit", "-q", "-m", f"{message}\n\nSkill: {skill} {version(skill)}\n\n{NAMES}", date=date)
        git(copy, "push", "-q")
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
