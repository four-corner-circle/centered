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
"""Build a sample personal copy of Centered for testing the tasks skill.

    python3 sample_copy.py DIRECTORY [--tasks] [--bare] [--centered PATH]

Starts from the sample copy that Centered builds for its skill-updates
skill: a set-up copy holding the core skills and two invented people, with
stand-ins for the published repositories beside it. This repository's
skills are added to the stand-in for centered-interests, without their
test prompts, and the tasks skill is installed from there the way a real
copy would receive it.

    --tasks     adds ten invented tasks still open and one that is done
    --bare      leaves the tasks skill out altogether, for comparison. With
                --tasks, the same things to do are written the way Centered
                keeps them when no skill for them is installed.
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

# id, name, when, state, ended, the area Centered files it under with no tasks skill
TASKS = [
    ("ring-the-plumber-about-the-boiler", "Ring the plumber about the boiler", None, "open", None, "home"),
    ("put-up-curtains-in-the-spare-room", "Put up curtains in the spare room", None, "open", None, "home"),
    ("book-the-car-in-for-its-service", "Book the car in for its service", "2026-12-10", "open", None, "car"),
    ("renew-my-passport", "Renew my passport", "2027-06", "open", None, "paperwork"),
    ("buy-a-bike-light", "Buy a bike light", None, "open", None, "bike"),
    ("cancel-the-gym-membership", "Cancel the gym membership", "2026-12-31", "open", None, "paperwork"),
    ("descale-the-kettle", "Descale the kettle", None, "open", None, "home"),
    ("sort-the-box-of-cables", "Sort the box of cables", None, "open", None, "home"),
    ("return-the-library-books", "Return the library books", "2026-12-19", "open", None, "errands"),
    ("find-a-new-dentist", "Find a new dentist", None, "open", None, "health"),
    ("order-printer-ink", "Order printer ink", None, "done", "2026-12-08", "home"),
]
DATES = ["2026-11-12T08:10:00-05:00", "2026-11-19T21:30:00-05:00", "2026-11-27T12:05:00-05:00",
         "2026-12-01T19:40:00-05:00", "2026-12-03T09:15:00-05:00", "2026-12-04T18:00:00-05:00",
         "2026-12-06T10:20:00-05:00", "2026-12-06T10:21:00-05:00", "2026-12-07T16:45:00-05:00",
         "2026-12-09T07:55:00-05:00", "2026-12-02T13:00:00-05:00"]


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def commit(copy: Path, message: str, date: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", message], copy, date=date)


def version(skill_md: Path) -> str:
    return re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")).group(1)


def task_file(name: str, when: str | None, state: str, ended: str | None) -> str:
    lines = ["---", f"name: {name}", f"state: {state}"]
    if when:
        lines.append(f'when: "{when}"')
    if ended:
        lines.append(f'ended: "{ended}"')
    return "\n".join(lines + ["---", ""])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal copy of Centered for testing the tasks skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 no checkout of Centered was found.",
    )
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--tasks", action="store_true", help="add invented tasks")
    parser.add_argument("--bare", action="store_true", help="leave the tasks skill out, for comparison")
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
    try:
        if not args.bare:
            source = copy.with_name(copy.name + "-sources") / "centered-interests"
            for skill_md in sorted((REPO / "skills").glob("*/SKILL.md")):
                shutil.copytree(skill_md.parent, source / "skills" / skill_md.parent.name,
                                ignore=shutil.ignore_patterns("evals", "__pycache__"))
            run(["uv", "run", "--quiet", "scripts/build_catalog.py"], source)
            run([sys.executable, "skills/skill-updates/scripts/skill_sync.py", "add", "tasks"], copy)
            finder = version(copy / "skills" / "skill-finder" / "SKILL.md")
            commit(copy, f"skills: add tasks from centered-interests\n\nSkill: skill-finder {finder}",
                   "2026-11-12T08:09:00-05:00")
        if args.tasks:
            records = version(copy / "skills" / "plain-text-records" / "SKILL.md")
            if args.bare:
                capture = version(copy / "skills" / "everyday-capture" / "SKILL.md")
                skill_lines = f"Skill: everyday-capture {capture}\nSkill: plain-text-records {records}"
            else:
                tasks = version(copy / "skills" / "tasks" / "SKILL.md")
                skill_lines = f"Skill: tasks {tasks}\nSkill: plain-text-records {records}"
            for (task_id, name, when, state, ended, area), date in zip(TASKS, DATES):
                if args.bare:
                    path = copy / "records" / "interests" / area / "plans" / f"{task_id}.md"
                    title = f"{area}: {name[0].lower()}{name[1:]}"
                    text = task_file(name, when, state, None)
                else:
                    path = copy / "records" / "interests" / "tasks" / "tasks" / f"{task_id}.md"
                    title = f"tasks: {name[0].lower()}{name[1:]}"
                    text = task_file(name, when, state, ended)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                commit(copy, f"{title}\n\n{skill_lines}", date)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
