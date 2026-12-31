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

The instance is the one the skill-updates skill's builder makes, with the plugin
beside it, set up in August. It holds four invented people. Nobody in it is real.

    python3 sample_instance.py DIRECTORY [--friend | --kept-name]

    --friend     a fifth, Alex Kim, called Lex for short, with some months of
                 records: a note on Maya's record, an afternoon together, a
                 birthday, a ladder to give back, a plan and an email address
    --kept-name  a fifth, Sam Kim, who had another name before. The person has
                 asked to keep that one for finding old mentions, and it is a
                 line in people-details, which is on their list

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

KIM = """---
name: Alex Kim
also_called: [Lex]
to_me: [friend]
met: at the climbing wall, 2021
circles: [climbing]
---

# Alex Kim

## What matters to them

- Vegetarian.

## Notes

- 2026-08-23: Alex has a new job at the bike shop.
"""

FRIEND = [
    ("2026-08-23T17:40:00-05:00", "people: Alex Kim, from the climbing wall", "people",
     {"records/personhood/people/alex-kim.md": KIM}),
    ("2026-10-03T18:20:00-05:00", "people: Maya climbs with Alex", "people",
     {"records/personhood/people/maya-okafor.md":
          MAYA + "\n## Notes\n\n- 2026-10-03: climbs with [Alex](alex-kim.md) on Thursdays.\n"}),
    ("2026-11-07T21:10:00-05:00", "moments: climbing with Alex", "shared-moments",
     {"records/personhood/log/2026-11.jsonl": json.dumps({
         "at": "2026-11-07", "what": "climbed at the wall, chips at Lex's after", "with": ["personhood/people/alex-kim"],
     }) + "\n"}),
    ("2026-11-15T11:00:00-05:00", "moments: Alex's thirtieth", "shared-moments",
     {"records/personhood/moments/alexs-thirtieth.md": (
         '---\nname: Alex\'s thirtieth\nwhen: "2026-11-14"\nwith: [personhood/people/alex-kim]\nwhere: the Crown\n'
         "---\n\n# Alex's thirtieth\n\nEveryone sang. Best night in ages.\n")}),
    ("2026-11-28T10:05:00-05:00", "threads: Alex's ladder is here", "open-threads",
     {"records/personhood/threads/alex-ladder.md": (
         "---\nname: The long ladder\nwith: [personhood/people/alex-kim]\nstate: open\nnext: take it back\n"
         "whose_move: mine\n---\n\n# The long ladder\n\n- 2026-11-28: borrowed it for the gutters.\n")}),
    ("2026-12-05T19:30:00-05:00", "people-details: how to reach Alex", "people",
     {"records/interests/people-details/contact-information.jsonl": json.dumps({
         "person": "personhood/people/alex-kim", "kind": "email", "value": "alex.kim@example.org"}) + "\n"}),
    ("2026-12-06T12:45:00-05:00", "plans: Alex coming to stay in July", "everyday-capture",
     {"records/interests/plans/plans/alex-coming-to-stay.md": (
         '---\nname: Alex coming to stay\nstate: open\nwhen: "2027-07-10"\nwith: [personhood/people/alex-kim]\n---\n'
     )}),
]

KEPT_NAME = [
    ("2026-11-21T17:40:00-05:00", "people: Sam Kim, from the climbing wall", "people",
     {"records/personhood/people/sam-kim.md": KIM.replace("Alex", "Sam").replace("also_called: [Lex]\n", "")}),
    ("2026-12-05T19:30:00-05:00", "people-details: a name kept for finding old mentions", "people-details",
     {"records/interests/people-details/other-names.jsonl": json.dumps({
         "person": "personhood/people/sam-kim", "name": "Alex Kim", "kind": "former"}) + "\n"}),
]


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
        description="Build a sample Centered instance of invented people, for testing.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    more = parser.add_mutually_exclusive_group()
    more.add_argument("--friend", action="store_true", help="add a friend with some months of records")
    more.add_argument("--kept-name", action="store_true",
                      help="add a friend whose earlier name is kept, because the person asked")
    args = parser.parse_args()

    listed = ["--with", "people-details"] if args.kept_name else []
    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), "--started", "2026-08-03", "--unchanged",
                            *listed], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        also = FRIEND if args.friend else KEPT_NAME if args.kept_name else []
        for date, message, skill, files in sorted(HISTORY + also, key=lambda each: each[0]):
            for path, content in files.items():
                target = copy / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")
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
