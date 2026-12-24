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
"""Build a small sample Centered instance for testing the open-threads skill.

The instance is a git repository holding five invented people and a few
invented threads between them and the person. Nobody in it is real.

    python3 sample_copy.py DIRECTORY                the full sample instance
    python3 sample_copy.py DIRECTORY --people-only  the people and nothing else

DIRECTORY must not exist yet, or must be empty. Prints the path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 git failed.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

SOURCE = "four-corner-circle/centered"
SKILLS = {
    "open-threads": "0.1.0",
    "people": "0.2.0",
    "plain-text-records": "0.2.1",
    "shared-moments": "0.1.0",
    "social-energy": "0.1.0",
}
MANIFEST = {
    "manifest_version": "1",
    "skills": [
        {"name": name, "type": "core", "version": version, "source": SOURCE}
        for name, version in SKILLS.items()
    ],
}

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

PRIYA = """---
name: Priya Raman
also_called: [Pri]
pronouns: she/her
to_me: [former colleague]
met: at Northwind, 2019
circles: [northwind]
---

# Priya Raman
"""

THREADS = "records/personhood/threads"


def thread(name: str, person: str, state: str, lines: list, **fields: str) -> str:
    front = [f"name: {name}", f"with: [{link(person)}]", f"state: {state}"]
    front += [f"{key}: {value}" for key, value in fields.items()]
    body = "\n".join(f"- {line}" for line in lines)
    return "---\n" + "\n".join(front) + f"\n---\n\n# {name}\n\n{body}\n"

def setup() -> list:
    return [
        (
            "2026-02-01T18:40:00-05:00",
            "copy: set up",
            "plain-text-records",
            {"manifest.json": json.dumps(MANIFEST, indent=2) + "\n", "settings.md": "# Settings\n\nprivacy: local\n"},
        ),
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
    return setup() + [
        (
            "2026-06-10T09:15:00-05:00",
            "people: add Priya Raman from Northwind",
            "people",
            {f"{PEOPLE}/priya-raman.md": PRIYA},
        ),
        (
            "2026-08-08T11:00:00-05:00",
            "threads: Dee has my spare key while I am away",
            "open-threads",
            {
                f"{THREADS}/dee-spare-key.md": thread(
                    "Spare key with Dee",
                    "deirdre-walsh",
                    "done",
                    ["2026-08-08: left my spare key with her while I was away.", "2026-08-20: got it back."],
                )
            },
        ),
        (
            "2026-09-12T14:30:00-05:00",
            "threads: lent Priya my copy of Small Hours",
            "open-threads",
            {
                f"{THREADS}/priya-small-hours.md": thread(
                    "Priya has my copy of Small Hours",
                    "priya-raman",
                    "open",
                    ["2026-09-12: lent her my copy of Small Hours."],
                    next="get it back",
                    whose_move="theirs",
                )
            },
        ),
        (
            "2026-10-03T10:20:00-05:00",
            "threads: borrowed Dee's hedge trimmer",
            "open-threads",
            {
                f"{THREADS}/dee-hedge-trimmer.md": thread(
                    "Dee's hedge trimmer",
                    "deirdre-walsh",
                    "open",
                    ["2026-10-03: borrowed her hedge trimmer for the back hedge."],
                    next="take it back",
                    whose_move="mine",
                )
            },
        ),
        (
            "2026-11-07T16:40:00-05:00",
            "threads: said I'd send Sam the seed catalogue",
            "open-threads",
            {
                f"{THREADS}/sam-seed-catalogue.md": thread(
                    "Seed catalogue for Sam",
                    "sam-garden-club",
                    "open",
                    ["2026-11-07: said I'd send Sam the seed catalogue after the swap."],
                    next="send the seed catalogue",
                    whose_move="mine",
                )
            },
        ),
        (
            "2026-11-21T18:05:00-05:00",
            "threads: Dee will put in a word about the allotment",
            "open-threads",
            {
                f"{THREADS}/dee-allotment-word.md": thread(
                    "A word with the allotment committee",
                    "deirdre-walsh",
                    "open",
                    ["2026-11-21: Dee said she'd put in a word for me with the allotment committee."],
                    next="hear back from Dee",
                    whose_move="theirs",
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
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, env=env)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample Centered instance, with invented data, for testing.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 git failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument(
        "--people-only",
        action="store_true",
        help="leave out everything except the people, as in an instance just starting out",
    )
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
        commits = setup() if args.people_only else history()
        for date, message, skill, files in commits:
            for path, content in files.items():
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                # A path that appears again in a later commit gains lines.
                with target.open("a", encoding="utf-8") as handle:
                    handle.write(content)
                git(root, "add", path)
            trailer = f"Skill: {skill} {SKILLS[skill]}"
            git(root, "commit", "-q", "-m", f"{message}\n\n{trailer}", date=date)
    except subprocess.CalledProcessError as error:
        print(error.stderr.decode("utf-8", "replace"), file=sys.stderr)
        return 2

    print(root.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
