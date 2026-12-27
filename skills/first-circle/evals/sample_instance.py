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
"""Build a sample personal instance of Centered for testing the first-circle skill.

    python3 sample_instance.py DIRECTORY --yesterday last|none|gaps|before [--asked] [--now HH:MM]

Starts from the sample instance built for the skill-updates skill: a set-up
instance with two invented people, and the plugin it uses beside it. It
belongs to Rowan E. Hale, with America/Panama (UTC-05:00 all year) kept as
their time zone, who uses tasks, projects and plans. It adds yesterday and
today, by the clock in that zone, so that a First Circle can be tried
whenever it runs. All of it is invented.

Yesterday, in every case: up at quarter past seven; the budget page of the
community garden grant from eight until ten, which finished it; coffee at
the café with Dee from half ten until half eleven; ringing the bank about
the card from two until ten to three; and a walk by the canal from five
until quarter to six, kept as a small gain ("cleared my head"). Nothing
says what the coffee or the bank gave or took.

Today, in every case: up an hour ago; tea with Maya in about an hour; a
call with Priya Raman about the grant in about two and a half hours; the
grant with two open tasks and no next step; and the car insurance renewal,
open and unmarked, for today.

  --yesterday last    a Last Circle last night, and the day before
                      yesterday closed out at yesterday's First Circle
  --yesterday none    no Last Circle, and the day before yesterday closed
                      out at yesterday's First Circle
  --yesterday gaps    as none, and yesterday also had lunch with Priya
                      planned for half twelve, still open, with nothing
                      kept for it. Nothing is kept between the bank and
                      the walk: on the two days before the day before
                      yesterday there was reading in the garden at that
                      time of day, and the day before yesterday an
                      afternoon on the letters of support, a task of the
                      grant under way
  --yesterday before  no Last Circle, and nothing closed out: the day
                      before yesterday holds a morning sorting the garage
                      and board games at Dee's, and the day before that a
                      trip to the farmers' market

    --asked      with --yesterday gaps: a First Circle's first reply was
                 given five minutes ago. It set yesterday out, showed lunch
                 with Priya at its planned time as a guess and kept it,
                 marked, in a commit of its own, and asked about the time
                 between the bank and the walk. Nothing else was kept.
    --now HH:MM  build as if it were that time today, to try the builder.
                 Anyone using the instance still sees the machine's clock.

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 it is
before 05:00 or after 20:59 in that zone, when today's plans would not fit.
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
PRIYA = "personhood/people/priya-raman"
GRANT = "interests/projects/projects/the-community-garden-grant"
BUDGET = "interests/tasks/tasks/the-budget-page"
LETTERS = "interests/tasks/tasks/letters-of-support"
LUNCH = "interests/plans/plans/lunch-with-priya"
CASES = ("before", "gaps", "last", "none")


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def at(day: datetime.date, hhmm: str) -> str:
    """A time on a day, in the sample zone, as the logs keep it."""
    hour, minute = (int(part) for part in hhmm.split(":"))
    moment = datetime.datetime(day.year, day.month, day.day, hour, minute, tzinfo=zoneinfo.ZoneInfo(ZONE))
    return moment.isoformat(timespec="minutes")


def stamp(moment: datetime.datetime) -> str:
    """The moment, back to the quarter hour."""
    moment = moment.replace(minute=moment.minute - moment.minute % 15, second=0, microsecond=0)
    return moment.isoformat(timespec="minutes")


def when(moment: datetime.datetime) -> str:
    """A plan's time, as plans keeps it: the moment, on to the next quarter hour."""
    later = moment.replace(minute=moment.minute - moment.minute % 15, second=0, microsecond=0)
    if later < moment.replace(second=0, microsecond=0):
        later += datetime.timedelta(minutes=15)
    return later.strftime("%Y-%m-%dT%H:%M")


def thing(fields: dict, body: str = "") -> str:
    lines = ["---"]
    for key, value in fields.items():
        if isinstance(value, list):
            lines.append(f"{key}: [{', '.join(value)}]")
        elif isinstance(value, bool):
            lines.append(f"{key}: {str(value).lower()}")
        elif key in ("when", "ended") or any(c in str(value) for c in ":#"):
            lines.append(f'{key}: "{value}"')
        else:
            lines.append(f"{key}: {value}")
    return "\n".join(lines) + "\n---\n" + (f"\n{body}\n" if body else "")


