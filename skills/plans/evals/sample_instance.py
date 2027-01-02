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

    python3 sample_instance.py DIRECTORY [--plans [--others] | --further | --to-book] [--without plans]

Starts from the sample instance built for the skill-updates skill: a set-up
instance with two invented people, and the plugin it uses beside it.

    --plans     adds ten invented plans, as they stand on 15 December 2026:
                six still to come, one of them not settled yet; two whose
                day has passed with nothing said since; one that happened;
                and one put off with no new day
    --others    with those, two days in Dee's life are on her record: an
                operation on 21 December 2026, and her son's wedding, which
                was on 20 December 2025
    --further   with no plans at all, the one day still to come is in Dee's
                life: she is moving in March 2027, with no day yet
    --to-book   with no other plans, Dee is coming round on 19 December 2026,
                and there are three tasks: the dentist to book before the
                end of January, library books to take back, whose day has
                passed, and a box of cables to sort, with no day
    --without   leaves the plans skill out altogether, for comparison: the
                plugin does not carry it. Without this, the person uses plans

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
NAMES_LINE = "Rowan E. Hale, assisted by EF"
MAYA = "personhood/people/maya-okafor"
DEE = "personhood/people/deirdre-walsh"
DAYS = """dates:
  - date: "2025-12-20"
    what: Callum's wedding
    once: true
  - date: "2026-12-21"
    what: knee operation (sensitive)
    once: true
"""

MOVING = """dates:
  - date: "2027-03"
    what: moving to a flat by the sea
    once: true
"""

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

# With --to-book: where it is kept, fields, body, the day it was mentioned
TO_BOOK = [
    ("tasks/tasks/sort-the-box-of-cables", {"name": "Sort the box of cables", "state": "open"},
     "", "2026-12-06T10:21:00-05:00"),
    ("tasks/tasks/take-the-library-books-back",
     {"name": "Take the library books back", "state": "open", "when": "2026-12-11"}, "", "2026-12-07T08:15:00-05:00"),
    ("plans/plans/dee-coming-round", {"name": "Dee coming round", "state": "open", "when": "2026-12-19", "with": [DEE]},
     "", "2026-12-07T16:45:00-05:00"),
    ("tasks/tasks/book-the-dentist", {"name": "Book the dentist", "state": "open", "when": "2027-01"},
     "Before the end of January.", "2026-12-14T18:30:00-05:00"),
]


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def commit(copy: Path, message: str, date: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", f"{message}\n\n{NAMES_LINE}"], copy, date=date)


def version(skill: str) -> str:
    text = (REPO / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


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
        description="Build a sample personal instance of Centered for testing the plans skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--plans", action="store_true", help="add invented plans")
    parser.add_argument("--others", action="store_true", help="with those, add two days in the life of someone they know")
    parser.add_argument("--further", action="store_true", help="with no plans, add a move in March in the life of someone "
                                                            "they know")
    parser.add_argument("--to-book", action="store_true", help="with one plan, add three tasks, one of them with a last day")
    parser.add_argument("--without", metavar="SKILL", action="append", default=[], choices=("plans",),
                        help="leave the plans skill out altogether, for comparison")
    args = parser.parse_args()

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_instance.py"
    bare = "plans" in args.without
    built = subprocess.run([sys.executable, str(builder), str(args.directory), "--without" if bare else "--with", "plans",
                            *(["--with", "tasks"] if args.to_book else [])], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        installed = not bare
        if args.plans:
            records = version("plain-text-records")
            name = "plans" if installed else "everyday-capture"
            skill_line = f"Skill: {name} {version(name)}"
            folder = copy / "records" / "interests" / "plans" / ("plans" if installed else "")
            folder.mkdir(parents=True, exist_ok=True)
            for plan_id, fields, body, date in sorted(PLANS, key=lambda plan: plan[3]):
                if not installed:  # without the skill there is no shape: a name, a day and plain words
                    said = {key: fields[key] for key in ("name", "when") if key in fields}
                    body = " ".join(filter(None, [body, f"State: {fields['state']}." if fields["state"] != "open" else ""]))
                    fields = said
                (folder / f"{plan_id}.md").write_text(thing(fields, body), encoding="utf-8")
                commit(copy, f"plans: {fields['name']}\n\n{skill_line}\nSkill: plain-text-records {records}", date)
        for path, fields, body, date in TO_BOOK if args.to_book else ():
            page, area = copy / "records" / "interests" / f"{path}.md", path.split("/")[0]
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(thing(fields, body), encoding="utf-8")
            commit(copy, f"{area}: {fields['name']}\n\nSkill: {area} {version(area)}", date)
        for asked, days, said in ((args.others, DAYS, "Dee's operation is on the 21st"),
                                  (args.further, MOVING, "Dee is moving in March")):
            if asked:
                page = copy / "records" / f"{DEE}.md"
                top, body = page.read_text(encoding="utf-8")[4:].split("---\n", 1)
                page.write_text(f"---\n{top}{days}---\n{body}", encoding="utf-8")
                commit(copy, f"people: {said}\n\nSkill: people {version('people')}", "2026-12-12T09:00:00-05:00")
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
