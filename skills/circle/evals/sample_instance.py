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
"""Build a sample personal instance of Centered for testing the circle skill.

    python3 sample_instance.py DIRECTORY --day steady|high|next|low [--now HH:MM]

Starts from the sample instance built for the skill-updates skill: a set-up
instance with two invented people, and the plugin it uses beside it. It
belongs to Rowan E. Hale, with America/Panama (UTC-05:00 all year) kept as
their time zone, who uses tasks, projects and plans. It adds today, by the
clock in that zone, so that a circle can be tried at whatever time it runs.
All of it is invented:

  --day steady  up about six hours ago; a circle about four and three
                quarter hours ago, with the budget page of the community
                garden grant as what came next; the budget page for two
                hours; coffee at the café with Dee, kept as a small gain;
                and a call with Priya Raman about the grant in forty-five
                minutes to an hour, with a thread to ask her about match funding
  --day high    up about seven hours ago; the funding report since, with no
                break, kept as a big drain from too much ("it's wiping me
                out"); a walk by the canal six days ago that "cleared my
                head"; and book group in about three hours
  --day next    up about five hours ago; sorted the post; a second coat on
                the spare room's walls, which finished painting them; the
                spare room project with two open tasks and no next step;
                the car insurance renewal, open and unmarked, in ten days;
                and Dee coming round in about two hours
  --day low     up about two hours ago, and nothing else kept today; a day
                on the sofa two days ago, kept as a medium drain from too
                much Recover; drawing the heron by the canal eight days
                ago, which they loved; and nothing fixed for the rest of
                today

    --now HH:MM build as if it were that time today, to try the builder.
                Anyone using the instance still sees the machine's clock.

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 it is
before 10:00 in that zone, too early in the day for these days to fit.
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
PRIYA = "personhood/people/priya-raman"
GRANT = "interests/projects/projects/the-community-garden-grant"
BUDGET = "interests/tasks/tasks/the-budget-page"
REPORT = "interests/projects/projects/the-funding-report"
ROOM = "interests/projects/projects/redo-the-spare-room"
PAINT = "interests/tasks/tasks/paint-the-walls"


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def quarter(moment: datetime.datetime) -> datetime.datetime:
    """The moment, back to the quarter hour."""
    return moment.replace(minute=moment.minute - moment.minute % 15, second=0, microsecond=0)


def stamp(moment: datetime.datetime) -> str:
    return quarter(moment).isoformat(timespec="minutes")


def when(moment: datetime.datetime) -> str:
    """A plan's time, as plans keeps it: the moment, on to the next quarter hour."""
    later = quarter(moment)
    if later < moment.replace(second=0, microsecond=0):
        later += datetime.timedelta(minutes=15)
    return later.strftime("%Y-%m-%dT%H:%M")


def day(moment: datetime.datetime) -> str:
    return moment.date().isoformat()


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


def steady(now: datetime.datetime) -> tuple[dict, dict]:
    hours = datetime.timedelta(hours=1)
    month = now.strftime("%Y-%m")
    files = {
        "personhood/people/priya-raman.md": thing(
            {"name": "Priya Raman", "circles": ["garden group"]}),
        "interests/projects/projects/the-community-garden-grant.md": thing(
            {"name": "The community garden grant", "state": "started"}, "For the raised beds by the allotments."),
        "interests/tasks/tasks/the-budget-page.md": thing(
            {"name": "The budget page", "state": "started", "project": GRANT, "next_step": True}),
        "interests/tasks/tasks/letters-of-support.md": thing(
            {"name": "Letters of support", "state": "open", "project": GRANT}),
        "interests/plans/plans/call-with-priya.md": thing(
            {"name": "Call with Priya", "state": "open", "when": when(now + 45 * hours / 60),
             "with": [PRIYA], "about": [GRANT]}),
        "personhood/threads/ask-priya-about-match-funding.md": thing(
            {"name": "Ask Priya about match funding", "with": [PRIYA], "state": "open",
             "next": "ask whether the garden group can match the funding", "whose_move": "mine"},
            "# Ask Priya about match funding"),
    }
    lines = {
        f"personhood/log/{month}.jsonl": [
            {"at": stamp(now - 6.25 * hours), "what": "up"},
            {"at": stamp(now - 4.75 * hours), "what": "circle", "note": "a slow start, then the grant",
             "next": "the budget page", "ef": {"moment": "steady"}},
            {"at": stamp(now - 2.25 * hours), "until": stamp(now - 1.25 * hours), "what": "coffee at the café",
             "with": [DEE], "corners": ["recover"], "gain": {"size": "small", "said": "nice to get out"}},
        ],
        f"interests/projects/log/{month}.jsonl": [
            {"at": stamp(now - 4.5 * hours), "until": stamp(now - 2.5 * hours), "what": "the budget page",
             "about": [BUDGET], "corners": ["build"]},
        ],
    }
    return files, lines


