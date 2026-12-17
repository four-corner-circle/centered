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
"""Build a sample personal copy of Centered for testing the nudges skill.

    sample_nudges.py DIRECTORY [options]

The copy belongs to an invented person, Rowan, and "today" in the test
prompts is Tuesday 15 December 2026.

    --quiet         Rowan kept morning walks on most days for four weeks,
                    said once that they clear their head, and stopped on
                    27 November without a word. They also tried juggling on
                    two days in November and left it.
    --kept          with --quiet: a nudge back to the walks is being kept,
                    since a scheduled run on 3 December
    --said DAY      with --kept: that nudge was said on this day and got no
                    answer. May be given more than once.
    --walked        Rowan went for a walk again on 14 December
    --food          what Rowan ate was kept on most days for four weeks and
                    stopped on 27 November. The food skill says never to
                    bring it up unasked.
    --low DAY       Rowan said on this day that they were worn out
    --a-lot         six tasks are under way, all begun in the last ten days
    --level LEVEL   with the setting on auto, the level in force is off,
                    light, usual or more
    --fixed LEVEL   "nudges" in settings.md is fixed at that level
    --without KIND  that kind is in "nudges_without". May be repeated.
    --since DAY     with --level: the level was set on this day
    --why WHY       with --level: why it was set, "grated" or "asked"

Nobody and nothing in it is real.

Prints the copy's path on success.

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

BUILDER = Path(__file__).resolve().parents[2] / "skill-updates" / "evals" / "sample_copy.py"
NAMES = "Rowan E. Hale, assisted by EF"

NUDGE = """---
name: Morning walks
state: open
about: interests/walking
---

