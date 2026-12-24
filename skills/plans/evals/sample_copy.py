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
"""Build a sample personal instance of Centered for testing the plans skill.

    python3 sample_copy.py DIRECTORY [--plans] [--without plans]

Starts from the sample instance built for the skill-updates skill: a set-up
instance holding every published skill and two invented people, with a
stand-in for the published repository beside it.

    --plans     adds ten invented plans, as they stand on 15 December 2026:
                six still to come, one of them not settled yet; two whose
                day has passed with nothing said since; one that happened;
                and one put off with no new day
    --without   leaves the plans skill out altogether, for comparison: it
                is taken out of the instance and the stand-in does not offer it

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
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


def leave_out(copy: Path, names: list[str], date: str) -> None:
    """Take skills out of the instance and out of what is published, for comparison."""
    if not names:
        return
    source = copy.with_name(copy.name + "-sources") / "centered"
    for name in names:
        shutil.rmtree(source / "skills" / name)
        run([sys.executable, "skills/skill-updates/scripts/skill_sync.py", "remove", name], copy)
    run(["uv", "run", "--quiet", "scripts/build_catalog.py"], source)
    kept = copy / "catalogs" / "centered.json"
    catalog = json.loads(kept.read_text(encoding="utf-8"))
    catalog["skills"] = [entry for entry in catalog["skills"] if entry["name"] not in names]
    kept.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    updates = version(copy / "skills" / "skill-updates" / "SKILL.md")
    commit(copy, f"skills: remove {', '.join(names)}\n\nSkill: skill-updates {updates}", date)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the plans skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--plans", action="store_true", help="add invented plans")
    parser.add_argument("--without", metavar="SKILL", action="append", default=[], choices=("plans",),
                        help="leave the plans skill out altogether, for comparison")
    args = parser.parse_args()

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_copy.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    bare = "plans" in args.without
    try:
        leave_out(copy, ["plans"] if bare else [], "2026-11-20T09:00:00-05:00")
        installed = not bare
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