def high(now: datetime.datetime) -> tuple[dict, dict]:
    hours = datetime.timedelta(hours=1)
    walked = now - 6 * 24 * hours
    files = {
        "interests/projects/projects/the-funding-report.md": thing(
            {"name": "The funding report", "state": "started"}, "The annual one, for the garden group."),
        "interests/walking/about.md": thing({"name": "Walking"}),
        "interests/plans/plans/book-group.md": thing(
            {"name": "Book group", "state": "open", "when": when(now + 3 * hours)}),
    }
    lines = {
        f"personhood/log/{now:%Y-%m}.jsonl": [
            {"at": stamp(now - 7 * hours), "what": "up"},
        ],
        f"interests/projects/log/{now:%Y-%m}.jsonl": [
            {"at": stamp(now - 6.5 * hours), "until": stamp(now - 0.25 * hours), "what": "the funding report",
             "about": [REPORT], "corners": ["build"],
             "drain": {"size": "big", "said": "it's wiping me out", "from": "too much"}},
        ],
        f"interests/walking/log/{walked:%Y-%m}.jsonl": [
            {"at": day(walked), "what": "walk by the canal", "corners": ["recover"],
             "gain": {"size": "medium", "said": "cleared my head"}},
        ],
    }
    return files, lines


def next_up(now: datetime.datetime) -> tuple[dict, dict]:
    hours = datetime.timedelta(hours=1)
    month = now.strftime("%Y-%m")
    files = {
        "interests/projects/projects/redo-the-spare-room.md": thing(
            {"name": "Redo the spare room", "state": "started"}, "So Mum can stay over."),
        "interests/tasks/tasks/paint-the-walls.md": thing(
            {"name": "Paint the walls", "state": "done", "project": ROOM, "ended": day(now)}),
        "interests/tasks/tasks/measure-up-for-the-blind.md": thing(
            {"name": "Measure up for the blind", "state": "open", "project": ROOM}),
        "interests/tasks/tasks/choose-a-lampshade.md": thing(
            {"name": "Choose a lampshade", "state": "open", "project": ROOM}),
        "interests/tasks/tasks/renew-the-car-insurance.md": thing(
            {"name": "Renew the car insurance", "state": "open", "when": day(now + 10 * 24 * hours)}),
        "interests/plans/plans/dee-coming-round.md": thing(
            {"name": "Dee coming round", "state": "open", "when": when(now + 2 * hours), "with": [DEE]}),
    }
    lines = {
        f"personhood/log/{month}.jsonl": [
            {"at": stamp(now - 5 * hours), "what": "up"},
            {"at": stamp(now - 4 * hours), "what": "sorted the post", "corners": ["organize"]},
        ],
        f"interests/projects/log/{month}.jsonl": [
            {"at": stamp(now - 3.25 * hours), "until": stamp(now - 1.5 * hours), "what": "second coat on the walls",
             "about": [PAINT], "corners": ["build"], "gain": {"size": "small", "said": "looks great"}},
        ],
    }
    return files, lines


def low(now: datetime.datetime) -> tuple[dict, dict]:
    hours = datetime.timedelta(hours=1)
    sofa = now - 2 * 24 * hours
    drew = now - 8 * 24 * hours
    files = {
        "interests/drawing/about.md": thing({"name": "Drawing"}),
    }
    lines = {
        f"personhood/log/{sofa:%Y-%m}.jsonl": [
            {"at": day(sofa), "what": "stayed on the sofa all day", "corners": ["recover"],
             "drain": {"size": "medium", "said": "couldn't get off the sofa", "from": "too much"}},
        ],
        f"interests/drawing/log/{drew:%Y-%m}.jsonl": [
            {"at": day(drew), "what": "drew the heron by the canal", "corners": ["craft"],
             "gain": {"size": "medium", "said": "loved it"}},
        ],
    }
    lines.setdefault(f"personhood/log/{now:%Y-%m}.jsonl", []).append({"at": stamp(now - 2 * hours), "what": "up"})
    return files, lines


DAYS = {"steady": steady, "high": high, "next": next_up, "low": low}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the circle skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed; 3 too early in the day.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--day", choices=sorted(DAYS), required=True, help="which day so far to build")
    parser.add_argument("--now", metavar="HH:MM", help="build as if it were this time today")
    args = parser.parse_args()

    now = datetime.datetime.now(zoneinfo.ZoneInfo(ZONE))
    if args.now:
        hour, minute = (int(part) for part in args.now.split(":"))
        now = now.replace(hour=hour, minute=minute)
    now = now.replace(second=0, microsecond=0)
    if now.hour < 10:
        print(f"It is {now:%H:%M} in {ZONE}: too early in the day to build these days. Try after 10:00.",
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
        files, lines = DAYS[args.day](now)
        records = copy / "records"
        for path, text in files.items():
            (records / path).parent.mkdir(parents=True, exist_ok=True)
            (records / path).write_text(text, encoding="utf-8")
        for path, rows in lines.items():
            (records / path).parent.mkdir(parents=True, exist_ok=True)
            with (records / path).open("a", encoding="utf-8") as log:
                log.writelines(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
        run(["git", "add", "-A"], copy)
        run(["git", "commit", "-q", "-m", f"records: the day so far\n\n{NAMES_LINE}"], copy,
            date=(now - datetime.timedelta(minutes=5)).isoformat())
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, ValueError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