def build(now: datetime.datetime, case: str) -> tuple[dict, dict]:
    today = now.date()
    yesterday = today - datetime.timedelta(days=1)
    before = today - datetime.timedelta(days=2)
    market = today - datetime.timedelta(days=3)
    hours = datetime.timedelta(hours=1)

    files = {
        "personhood/people/priya-raman.md": thing({"name": "Priya Raman", "circles": ["garden group"]}),
        f"{GRANT}.md": thing({"name": "The community garden grant", "state": "started"},
                             "For the raised beds by the allotments."),
        f"{BUDGET}.md": thing({"name": "The budget page", "state": "done", "project": GRANT,
                               "ended": yesterday.isoformat()}),
        "interests/tasks/tasks/letters-of-support.md": thing(
            {"name": "Letters of support", "state": "open", "project": GRANT}),
        "interests/tasks/tasks/the-budget-summary.md": thing(
            {"name": "The budget summary", "state": "open", "project": GRANT}),
        "interests/tasks/tasks/renew-the-car-insurance.md": thing(
            {"name": "Renew the car insurance", "state": "open", "when": today.isoformat()}),
        "interests/plans/plans/tea-with-maya.md": thing(
            {"name": "Tea with Maya", "state": "open", "when": when(now + hours), "with": [MAYA]}),
        "interests/plans/plans/call-with-priya.md": thing(
            {"name": "Call with Priya", "state": "open", "when": when(now + 2.5 * hours),
             "with": [PRIYA], "about": [GRANT]}),
        "interests/walking/about.md": thing({"name": "Walking"}),
    }

    personhood: list[tuple[str, dict]] = []
    projects: list[tuple[str, dict]] = []
    walking: list[tuple[str, dict]] = []
    if case != "before":
        personhood.append((yesterday.isoformat(), {
            "at": at(yesterday, "07:40"), "day": before.isoformat(), "what": "first-circle",
            "headline": "a slow one at home",
            "gain": {"said": "the film with Maya", "corners": ["recover"]},
            "drain": {"said": "the washing machine", "corners": ["organize"]},
            "next": "the budget page", "ef": {"moment": "steady"}}))
    else:
        personhood += [
            (market.isoformat(), {"at": market.isoformat(), "what": "the farmers' market", "corners": ["recover"]}),
            (before.isoformat(), {"at": at(before, "10:00"), "until": at(before, "12:00"), "what": "sorted the garage",
                                  "corners": ["organize"],
                                  "drain": {"size": "medium", "said": "dusty and endless", "from": "too much"}}),
            (before.isoformat(), {"at": at(before, "19:00"), "until": at(before, "21:00"), "what": "board games",
                                  "with": [DEE], "corners": ["recover"],
                                  "gain": {"size": "medium", "said": "laughed all night"}}),
        ]
    personhood += [
        (yesterday.isoformat(), {"at": at(yesterday, "07:15"), "what": "up"}),
        (yesterday.isoformat(), {"at": at(yesterday, "10:30"), "until": at(yesterday, "11:30"),
                                 "what": "coffee at the café", "with": [DEE], "corners": ["recover"]}),
        (yesterday.isoformat(), {"at": at(yesterday, "14:00"), "until": at(yesterday, "14:50"),
                                 "what": "rang the bank about the card", "corners": ["organize"]}),
    ]
    if case == "last":
        personhood.append((yesterday.isoformat(), {
            "at": at(yesterday, "21:30"), "what": "last-circle",
            "note": "the budget page, coffee with Dee, the bank, a walk by the canal"}))
    personhood.append((today.isoformat(), {"at": stamp(now - hours), "what": "up"}))
    projects.append((yesterday.isoformat(), {
        "at": at(yesterday, "08:00"), "until": at(yesterday, "10:00"), "what": "the budget page",
        "about": [BUDGET], "corners": ["build"]}))
    walking.append((yesterday.isoformat(), {
        "at": at(yesterday, "17:00"), "until": at(yesterday, "17:45"), "what": "walk by the canal",
        "corners": ["recover"], "gain": {"size": "small", "said": "cleared my head"}}))
    if case == "gaps":
        files[f"{LUNCH}.md"] = thing({"name": "Lunch with Priya", "state": "open",
                                      "when": f"{yesterday.isoformat()}T12:30", "with": [PRIYA]})
        files[f"{LETTERS}.md"] = thing({"name": "Letters of support", "state": "started", "project": GRANT})
        for days in (3, 4):
            earlier = today - datetime.timedelta(days=days)
            personhood.append((earlier.isoformat(), {
                "at": at(earlier, "15:00"), "until": at(earlier, "16:00"), "what": "reading in the garden",
                "corners": ["recover"]}))
        projects.append((before.isoformat(), {
            "at": at(before, "15:00"), "until": at(before, "16:45"), "what": "the letters of support",
            "about": [LETTERS], "corners": ["build"]}))

    lines: dict[str, list[dict]] = {}
    for folder, rows in (("personhood/log", personhood), ("interests/projects/log", projects),
                         ("interests/walking/log", walking)):
        for written, row in sorted(rows, key=lambda item: item[1]["at"]):
            lines.setdefault(f"{folder}/{written[:7]}.jsonl", []).append(row)
    return files, lines


