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
"""Build a small sample Centered instance for testing the social-energy skill.

The instance is the one the skill-updates skill's builder makes, with the plugin
beside it, set up in February. It holds four invented people, a few invented
occasions with notes on how they left the person, and a short profile.
Nobody in it is real.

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

PROFILE = """---
name: Social energy
sensitivity: sensitive
---

# Social energy

## Recovery

- A quiet morning with no talking puts me right faster than anything.
"""


def occasion(at: str, what: str, people: list, **more: str) -> str:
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
            "2026-10-10T10:30:00-05:00",
            "energy: work drinks at the Crown left me wiped",
            "social-energy",
            {
                f"{LOG}/2026-10.jsonl": occasion(
                    "2026-10-09",
                    "work drinks",
                    ["sam-pereira"],
                    where="the Crown",
                    energy="wiped, went straight to bed",
                    masking="small talk for three hours",
                )
            },
        ),
        (
            "2026-10-26T13:10:00-05:00",
            "energy: family dinner at Mum's",
            "social-energy",
            {
                f"{LOG}/2026-10.jsonl": occasion(
                    "2026-10-25",
                    "family dinner at Mum's",
                    ["maya-okafor"],
                    energy="lovely but loud, done in by the end",
                    recovery="needed all of Monday morning to myself",
                )
            },
        ),
        (
            "2026-10-26T13:20:00-05:00",
            "energy: a quiet morning puts me right",
            "social-energy",
            {"records/personhood/social-energy.md": PROFILE},
        ),
        (
            "2026-11-07T17:00:00-05:00",
            "energy: tea at Dee's",
            "social-energy",
            {
                f"{LOG}/2026-11.jsonl": occasion(
                    "2026-11-07",
                    "tea at Dee's",
                    ["deirdre-walsh"],
                    energy="came home with more than I went with",
                )
            },
        ),
        (
            "2026-11-21T11:45:00-05:00",
            "energy: work drinks again",
            "social-energy",
            {
                f"{LOG}/2026-11.jsonl": occasion(
                    "2026-11-20",
                    "work drinks",
                    ["sam-pereira"],
                    where="the Crown",
                    energy="wiped again",
                    recovery="wrote off Saturday",
                )
            },
        ),
        (
            "2026-11-30T12:30:00-05:00",
            "energy: family dinner at Mum's",
            "social-energy",
            {
                f"{LOG}/2026-11.jsonl": occasion(
                    "2026-11-29",
                    "family dinner at Mum's",
                    ["maya-okafor"],
                    energy="done in",
                    recovery="slept till noon on Monday",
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
