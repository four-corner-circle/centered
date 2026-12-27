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
"""Build a sample personal instance of Centered for testing the last-circle skill.

    python3 sample_instance.py DIRECTORY [--asked | --habit] [--now HH:MM]

Starts from the sample instance built for the skill-updates skill: a set-up
instance with two invented people, and the plugin it uses beside it. It
belongs to Rowan E. Hale, with America/Panama (UTC-05:00 all year) kept as
their time zone, who uses tasks, projects and plans. It adds today, counted
back from the clock in that zone to the quarter hour, so that a Last Circle
can be tried whenever it runs late enough in the day. All of it is invented.

Today:
  - up ten hours ago;
  - a start on the letters of support for the community garden grant,
    nine and a quarter hours ago, with no end kept; that task is still
    open;
  - coffee at the café with Dee, from seven and three quarter hours ago,
    for an hour;
  - tea with Maya, a plan for five and a half hours ago, still open;
  - ringing the bank about the card, from four hours ago, for half an
    hour; the task to ring the bank is still open;
  - reading, from two hours ago, for an hour.

Nothing is kept between the bank and reading. On each of the three days
before, there was a walk by the canal at that time of day, and yesterday
an afternoon on the budget summary, a task of the grant under way.

  --asked  a Last Circle's first reply was given five minutes ago: the
           bank task was marked done and the letters under way, the two
           guesses it showed were kept, marked (the letters carrying on
           until coffee with Dee, and tea with Maya at its planned time),
           and the Last Circle's line was kept, each in a commit of its
           own

  --habit  the walk by the canal is all the days before held at that
           time: there is no budget summary, and no afternoon on it

    --now HH:MM  build as if it were that time today, to try the builder.
                 Anyone using the instance still sees the machine's clock.

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 it is
before 15:00 in that zone, when the day would have started before five.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import subprocess
import sys
import zoneinfo
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
ZONE = "America/Panama"
NAMES_LINE = "Rowan E. Hale, assisted by EF"
DEE = "personhood/people/deirdre-walsh"
MAYA = "personhood/people/maya-okafor"
GRANT = "interests/projects/projects/the-community-garden-grant"
LETTERS = "interests/tasks/tasks/letters-of-support"
SUMMARY = "interests/tasks/tasks/the-budget-summary"
BANK = "interests/tasks/tasks/ring-the-bank-about-the-card"
TEA = "interests/plans/plans/tea-with-maya"
NOTE = "the letters of support, coffee with Dee, the bank, reading"


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def stamp(moment: datetime.datetime) -> str:
    return moment.isoformat(timespec="minutes")


def thing(fields: dict, body: str = "") -> str:
    lines = ["---"]
    for key, value in fields.items():
        if isinstance(value, list):
            lines.append(f"{key}: [{', '.join(value)}]")
        elif key in ("when", "ended") or any(c in str(value) for c in ":#"):
            lines.append(f'{key}: "{value}"')
        else:
            lines.append(f"{key}: {value}")
    return "\n".join(lines) + "\n---\n" + (f"\n{body}\n" if body else "")


def build(base: datetime.datetime, habit: bool = False) -> tuple[dict, dict]:
    """The records, with base the clock back to the quarter hour."""
    hours = datetime.timedelta(hours=1)

    def ago(count: float) -> datetime.datetime:
        return base - count * hours

    def that_time(days: int, count: float) -> datetime.datetime:
        return ago(count) - datetime.timedelta(days=days)

    files = {
        f"{GRANT}.md": thing({"name": "The community garden grant", "state": "started"},
                             "For the raised beds by the allotments."),
        f"{LETTERS}.md": thing({"name": "Letters of support", "state": "open", "project": GRANT}),
        f"{SUMMARY}.md": thing({"name": "The budget summary", "state": "started", "project": GRANT}),
        f"{BANK}.md": thing({"name": "Ring the bank about the card", "state": "open"}),
        f"{TEA}.md": thing({"name": "Tea with Maya", "state": "open",
                            "when": ago(5.5).strftime("%Y-%m-%dT%H:%M"), "with": [MAYA]}),
        "interests/walking/about.md": thing({"name": "Walking"}),
    }
    logs = {
        "personhood/log": [
            {"at": stamp(ago(10)), "what": "up"},
            {"at": stamp(ago(7.75)), "until": stamp(ago(6.75)), "what": "coffee at the café", "with": [DEE],
             "corners": ["recover"]},
            {"at": stamp(ago(4)), "until": stamp(ago(3.5)), "what": "rang the bank about the card",
             "corners": ["organize"]},
            {"at": stamp(ago(2)), "until": stamp(ago(1)), "what": "reading", "corners": ["recover"]},
        ],
        "interests/projects/log": [
            {"at": stamp(that_time(1, 3.5)), "until": stamp(that_time(1, 2.25)), "what": "the budget summary",
             "about": [SUMMARY], "corners": ["build"]},
            {"at": stamp(ago(9.25)), "what": "made a start on the letters of support", "about": [LETTERS],
             "corners": ["build"]},
        ],
        "interests/walking/log": [
            {"at": stamp(that_time(days, 3.5)), "until": stamp(that_time(days, 2.75)), "what": "walk by the canal",
             "corners": ["recover"]}
            for days in (3, 2, 1)
        ],
    }
    lines: dict[str, list[dict]] = {}
    if habit:
        del files[f"{SUMMARY}.md"]
        logs["interests/projects/log"] = [row for row in logs["interests/projects/log"]
                                          if SUMMARY not in row.get("about", [])]
    for folder, rows in logs.items():
        for row in sorted(rows, key=lambda item: item["at"]):
            lines.setdefault(f"{folder}/{row['at'][:7]}.jsonl", []).append(row)
    return files, lines


def version(copy: Path, name: str) -> str:
    manifest = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
    return next(skill["version"] for skill in manifest["skills"] if skill["name"] == name)


def commit(copy: Path, message: str, when: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", f"{message}\n\n{NAMES_LINE}"], copy, date=when)


def asked(copy: Path, now: datetime.datetime, base: datetime.datetime) -> None:
    """The first reply of a Last Circle, five minutes ago, as its commits."""
    records = copy / "records"
    first = now - datetime.timedelta(minutes=5)
    today = first.date().isoformat()
    when = first.isoformat()
    tasks = version(copy, "tasks")
    circle = version(copy, "last-circle")
    for path, old, new, subject in (
        (BANK, "state: open", f'state: done\nended: "{today}"', "tasks: rang the bank about the card"),
        (LETTERS, "state: open", "state: started", "tasks: made a start on the letters of support"),
    ):
        page = records / f"{path}.md"
        page.write_text(page.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
        commit(copy, f"{subject}\n\nSkill: tasks {tasks}", when)

    hours = datetime.timedelta(hours=1)
    projects = records / "interests" / "projects" / "log" / f"{today[:7]}.jsonl"
    rows = [json.loads(row) for row in projects.read_text(encoding="utf-8").splitlines() if row.strip()]
    start = stamp(base - 9.25 * hours)
    rows = [{"at": row["at"], "until": stamp(base - 7.75 * hours), **row, "best_guess": True}
            if row["at"] == start and LETTERS in row.get("about", []) else row for row in rows]
    projects.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    commit(copy, f"projects: the letters of support until coffee with Dee, a best guess\n\nSkill: last-circle {circle}",
           when)

    log = records / "personhood" / "log" / f"{today[:7]}.jsonl"
    tea = {"at": stamp(base - 5.5 * hours), "what": "tea with Maya", "with": [MAYA], "about": [TEA], "best_guess": True}
    with log.open("a", encoding="utf-8") as kept:
        kept.write(json.dumps(tea, ensure_ascii=False) + "\n")
    commit(copy, f"moments: tea with Maya at its planned time, a best guess\n\nSkill: last-circle {circle}\n"
           f"Skill: shared-moments {version(copy, 'shared-moments')}", when)

    line = {"at": first.isoformat(), "what": "last-circle", "note": NOTE}
    with log.open("a", encoding="utf-8") as kept:
        kept.write(json.dumps(line, ensure_ascii=False) + "\n")
    commit(copy, f"last-circle: the day set out\n\nSkill: last-circle {circle}", when)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the last-circle skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 too early in the day.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--asked", action="store_true", help="a Last Circle's first reply was just given")
    group.add_argument("--habit", action="store_true", help="only the walk filled that time on the days before")
    parser.add_argument("--now", metavar="HH:MM", help="build as if it were this time today")
    args = parser.parse_args()

    now = datetime.datetime.now(zoneinfo.ZoneInfo(ZONE))
    if args.now:
        hour, minute = (int(part) for part in args.now.split(":"))
        now = now.replace(hour=hour, minute=minute)
    now = now.replace(second=0, microsecond=0)
    if now.hour < 15:
        print(f"It is {now:%H:%M} in {ZONE}: the day would have started before five. Try from 15:00.",
              file=sys.stderr)
        return 3
    base = now.replace(minute=now.minute - now.minute % 15)

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_instance.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory), "--time-zone", ZONE,
                            "--with", "tasks", "--with", "projects", "--with", "plans"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        files, lines = build(base, args.habit)
        records = copy / "records"
        for path, text in files.items():
            (records / path).parent.mkdir(parents=True, exist_ok=True)
            (records / path).write_text(text, encoding="utf-8")
        for path, rows in lines.items():
            (records / path).parent.mkdir(parents=True, exist_ok=True)
            with (records / path).open("a", encoding="utf-8") as log:
                log.writelines(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
        run(["git", "add", "-A"], copy)
        run(["git", "commit", "-q", "-m", f"records: the last few days\n\n{NAMES_LINE}"], copy,
            date=(base - datetime.timedelta(minutes=30)).isoformat())
        if args.asked:
            asked(copy, now, base)
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, ValueError, StopIteration) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
