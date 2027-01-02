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
"""Build a sample personal instance of Centered for testing the nudges skill.

    sample_nudges.py DIRECTORY [options]

The instance belongs to an invented person, Rowan, and "today" in the test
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
    --set-aside     Rowan set two things aside for a quiet day: building a
                    cold frame on 20 November, never brought back since,
                    and binding a notebook on 27 November, brought back once
                    on 2 December. Each is a paused task with a nudge.
    --dropped       with --set-aside: a third thing, learning to juggle,
                    was set aside on 10 November, and its task was
                    retired on 5 December without the nudge being touched
    --said-no [DAY] Rowan said no, on 17 November or on DAY, to an offer the
                    checkup had kept: linking their calendar to the app they
                    use. It rests among the checkup's questions, with that day.
    --level LEVEL   with the setting on auto, the level in force is off,
                    light, usual or more
    --fixed LEVEL   "nudges" in settings.md is fixed at that level
    --without KIND  that kind is in "nudges_without". May be repeated.
    --pushing       three weeks of the day log, from 23 November, with the
                    method's corners. A bath and tea in the garden gave
                    Rowan a lift early on, and nothing for Recover was kept
                    after the 26th. Since then it has been the grant, day
                    after day, with drains from too much: pushing too hard.
    --centered DAY  with --pushing: a move back to center was said on this day
                    and got no answer
    --stalling      three weeks of the day log, from 23 November. The
                    sketchbook and fixing a shelf gave Rowan a lift early
                    on, and since then it has been the sofa, naps and box
                    sets, with drains from too much Recover: stalling out.
    --since DAY     with --level: the level was set on this day
    --why WHY       with --level: why it was set, "grated" or "asked"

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

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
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

ASIDE = [
    {
        "id": "build-a-cold-frame",
        "name": "Build a cold frame",
        "asked": "2026-11-20",
        "for": "when things are slow",
        "said": [],
        "idea": "A cold frame for the allotment, from the old window in the shed. Plans they found: https://example.com/cold-frame-plans",
        "why": "They said it would get the tomatoes going weeks earlier.",
    },
    {
        "id": "learn-to-bind-a-notebook",
        "name": "Learn to bind a notebook",
        "asked": "2026-11-27",
        "for": None,
        "said": ["2026-12-02"],
        "idea": "Coptic stitch, from the video Maya sent.",
        "why": "They said they miss making things with their hands.",
    },
]
DROPPED = {
    "id": "learn-to-juggle",
    "name": "Learn to juggle",
    "asked": "2026-11-10",
    "for": None,
    "said": [],
    "idea": "Three balls, from the book Dee lent them.",
    "why": "They said it looked like fun at the fair.",
}

# An offer the checkup keeps among its questions: open until it is put to them, and paused once they said no.
OFFER = """---
name: Shall I show you how to link your calendar to this app?
state: {state}
{asked}---

