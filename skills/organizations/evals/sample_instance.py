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
"""Build a sample personal instance of Centered for testing organizations.

    python3 sample_instance.py DIRECTORY [--history]

Starts from the sample instance built for the skill-updates skill: a set-up
instance with two invented people, and the plugin it uses beside it.

    --history   the person has used organizations: adds two invented
                organizations and a line for each of the two people: one
                works at a company, the other sings in a choir.

The people, the organizations and everything said about them are
invented.

Prints the instance's path on success.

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

REPO = Path(__file__).resolve().parents[3]
ZONE = "-05:00"
MAYA = "personhood/people/maya-okafor"
DEE = "personhood/people/deirdre-walsh"
AT = "interests/organizations/organizations/"

PAGES = {
    "northwind": "---\nname: Northwind\nkind: company\n---\n\n# Northwind\n\nMakes a travel app.\n",
    "harbour-street-choir": "---\nname: Harbour Street Choir\nkind: choir\n---\n\n# Harbour Street Choir\n\n"
                            "Rehearses on Thursdays.\n",
}
LINES = [
    {"person": MAYA, "organization": AT + "northwind", "role": "designer", "from": "2021", "current": True},
    {"person": DEE, "organization": AT + "harbour-street-choir", "role": "alto", "from": "2024-09", "current": True},
]


def run(args: list[str], cwd: Path, when: str | None = None) -> str:
    env = dict(os.environ)
    if when:
        env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def version(skill: str) -> str:
    text = (REPO / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


def add_history(copy: Path) -> None:
    """Two invented organizations and who is part of each, in one commit."""
    area = copy / "records" / "interests" / "organizations"
    (area / "organizations").mkdir(parents=True, exist_ok=True)
    for name, page in PAGES.items():
        (area / "organizations" / f"{name}.md").write_text(page, encoding="utf-8")
    with (area / "affiliations.jsonl").open("w", encoding="utf-8") as out:
        for line in LINES:
            out.write(json.dumps(line, ensure_ascii=False) + "\n")
    mine = version("organizations")
    records = version("plain-text-records")
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m",
         f"organizations: where Maya works and where Dee sings\n\nSkill: organizations {mine}\n"
         f"Skill: plain-text-records {records}"], copy, when=f"2026-11-02T19:00:00{ZONE}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing organizations.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--history", action="store_true", help="add two invented organizations and their people")
    args = parser.parse_args()

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_instance.py"
    more = ["--with", "organizations"] if args.history else []
    built = subprocess.run([sys.executable, str(builder), str(args.directory), *more],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        if args.history:
            add_history(copy)
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
