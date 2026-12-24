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
"""Build a small sample Centered instance for testing the people skill.

The instance is a git repository holding four invented people. Nobody in it is
real.

    python3 sample_copy.py DIRECTORY

DIRECTORY must not exist yet, or must be empty. Prints the path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 git failed.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

MANIFEST = {
    "manifest_version": "1",
    "skills": [
        {
            "name": "people",
            "type": "core",
            "version": "0.2.0",
            "source": "four-corner-circle/centered",
        },
        {
            "name": "plain-text-records",
            "type": "core",
            "version": "0.2.0",
            "source": "four-corner-circle/centered",
        },
    ],
}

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

- Finds stairs hard since her knee operation. Prefers to meet somewhere on
  the ground floor.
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

# (commit date, message, skill, {path: content}) in order.
HISTORY = [
    (
        "2026-08-03T18:40:00-05:00",
        "copy: set up",
        "plain-text-records",
        {"manifest.json": json.dumps(MANIFEST, indent=2) + "\n", "settings.md": "# Settings\n\nprivacy: local\n"},
    ),
    (
        "2026-08-03T18:52:00-05:00",
        "people: add Maya, my sister",
        "people",
        {"records/personhood/people/maya-okafor.md": MAYA},
    ),
    (
        "2026-08-19T12:15:00-05:00",
        "people: add Deirdre Walsh from next door",
        "people",
        {"records/personhood/people/deirdre-walsh.md": DEIRDRE},
    ),
    (
        "2026-09-07T20:03:00-05:00",
        "people: add Sam from the garden club",
        "people",
        {"records/personhood/people/sam-garden-club.md": SAM_GARDEN},
    ),
    (
        "2026-10-14T09:27:00-05:00",
        "people: add Sam Pereira from work",
        "people",
        {"records/personhood/people/sam-pereira.md": SAM_WORK},
    ),
    (
        "2026-10-20T19:05:00-05:00",
        "moments: seed swap with Dee and Sam",
        "shared-moments",
        {"records/personhood/log/2026-10.jsonl": json.dumps({
            "at": "2026-10-18", "what": "garden club seed swap",
            "with": ["personhood/people/deirdre-walsh", "personhood/people/sam-garden-club"],
        }) + "\n"},
    ),
]


def git(root: Path, *args: str, date: str | None = None) -> None:
    env = dict(os.environ)
    if date:
        env["GIT_AUTHOR_DATE"] = date
        env["GIT_COMMITTER_DATE"] = date
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, env=env)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample Centered instance of invented people, for testing.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 git failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    args = parser.parse_args()

    root: Path = args.directory
    if root.exists() and any(root.iterdir()):
        print(f"{root} is not empty; choose a new directory.", file=sys.stderr)
        return 1
    root.mkdir(parents=True, exist_ok=True)

    try:
        git(root, "init", "-q", "-b", "main")
        git(root, "config", "user.name", "Sample Person")
        git(root, "config", "user.email", "sample@example.invalid")
        git(root, "config", "commit.gpgsign", "false")
        for date, message, skill, files in HISTORY:
            for path, content in files.items():
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")
                git(root, "add", path)
            git(
                root,
                "commit",
                "-q",
                "-m",
                f"{message}\n\nSkill: {skill} 0.2.0",
                date=date,
            )
        # The entry page and the skills themselves, as a real instance has them.
        repo = Path(__file__).resolve().parents[3]
        shutil.copy2(repo / "AGENTS.md", root / "AGENTS.md")
        shutil.copytree(repo / "skills", root / "skills", ignore=shutil.ignore_patterns("__pycache__", "*-workspace"))
        git(root, "add", "AGENTS.md", "skills")
        git(root, "commit", "-q", "-m", "copy: the skills\n\nSkill: plain-text-records 0.2.0",
            date="2026-10-21T08:00:00-05:00")
    except subprocess.CalledProcessError as error:
        print(error.stderr.decode("utf-8", "replace"), file=sys.stderr)
        return 2

    print(root.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
