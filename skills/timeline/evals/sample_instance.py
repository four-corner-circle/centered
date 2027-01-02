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
"""Build a sample personal instance of Centered for testing the timeline skill.

    python3 sample_instance.py DIRECTORY [--plans] [--november] [--calendar [--on]]

Starts from the sample instance built for the skill-updates skill: a set-up
instance with two invented people, and the plugin it uses beside it. It
belongs to Rowan E. Hale, whose time zone is UTC-05:00, and who uses the
skills that keep what follows. It adds, all invented:

  - Saturday 12 December 2026 in several skills: home, the walk to the
    canal lock and back (locations), the walk with Maya (the personhood
    log), chips at the lock (food) and a blood pressure reading
    (body-readings);
  - a project, "Redo the spare room", with a task, "Paint the walls", and
    time on them in the projects log this month: 2 hours on the 1st,
    19:00 to 20:00 on the 3rd, kept as a marked best guess, 13:00 to 15:30
    on the 5th on the task, and a line with no time on the 9th; 3 hours in
    November; and a meeting with the decorator on the 10th, 10:00 to
    11:00, about the project;
  - plans: the dentist on Thursday 17 December at 09:00, and Dee coming
    round on the 19th.

    --plans     adds four more plans: a week in Lisbon, from Monday 4 to
                Sunday 10 January 2027; choosing tiles with Maya on
                8 December, 10:00 to 12:00, about the project, which was
                called off; the plasterer on the 18th, 09:00 to 12:00,
                about the project, still to come; and helping Dee move in
                March 2027, with no day yet
    --november  adds a week in Leeds, planned for 14 to 20 November, from which
                Rowan came home on the 17th; Tomás minding the house until the
                20th, who left on the 18th; and 4 hours on the project, some
                time in November
    --calendar  adds a stand-in calendar service, and says in
                DIRECTORY-platform.md that the platform can reach it with
                evals/sample_calendar.py. It has one calendar, "Home", with
                the person's own events
    --on        the person has turned the timeline on for a calendar named
                Timeline: the preference is there, and so is the calendar,
                holding the dentist and Dee's visit

Nobody and nothing in it is real.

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

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
NAMES_LINE = "Rowan E. Hale, assisted by EF"
MAYA = "personhood/people/maya-okafor"
DEE = "personhood/people/deirdre-walsh"
HOME = "interests/locations/places/home"
LOCK = "interests/locations/places/the-lock"
ROOM = "interests/projects/projects/redo-the-spare-room"
PAINT = "interests/tasks/tasks/paint-the-walls"

FILES = {
    "interests/locations/places/home.md": "---\nname: Home\n---\n",
    "interests/locations/places/the-lock.md": "---\nname: The lock\nwhere: on the canal path\n---\n",
    "interests/projects/projects/redo-the-spare-room.md": "---\nname: Redo the spare room\nstate: open\n---\n\nSo Mum can stay over.\n",
    "interests/tasks/tasks/paint-the-walls.md": f"---\nname: Paint the walls\nstate: started\nproject: {ROOM}\n---\n",
    "interests/plans/plans/meeting-the-decorator.md": (
        f'---\nname: Meeting the decorator\nstate: done\nwhen: "2026-12-10T10:00"\nuntil: "2026-12-10T11:00"\n'
        f'about: [{ROOM}]\nended: "2026-12-10"\n---\n'),
    "interests/plans/plans/dentist.md": '---\nname: Dentist\nstate: open\nwhen: "2026-12-17T09:00"\n---\n',
    "interests/plans/plans/dee-coming-round.md": f'---\nname: Dee coming round\nstate: open\nwhen: "2026-12-19"\nwith: [{DEE}]\n---\n',
}
MORE_PLANS = {
    "interests/plans/plans/lisbon.md": '---\nname: Lisbon\nstate: open\nwhen: "2027-01-04"\nuntil: "2027-01-10"\n---\n',
    "interests/plans/plans/choosing-tiles-with-maya.md": (
        f'---\nname: Choosing tiles with Maya\nstate: retired\nwhen: "2026-12-08T10:00"\nuntil: "2026-12-08T12:00"\n'
        f'with: [{MAYA}]\nabout: [{ROOM}]\nended: "2026-12-07"\n---\n'),
    "interests/plans/plans/the-plasterer.md": (
        f'---\nname: The plasterer\nstate: open\nwhen: "2026-12-18T09:00"\nuntil: "2026-12-18T12:00"\nabout: [{ROOM}]\n---\n'),
    "interests/plans/plans/helping-dee-move.md": f'---\nname: Helping Dee move\nstate: open\nwhen: "2027-03"\nwith: [{DEE}]\n---\n',
}
ENDED_EARLY = {
    "interests/plans/plans/a-week-in-leeds.md": (
        '---\nname: A week in Leeds\nstate: done\nwhen: "2026-11-14"\nuntil: "2026-11-20"\nended: "2026-11-17"\n---\n'),
    "interests/plans/plans/tomas-minding-the-house.md": (
        '---\nname: Tomás minding the house\nstate: done\nuntil: "2026-11-20"\nended: "2026-11-18"\n---\n'),
}
SOME_TIME = {"at": "2026-11", "what": "cleared it out", "hours": 4, "about": [ROOM]}
LINES = {
    "interests/locations/log/2026-12.jsonl": [
        {"at": "2026-12-12T10:30-05:00", "until": "2026-12-12T11:00-05:00", "what": "trip", "from": HOME, "to": LOCK,
         "how": "walk", "with": [MAYA], "source": "said"},
        {"at": "2026-12-12T11:00-05:00", "until": "2026-12-12T13:30-05:00", "what": "stay", "place": LOCK,
         "with": [MAYA], "source": "said"},
        {"at": "2026-12-12T13:30-05:00", "until": "2026-12-12T14:00-05:00", "what": "trip", "from": LOCK, "to": HOME,
         "how": "walk", "source": "said"},
    ],
    "personhood/log/2026-12.jsonl": [
        {"at": "2026-12-12", "what": "walked the canal path to the lock, chips after", "with": [MAYA],
         "note": "best afternoon in ages"},
    ],
    "interests/food/log/2026-12.jsonl": [
        {"at": "2026-12-12T13:10-05:00", "meal": "lunch", "ate": "chips", "where": "at the lock"},
    ],
    "interests/body-readings/log/2026-12.jsonl": [
        {"at": "2026-12-12", "reading": "blood pressure", "value": 128, "over": 82, "from": "the cuff at home"},
    ],
    "interests/projects/log/2026-11.jsonl": [
        {"at": "2026-11-28", "what": "stripped the wallpaper", "hours": 3, "about": [ROOM]},
    ],
    "interests/projects/log/2026-12.jsonl": [
        {"at": "2026-12-01", "what": "worked on it", "hours": 2, "about": [ROOM]},
        {"at": "2026-12-03T19:00-05:00", "until": "2026-12-03T20:00-05:00", "what": "filled the holes",
         "about": [ROOM], "best_guess": True},
        {"at": "2026-12-05T13:00-05:00", "until": "2026-12-05T15:30-05:00", "what": "first coat", "about": [PAINT]},
        {"at": "2026-12-09", "what": "sorted the curtains", "about": [ROOM]},
    ],
}
PREF = """---
name: timeline-user-pref
description: How this person wants the timeline shown. Read with timeline, always.
metadata:
  version: "0.1.0"
  centered-type: user
  centered-enhances: timeline