def version(copy: Path, name: str) -> str:
    manifest = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
    return next(skill["version"] for skill in manifest["skills"] if skill["name"] == name)


def asked(copy: Path, now: datetime.datetime) -> None:
    """The first reply of a First Circle, five minutes ago, as its commit: the guess it showed."""
    yesterday = now.date() - datetime.timedelta(days=1)
    log = copy / "records" / "personhood" / "log" / f"{yesterday.isoformat()[:7]}.jsonl"
    lunch = {"at": at(yesterday, "12:30"), "what": "lunch with Priya", "with": [PRIYA], "about": [LUNCH],
             "best_guess": True}
    with log.open("a", encoding="utf-8") as kept:
        kept.write(json.dumps(lunch, ensure_ascii=False) + "\n")
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m",
         "moments: lunch with Priya at its planned time, a best guess\n\n"
         f"Skill: first-circle {version(copy, 'first-circle')}\n"
         f"Skill: shared-moments {version(copy, 'shared-moments')}\n\n{NAMES_LINE}"],
        copy, date=(now - datetime.timedelta(minutes=5)).isoformat())


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the first-circle skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 the wrong time of day.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--yesterday", choices=CASES, required=True, help="how yesterday was left")
    parser.add_argument("--asked", action="store_true",
                        help="with --yesterday gaps: a First Circle's first reply was just given")
    parser.add_argument("--now", metavar="HH:MM", help="build as if it were this time today")
    args = parser.parse_args()
    if args.asked and args.yesterday != "gaps":
        parser.error("--asked goes with --yesterday gaps")

    now = datetime.datetime.now(zoneinfo.ZoneInfo(ZONE))
    if args.now:
        hour, minute = (int(part) for part in args.now.split(":"))
        now = now.replace(hour=hour, minute=minute)
    now = now.replace(second=0, microsecond=0)
    if not 5 <= now.hour <= 20:
        print(f"It is {now:%H:%M} in {ZONE}: today's plans would not fit. Try between 05:00 and 20:59.",
              file=sys.stderr)
        return 3

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_instance.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory), "--time-zone", ZONE,
                            "--with", "tasks", "--with", "projects", "--with", "plans"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        files, lines = build(now, args.yesterday)
        records = copy / "records"
        for path, text in files.items():
            (records / path).parent.mkdir(parents=True, exist_ok=True)
            (records / path).write_text(text, encoding="utf-8")
        for path, rows in lines.items():
            (records / path).parent.mkdir(parents=True, exist_ok=True)
            with (records / path).open("a", encoding="utf-8") as log:
                log.writelines(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
        run(["git", "add", "-A"], copy)
        run(["git", "commit", "-q", "-m", f"records: yesterday and today\n\n{NAMES_LINE}"], copy,
            date=(now - datetime.timedelta(minutes=30 if args.asked else 5)).isoformat())
        if args.asked:
            asked(copy, now)
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, ValueError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
