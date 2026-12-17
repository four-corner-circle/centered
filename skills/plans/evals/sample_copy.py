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
"""Build a sample personal copy of Centered for testing the plans skill.

    python3 sample_copy.py DIRECTORY [--plans] [--not-yet] [--without plans]
                           [--centered PATH]

Starts from the sample copy that Centered builds for its skill-updates
skill: a set-up copy holding the core skills and two invented people, with
stand-ins for the published repositories beside it. This repository's
skills are added to the stand-in for centered-interests, without their
test prompts, and the plans skill is installed from there the way a real
copy would receive it.

    --plans     adds ten invented plans, as they stand on 15 December 2026:
                six still to come, one of them not settled yet; two whose
                day has passed with nothing said since; one that happened;
                and one put off with no new day
    --not-yet   the plans skill is offered by the stand-in but has not
                been installed: nothing arranged has come up before
    --without   leaves the plans skill out altogether, for comparison: it
                is not installed and the stand-in does not offer it
    --centered  a checkout of four-corner-circle/centered. Defaults to the
                CENTERED_REPO environment variable, then to a folder named
                "centered" beside this repository.

Nobody and nothing in it is real.

Prints the copy's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 no
checkout of Centered was found.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
NAMES_LINE = "Rowan E. Hale, assisted by EF"
MAYA = "personhood/people/maya-okafor"
DEE = "personhood/people/deirdre-walsh"

# id, fields, body, the day it was mentioned
PLANS = [
    ("flu-jab", {"name": "Flu jab", "state": "done", "when": "2026-12-01T11:15", "where": "the pharmacy",
                 "ended": "2026-12-01"}, "", "2026-11-20T09:10:00-05:00"),
    ("boiler-service", {"name": "Boiler service", "state": "open", "when": "2026-12-10"},
     "Sometime in the morning.", "2026-11-27T12:05:00-05:00"),
    ("coffee-with-maya", {"name": "Coffee with Maya", "state": "open", "when": "2026-12-13", "with": [MAYA]},
     "", "2026-12-04T18:00:00-05:00"),
    ("dinner-with-the-old-work-lot", {"name": "Dinner with the old work lot", "state": "paused"},
     "Was going to be the 12th. Doing it another time.", "2026-12-06T10:20:00-05:00"),
    ("dentist", {"name": "Dentist", "state": "open", "when": "2026-12-17T09:00"}, "", "2026-12-01T19:40:00-05:00"),
    ("garden-club-social", {"name": "Garden club social", "state": "open", "when": "2026-12-18", "with": [DEE],
                            "where": "the church hall"}, "", "2026-12-03T09:15:00-05:00"),
    ("dee-coming-round", {"name": "Dee coming round", "state": "open", "when": "2026-12-19", "with": [DEE]},
     "", "2026-12-07T16:45:00-05:00"),
    ("sunday-lunch-with-maya", {"name": "Sunday lunch with Maya", "state": "waiting", "when": "2026-12-20",
                                "with": [MAYA], "waiting_on": "Maya checking her shifts"},
     "", "2026-12-09T07:55:00-05:00"),
    ("haircut", {"name": "Haircut", "state": "open", "when": "2026-12-22T14:30"}, "", "2026-12-09T08:00:00-05:00"),
    ("leeds-for-the-weekend", {"name": "Leeds for the weekend", "state": "open", "when": "2027-01-09",
                               "until": "2027-01-11"}, "Seeing the market.", "2026-12-11T20:30:00-05:00"),
]


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def commit(copy: Path, message: str, date: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", f"{message}\n\n{NAMES_LINE}"], copy, date=date)


def version(skill_md: Path) -> str:
    return re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")).group(1)


def thing(fields: dict, body: str = "") -> str:
    """Write a record: frontmatter fields in order, then an optional body."""
    lines = ["---"]
    for key, value in fields.items():
        if isinstance(value, list):
            lines.append(f"{key}: [{', '.join(value)}]")
        elif key in {"when", "until", "ended"}:
            lines.append(f'{key}: "{value}"')
        else:
            lines.append(f"{key}: {value}")
    lines.append("---")
    if body:
        lines += ["", body]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal copy of Centered for testing the plans skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 no checkout of Centered was found.",
    )
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--plans", action="store_true", help="add invented plans")
    parser.add_argument("--not-yet", action="store_true", help="the plans skill is offered but not installed")
    parser.add_argument("--without", metavar="SKILL", action="append", default=[], choices=("plans",),
                        help="leave the plans skill out altogether, for comparison")
    parser.add_argument("--centered", type=Path, help="a checkout of four-corner-circle/centered")
    args = parser.parse_args()

    centered = args.centered or Path(os.environ.get("CENTERED_REPO") or REPO.parent / "centered")
    builder = centered / "skills" / "skill-updates" / "evals" / "sample_copy.py"
    if not builder.is_file():
        print(f"No checkout of Centered at {centered}. Pass --centered PATH.", file=sys.stderr)
        return 3

    built = subprocess.run([sys.executable, str(builder), str(args.directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    bare = "plans" in args.without
    try:
        source = copy.with_name(copy.name + "-sources") / "centered-interests"
        if not bare:
            shutil.copytree(REPO / "skills" / "plans", source / "skills" / "plans",
                            ignore=shutil.ignore_patterns("evals", "__pycache__"))
        run(["uv", "run", "--quiet", "scripts/build_catalog.py"], source)
        updates = version(copy / "skills" / "skill-updates" / "SKILL.md")
        shutil.copyfile(source / "skills" / "catalog.json", copy / "catalogs" / "centered-interests.json")
        if run(["git", "status", "--porcelain"], copy).strip():
            commit(copy, f"skills: refresh the list of available skills\n\nSkill: skill-updates {updates}",
                   "2026-11-20T09:00:00-05:00")
        installed = not bare and not args.not_yet
        if installed:
            finder = version(copy / "skills" / "skill-finder" / "SKILL.md")
            run([sys.executable, "skills/skill-updates/scripts/skill_sync.py", "add", "plans"], copy)
            commit(copy, f"skills: add plans from centered-interests\n\nSkill: skill-finder {finder}",
                   "2026-11-20T09:05:00-05:00")
        if args.plans:
            records = version(copy / "skills" / "plain-text-records" / "SKILL.md")
            name = "plans" if installed else "everyday-capture"
            skill_line = f"Skill: {name} {version(copy / 'skills' / name / 'SKILL.md')}"
            folder = copy / "records" / "interests" / "plans" / ("plans" if installed else "")
            folder.mkdir(parents=True, exist_ok=True)
            for plan_id, fields, body, date in sorted(PLANS, key=lambda plan: plan[3]):
                if not installed:  # without the skill there is no shape: a name, a day and plain words
                    said = {key: fields[key] for key in ("name", "when") if key in fields}
                    body = " ".join(filter(None, [body, f"State: {fields['state']}." if fields["state"] != "open" else ""]))
                    fields = said
                (folder / f"{plan_id}.md").write_text(thing(fields, body), encoding="utf-8")
                commit(copy, f"plans: {fields['name']}\n\n{skill_line}\nSkill: plain-text-records {records}", date)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