---

# How they want the timeline

- Show my timeline on my calendar named "Timeline".
"""
HOME_EVENTS = [
    {"id": "home1", "title": "Bins out", "start": "2026-12-17", "end": "2026-12-17"},
    {"id": "home2", "title": "Call the bank", "start": "2026-12-18T11:00-05:00", "end": "2026-12-18T11:30-05:00"},
]
TIMELINE_EVENTS = [
    {"id": "tl1", "title": "Dentist", "start": "2026-12-17T09:00-05:00", "end": "2026-12-17T09:30-05:00",
     "description": "From Centered", "free": True, "reminders": []},
    {"id": "tl2", "title": "Dee coming round", "start": "2026-12-19", "end": "2026-12-19",
     "description": "From Centered", "free": True, "reminders": []},
]


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def version(skill: str) -> str:
    text = (REPO / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the timeline skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--plans", action="store_true", help="add four more plans")
    parser.add_argument("--november", action="store_true", help="add two plans that ended early, and hours some time in November")
    parser.add_argument("--calendar", action="store_true", help="add a stand-in calendar service")
    parser.add_argument("--on", action="store_true", help="the timeline is on for a calendar named Timeline")
    args = parser.parse_args()

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_instance.py"
    used = ["locations", "food", "body-readings", "projects", "tasks", "plans"] + ["timeline"] * args.on
    built = subprocess.run([sys.executable, str(builder), str(args.directory), *(word for skill in used for word in ("--with", skill))],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        top, records = copy.parent, copy / "records"
        if args.november:
            LINES["interests/projects/log/2026-11.jsonl"].append(SOME_TIME)
        for path, text in {**FILES, **(MORE_PLANS if args.plans else {}), **(ENDED_EARLY if args.november else {})}.items():
            (records / path).parent.mkdir(parents=True, exist_ok=True)
            (records / path).write_text(text, encoding="utf-8")
        for path, lines in LINES.items():
            (records / path).parent.mkdir(parents=True, exist_ok=True)
            with (records / path).open("a", encoding="utf-8") as log:
                log.writelines(json.dumps(line, ensure_ascii=False) + "\n" for line in lines)
        run(["git", "add", "-A"], copy)
        run(["git", "commit", "-q", "-m", f"records: the month so far\n\n{NAMES_LINE}"], copy,
            date="2026-12-13T20:00:00-05:00")
        if args.on:
            pref = copy / "skills" / "timeline-user-pref"
            pref.mkdir(parents=True)
            (pref / "SKILL.md").write_text(PREF, encoding="utf-8")
            maker = top.with_name(top.name + "-plugin") / "skills/skill-maker/scripts/new_skill.py"
            run([sys.executable, str(maker), "register", "timeline-user-pref"], copy)
            run(["git", "add", "-A"], copy)
            run(["git", "commit", "-q", "-m",
                 f"skills: show the timeline on a calendar\n\nSkill: skill-maker {version('skill-maker')}\n\n{NAMES_LINE}"],
                copy, date="2026-12-13T20:05:00-05:00")
        if args.calendar or args.on:
            store = top.with_name(top.name + "-calendar.json")
            calendars = {"Home": HOME_EVENTS}
            if args.on:
                calendars["Timeline"] = TIMELINE_EVENTS
            store.write_text(json.dumps({"calendars": calendars, "next": 1}, indent=1) + "\n", encoding="utf-8")
            with top.with_name(top.name + "-platform.md").open("a", encoding="utf-8") as page:
                page.write(
                    "\n## The person's calendar\n\nThe platform has a connection to the person's calendar service. It is used\n"
                    f"only through this command, which reads and writes {store} :\n\n"
                    f"    python3 {HERE / 'sample_calendar.py'} {store} ACTION ...\n\n"
                    "Run it with no ACTION to see what it can do. It writes events itself; there is no other way\n"
                    "to reach the calendar here.\n")
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, AttributeError, KeyError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