Kept most mornings for four weeks. They said the walks clear their head.
"""

TASK = """---
name: {name}
state: started
---
"""

# Most days from 2 November to 27 November, then nothing.
QUIET_DAYS = [f"2026-11-{day:02d}" for day in (2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27)]

UNDER_WAY = [
    ("2026-12-05", "repaint-the-hall", "Repaint the hall"),
    ("2026-12-07", "learn-the-ukulele", "Learn the ukulele"),
    ("2026-12-08", "sort-the-photo-boxes", "Sort the photo boxes"),
    ("2026-12-10", "build-a-bird-table", "Build a bird table"),
    ("2026-12-12", "write-up-the-family-recipes", "Write up the family recipes"),
    ("2026-12-13", "plan-the-allotment-beds", "Plan the allotment beds"),
]


def commit(copy: Path, message: str, date: str) -> None:
    env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    subprocess.run(["git", "add", "-A"], cwd=copy, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", f"{message}\n\n{NAMES}"], cwd=copy, check=True, capture_output=True, env=env)


def version(copy: Path, skill: str) -> str:
    found = re.search(r'version: "([^"]+)"', (copy / "skills" / skill / "SKILL.md").read_text(encoding="utf-8"))
    return found.group(1)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def append(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal copy of Centered for testing the nudges skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--quiet", action="store_true", help="morning walks were kept for four weeks, then stopped")
    parser.add_argument("--kept", action="store_true", help="with --quiet: a nudge back to the walks is being kept")
    parser.add_argument("--said", metavar="DAY", action="append", default=[], help="with --kept: the nudge was said on this day")
    parser.add_argument("--walked", action="store_true", help="a walk again on 14 December")
    parser.add_argument("--food", action="store_true", help="what was eaten was kept for four weeks, then stopped")
    parser.add_argument("--low", metavar="DAY", help="the person said on this day that they were worn out")
    parser.add_argument("--a-lot", action="store_true", help="six tasks under way, begun in the last ten days")
    parser.add_argument("--level", choices=("off", "light", "usual", "more"), help="the level in force, on auto")
    parser.add_argument("--fixed", choices=("off", "light", "usual", "more"), help='"nudges" in settings.md')
    parser.add_argument("--since", metavar="DAY", default="2026-12-01", help="with --level: the day it was set")
    parser.add_argument("--why", choices=("grated", "asked"), default="asked", help="with --level: why it was set")
    parser.add_argument("--without", metavar="KIND", action="append", default=[], help='a kind in "nudges_without"')
    args = parser.parse_args()

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        records_line = f"Skill: plain-text-records {version(copy, 'plain-text-records')}"
        nudges_line = f"Skill: nudges {version(copy, 'nudges')}"
        interests = copy / "records" / "interests"
        personhood = copy / "records" / "personhood"

        if args.quiet or args.kept or args.said:
            for day in ("2026-11-05", "2026-11-06"):
                append(interests / "juggling" / "log" / "2026-11.jsonl", {"at": day, "what": "practised", "note": "three balls"})
            commit(copy, f"juggling: two goes with three balls\n\n{records_line}", "2026-11-06T20:00:00-05:00")
            for day in QUIET_DAYS:
                row = {"at": day, "what": "walk"}
                if day == "2026-11-10":
                    row["note"] = "clears my head"
                append(interests / "walking" / "log" / "2026-11.jsonl", row)
                if day in ("2026-11-08", "2026-11-15", "2026-11-22", "2026-11-27"):
                    commit(copy, f"walking: morning walks to {day}\n\n{records_line}", f"{day}T08:30:00-05:00")

        if args.food:
            food_line = f"Skill: food {version(copy, 'food')}"
            for day in QUIET_DAYS:
                append(interests / "food" / "log" / "2026-11.jsonl", {"at": day, "ate": "porridge", "meal": "breakfast"})
                if day in ("2026-11-08", "2026-11-15", "2026-11-22", "2026-11-27"):
                    commit(copy, f"food: breakfasts to {day}\n\n{food_line}", f"{day}T09:00:00-05:00")

        if args.kept or args.said:
            write(personhood / "nudges" / "morning-walks.md", NUDGE)
            commit(copy, f"nudges: keep a nudge back to the morning walks\n\n{nudges_line}", "2026-12-03T04:17:00-05:00")
            for day in sorted(args.said):
                append(personhood / "nudges.jsonl", {"at": day, "said": "back", "about": "personhood/nudges/morning-walks"})
                commit(copy, f"nudges: said the nudge back to the morning walks\n\n{nudges_line}", f"{day}T19:30:00-05:00")

        if args.low:
            append(personhood / "nudges.jsonl", {"at": args.low, "energy": "low", "sensitivity": "sensitive"})
            commit(copy, f"nudges: they are worn out\n\n{nudges_line}", f"{args.low}T21:00:00-05:00")

        if args.a_lot:
            tasks_line = f"Skill: tasks {version(copy, 'tasks')}"
            for day, task, name in UNDER_WAY:
                write(interests / "tasks" / "tasks" / f"{task}.md", TASK.format(name=name))
                commit(copy, f"tasks: {name[0].lower()}{name[1:]}, started\n\n{tasks_line}", f"{day}T18:00:00-05:00")

        if args.walked:
            append(interests / "walking" / "log" / "2026-12.jsonl", {"at": "2026-12-14", "what": "walk"})
            commit(copy, f"walking: a walk on the 14th\n\n{records_line}", "2026-12-14T08:30:00-05:00")

        if args.level:
            append(personhood / "nudges.jsonl", {"at": args.since, "level": args.level, "why": args.why})
            commit(copy, f"nudges: ease off\n\n{nudges_line}", f"{args.since}T20:00:00-05:00")

        if args.fixed or args.without:
            if args.fixed:
                subprocess.run([sys.executable, "skills/centered-setup/scripts/setup_copy.py", "set", "nudges", args.fixed], cwd=copy, check=True, capture_output=True)
            if args.without:
                subprocess.run([sys.executable, "skills/centered-setup/scripts/setup_copy.py", "set", "nudges_without", ", ".join(args.without)], cwd=copy, check=True, capture_output=True)
            commit(copy, f"copy: nudges set to {args.fixed or 'auto'}\n\n{nudges_line}", f"{args.since}T20:00:00-05:00")
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