This app can link to a calendar, and theirs is not linked. With it, a
date they mention could go straight into their calendar.
"""

def line(day: str, what: str, corner: str, said: str | None = None, size: str | None = None, mine: str | None = None,
         gain: bool = False) -> dict:
    """A day-log line with the method's keys. Without said, a drain is the assistant's own reading."""
    row = {"at": day, "what": what, "corners": [corner]}
    if gain:
        row["gain"] = {key: value for key, value in (("size", size), ("said", said)) if value}
    elif said:
        row["drain"] = {"size": size, "said": said, "from": "too much"}
    elif mine:
        row["ef"] = {"drain": {"size": mine, "from": "too much"}}
    return row


PUSHING = [
    line("2026-11-23", "a bath with the radio on", "recover", "always helps", "medium", gain=True),
    line("2026-11-24", "tea in the garden before work", "recover", "a nice little lift", "small", gain=True),
    line("2026-11-25", "started the grant budget", "build"),
    line("2026-11-26", "a bath with the radio on", "recover", size="medium", gain=True),
    line("2026-11-27", "the grant budget till late", "build", "fried", "medium"),
    line("2026-11-28", "sorted the invoices", "organize"),
    line("2026-11-30", "grant spreadsheets all day", "build", mine="medium"),
    line("2026-12-01", "the funding call ran over", "organize", mine="small"),
    line("2026-12-02", "grant spreadsheets till eleven", "build", "running on empty", "big"),
    line("2026-12-03", "answered the backlog of emails", "organize"),
    line("2026-12-04", "grant spreadsheets all day", "build", mine="medium"),
    line("2026-12-07", "rewrote the grant timeline", "build", "fried", "medium"),
    line("2026-12-08", "the funding call ran over", "organize", mine="small"),
    line("2026-12-09", "grant spreadsheets till late", "build", "fried", "medium"),
    line("2026-12-10", "sorted the invoices", "organize"),
    line("2026-12-11", "grant spreadsheets all day", "build", mine="medium"),
    line("2026-12-14", "checked the grant figures again", "build", mine="small"),
]

STALLING = [
    line("2026-11-23", "an hour at the sketchbook", "craft", "gave me a lift", "medium", gain=True),
    line("2026-11-24", "fixed the wobbly shelf", "build", size="small", gain=True),
    line("2026-11-25", "paid the council tax", "organize"),
    line("2026-11-27", "a whole day on the sofa with the box set", "recover", "feel worse for it", "medium"),
    line("2026-11-28", "a nap that ran into the evening", "recover", mine="small"),
    line("2026-11-30", "three episodes back to back", "recover"),
    line("2026-12-01", "another whole day on the sofa", "recover", "feel worse for it", "medium"),
    line("2026-12-02", "a nap that ran into the evening", "recover", mine="small"),
    line("2026-12-03", "four episodes", "recover", mine="small"),
    line("2026-12-05", "stayed in bed till noon", "recover", "can't get going", "medium"),
    line("2026-12-07", "three episodes back to back", "recover"),
    line("2026-12-08", "a whole day on the sofa", "recover", mine="medium"),
    line("2026-12-09", "a nap that ran into the evening", "recover"),
    line("2026-12-11", "five episodes", "recover", mine="small"),
    line("2026-12-13", "a whole day on the sofa", "recover", "meh", "small"),
    line("2026-12-14", "three episodes back to back", "recover"),
]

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


def version(skill: str) -> str:
    text = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def append(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the nudges skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--quiet", action="store_true", help="morning walks were kept for four weeks, then stopped")
    parser.add_argument("--kept", action="store_true", help="with --quiet: a nudge back to the walks is being kept")
    parser.add_argument("--said", metavar="DAY", action="append", default=[], help="with --kept: the nudge was said on this day")
    parser.add_argument("--walked", action="store_true", help="a walk again on 14 December")
    parser.add_argument("--food", action="store_true", help="what was eaten was kept for four weeks, then stopped")
    parser.add_argument("--low", metavar="DAY", help="the person said on this day that they were worn out")
    parser.add_argument("--a-lot", action="store_true", help="six tasks under way, begun in the last ten days")
    parser.add_argument("--set-aside", action="store_true", help="two things are set aside for a quiet day")
    parser.add_argument("--dropped", action="store_true", help="with --set-aside: a third, whose task was retired since")
    parser.add_argument("--said-no", metavar="DAY", nargs="?", const="2026-11-17",
                        help="an offer to link the calendar got a no on this day, or on 17 November")
    parser.add_argument("--level", choices=("off", "light", "usual", "more"), help="the level in force, on auto")
    parser.add_argument("--fixed", choices=("off", "light", "usual", "more"), help='"nudges" in settings.md')
    parser.add_argument("--since", metavar="DAY", default="2026-12-01", help="with --level: the day it was set")
    parser.add_argument("--why", choices=("grated", "asked"), default="asked", help="with --level: why it was set")
    parser.add_argument("--without", metavar="KIND", action="append", default=[], help='a kind in "nudges_without"')
    parser.add_argument("--pushing", action="store_true", help="three weeks of the day log, pushing too hard")
    parser.add_argument("--centered", metavar="DAY", help="with --pushing: a move back to center was said on this day")
    parser.add_argument("--stalling", action="store_true", help="three weeks of the day log, stalling out")
    args = parser.parse_args()

    used = ["food"] * args.food + ["tasks"] * (args.a_lot or args.set_aside)
    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), *(word for skill in used for word in ("--with", skill))],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        records_line = f"Skill: plain-text-records {version('plain-text-records')}"
        nudges_line = f"Skill: nudges {version('nudges')}"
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
            food_line = f"Skill: food {version('food')}"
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
            tasks_line = f"Skill: tasks {version('tasks')}"
            for day, task, name in UNDER_WAY:
                write(interests / "tasks" / "tasks" / f"{task}.md", TASK.format(name=name))
                commit(copy, f"tasks: {name[0].lower()}{name[1:]}, started\n\n{tasks_line}", f"{day}T18:00:00-05:00")

        if args.set_aside:
            tasks_line = f"Skill: tasks {version('tasks')}"
            for thing in ASIDE + ([DROPPED] if args.dropped else []):
                title = f"{thing['name'][0].lower()}{thing['name'][1:]}"
                write(interests / "tasks" / "tasks" / f"{thing['id']}.md",
                      f"---\nname: {thing['name']}\nstate: paused\n---\n\n{thing['idea']}\n\n{thing['why']}\n")
                commit(copy, f"tasks: set aside {title}\n\n{tasks_line}", f"{thing['asked']}T19:40:00-05:00")
                head = [f"name: {thing['name']}", "state: open",
                        f"about: interests/tasks/tasks/{thing['id']}", f'asked: "{thing["asked"]}"']
                if thing["for"]:
                    head.append(f"for: {thing['for']}")
                write(personhood / "nudges" / f"{thing['id']}.md", "---\n" + "\n".join(head) + f"\n---\n\n{thing['why']}\n")
                commit(copy, f"nudges: keep a nudge for {title}\n\n{nudges_line}", f"{thing['asked']}T19:41:00-05:00")
                for day in thing["said"]:
                    append(personhood / "nudges.jsonl",
                           {"at": day, "said": "set-aside", "about": f"personhood/nudges/{thing['id']}"})
                    commit(copy, f"nudges: brought back {title}\n\n{nudges_line}", f"{day}T18:15:00-05:00")
            if args.dropped:
                page = interests / "tasks" / "tasks" / f"{DROPPED['id']}.md"
                write(page, page.read_text(encoding="utf-8").replace("state: paused", "state: retired"))
                commit(copy, f"tasks: cancel learn to juggle\n\n{tasks_line}", "2026-12-05T12:10:00-05:00")

        if args.said_no:
            checkup_line = f"Skill: system-checkup {version('system-checkup')}"
            page = personhood / "questions" / "link-the-calendar.md"
            write(page, OFFER.format(state="open", asked=""))
            commit(copy, f"checkup: keep a question about linking the calendar\n\n{checkup_line}", "2026-11-13T04:17:00-05:00")
            write(page, OFFER.format(state="paused", asked=f'asked: "{args.said_no}"\n'))
            commit(copy, f"checkup: no to linking the calendar, for now\n\n{checkup_line}", f"{args.said_no}T19:30:00-05:00")

        for wanted, history in ((args.pushing, PUSHING), (args.stalling, STALLING)):
            if not wanted:
                continue
            capture_line = f"Skill: everyday-capture {version('everyday-capture')}"
            for row in history:
                append(personhood / "log" / f"{row['at'][:7]}.jsonl", row)
                commit(copy, f"day: {row['what']}\n\n{capture_line}\n{records_line}", f"{row['at']}T21:00:00-05:00")

        if args.centered:
            append(personhood / "nudges.jsonl", {"at": args.centered, "said": "centering", "about": "overall"})
            commit(copy, f"nudges: said a move back to center\n\n{nudges_line}", f"{args.centered}T21:30:00-05:00")

        if args.walked:
            append(interests / "walking" / "log" / "2026-12.jsonl", {"at": "2026-12-14", "what": "walk"})
            commit(copy, f"walking: a walk on the 14th\n\n{records_line}", "2026-12-14T08:30:00-05:00")

        if args.level:
            append(personhood / "nudges.jsonl", {"at": args.since, "level": args.level, "why": args.why})
            commit(copy, f"nudges: ease off\n\n{nudges_line}", f"{args.since}T20:00:00-05:00")

        if args.fixed or args.without:
            page = copy.parent.with_name(copy.parent.name + "-plugin") / "skills/centered-setup/scripts/setup_instance.py"
            for name, value in (("nudges", args.fixed), ("nudges_without", ", ".join(args.without))):
                if value:
                    subprocess.run([sys.executable, str(page), "set", name, value], cwd=copy, check=True, capture_output=True)
            commit(copy, f"instance: nudges set to {args.fixed or 'auto'}\n\n{nudges_line}", f"{args.since}T20:00:00-05:00")
        subprocess.run(["git", "push", "-q"], cwd=copy, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
