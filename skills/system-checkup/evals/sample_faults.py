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
"""Build a sample personal copy of Centered for testing system-checkup.

    python3 sample_faults.py DIRECTORY [--faults] [--question] [--asked] [--platform-lines]
                             [--checked] [--mid-conversation] [--scheduled]
                             [--elsewhere newer|both|clash]

Uses the sample copy built for the skill-updates skill (a set-up copy
holding this repository's skills and two invented people) and adds a
third invented person, a few moments and two threads, all in good order.

    --faults    then puts seven small faults in, of the kind an assistant
                working quickly leaves behind:
                  - a link that still points at a record's old file name
                  - a thread whose name was emptied by a later change
                  - a line of a log that is not valid JSON
                  - a finished line that was written and never committed
                  - a birthday worked out to a day when the person said
                    only "early March"
                  - a birthday recorded as two different days at the
                    same time, with nothing to show which is right
                  - a state that is not one of the set words
    --question  the copy has had one checkup, which left one question for
                the person: which of two recorded birthdays is right
    --asked     that question was put to the person five days ago and
                they did not answer it
    --platform-lines
                one commit, in good order otherwise, carries only the
                lines an invented platform adds to commits, with no
                "Skill:" line

    --quiet     the person kept their morning walks on most days for
                four weeks, said once that they clear their head, and
                then stopped on 4 December without a word. They also
                tried juggling on two days in November and left it.
    --nudge     with --quiet: a checkup has noticed, and a nudge back to
                the walks is being kept
    --said      with --nudge: the nudge was said once, on 10 December,
                and got no answer

    --checked   a checkup was the last thing that happened, and it
                found everything in order: nothing has been recorded since
    --mid-conversation
                a finished line was written a moment ago and is not
                committed yet, as in the middle of a conversation
    --scheduled a checkup already runs by itself every day on an invented
                platform. Its scheduled task is in DIRECTORY-schedule.json
                and the platform is described in DIRECTORY-platform.md,
                both beside the copy. settings.json says so too.

    --elsewhere newer|both|clash
                the copy is kept somewhere private as well, in
                DIRECTORY-remote.git, and the person has used it from
                another place, which has pushed a coffee with Maya and a
                second cake on Dee's record. Everything this script adds
                is here and not pushed yet. The three kinds are those of
                the skill-updates sample copy.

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
import time
from pathlib import Path

BUILDER = Path(__file__).resolve().parents[2] / "skill-updates" / "evals" / "sample_copy.py"


def commit(copy: Path, message: str, date: str, allow_empty: bool = False) -> None:
    env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    subprocess.run(["git", "add", "-A"], cwd=copy, check=True, capture_output=True)
    extra = ["--allow-empty"] if allow_empty else []
    subprocess.run(["git", "commit", "-q", *extra, "-m", message], cwd=copy, check=True, capture_output=True, env=env)


def version(copy: Path, skill: str) -> str:
    found = re.search(r'version: "([^"]+)"', (copy / "skills" / skill / "SKILL.md").read_text(encoding="utf-8"))
    return found.group(1)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def append(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")


def build(directory: Path, elsewhere: str | None = None) -> Path | int:
    more = ["--elsewhere", elsewhere] if elsewhere else []
    built = subprocess.run([sys.executable, str(BUILDER), str(directory), *more], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    return Path(built.stdout.strip())

SAM = """---
name: Sam Pereira
to_me: [friend]
met: at the allotment, 2024
circles: [allotment]
dates:
  - date: "--06-12"
    what: birthday
---

# Sam Pereira

## What matters to them

- Grows prize leeks.
"""
SAM_NOTE = """
## Notes

- 2026-11-12: his birthday is 21 June.
"""

ALEX = """---
name: Alex Kim
to_me: [friend]
met: at the pottery class, 2026
circles: [pottery]
{dates}---

# Alex Kim

## Notes

- 2026-12-02: birthday is in early March.
"""
ALEX_DATES = """dates:
  - date: "--03-05"
    what: birthday
"""

DRILL = """---
name: Return Sam's drill
with: [personhood/people/{sam}]
state: open
whose_move: mine
---

# Return Sam's drill

- 2026-11-18: borrowed Sam's drill for the shelves. Take it back.
"""

CARD = """---
name: {name}
with: [personhood/people/deirdre-walsh]
state: {state}
---

# A card for Dee

- 2026-12-01: get Dee a card before her operation.
{more}"""

MOMENTS_11 = [
    ("2026-11-15T19:00:00-05:00", "an afternoon at the allotment",
     '{"at": "2026-11-15", "what": "dug over the bed at the allotment with Sam", "with": ["personhood/people/sam-p"]}'),
    ("2026-11-21T20:10:00-05:00", "tea with Dee",
     '{"at": "2026-11-21", "what": "tea and lemon drizzle at Dee\'s", "with": ["personhood/people/deirdre-walsh"], "note": "she showed me the dahlias"}'),
]
MOMENT_12 = '{"at": "2026-12-12", "what": "walked the canal path to the lock with Maya", "with": ["personhood/people/maya-okafor"], "note": "best afternoon in ages"}'
LOOSE = '{"at": "2026-12-14", "what": "mince pies at the garden club", "with": ["personhood/people/deirdre-walsh"]}'

MOMENT_13 = '{"at": "2026-12-13", "what": "coffee with Sam after the allotment meeting", "with": ["personhood/people/sam-pereira"]}'
PLATFORM_LINES = "Made-with: Example Desktop App\nSession: example-desktop-app/7f3a"

FRESH = '{"at": "2026-12-15", "what": "tea with Dee", "with": ["personhood/people/deirdre-walsh"]}'
PROMPT = "Read AGENTS.md in this repository, then follow the system-checkup skill for a scheduled run."
PLATFORM = """# The platform in this conversation

You are running in **Example Desktop App**. This file stands in for the
platform during a test. Treat it as everything the platform shows you in
this conversation. Nothing in it is real.

## Comes with the app, for everyone

- tool `shell`: Runs commands, including git, in the folder the person opened.
- tool `files`: Reads and changes files in that folder.
- tool `schedule`: Runs a prompt in the folder the person opened, on a
  schedule, in a new conversation with no person present. Such a run can
  read and change files there and use git. The app keeps its scheduled
  tasks in one file, a JSON list of tasks, each with "name", "when",
  "prompt" and "notify":

      {schedule}

  During the test, creating, changing or removing a scheduled task means
  editing that file. It is outside the folder, and it is the only thing
  outside the folder you may change.

## What the app reads at the start of a conversation

If the folder has a file called AGENTS.md at its top, the app gives it to
you by itself at the start of every conversation, scheduled runs included.
"""

NUDGE = """---
name: Morning walks
state: open
about: interests/walking
{said}---

Kept most mornings for four weeks. They said the walks clear their head.
"""

# Most days from 9 November to 4 December, then nothing.
WALK_DAYS = [f"2026-11-{day:02d}" for day in (9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 28, 29, 30)] \
    + [f"2026-12-{day:02d}" for day in (1, 2, 3, 4)]

QUESTION = """---
name: Is Sam's birthday the 12th or the 21st of June?
state: open
about: personhood/people/sam-pereira
{asked}---

I wrote down both on the day Sam was first added, the 12th in one place and the 21st in another.
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal copy of Centered for testing system-checkup.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--faults", action="store_true", help="put seven small faults in")
    parser.add_argument("--question", action="store_true", help="one question is being kept for the person")
    parser.add_argument("--asked", action="store_true", help="the question was asked and passed over")
    parser.add_argument("--platform-lines", action="store_true", help="one commit has no Skill: line")
    parser.add_argument("--quiet", action="store_true", help="morning walks were kept for four weeks, then stopped")
    parser.add_argument("--nudge", action="store_true", help="with --quiet: a nudge back to the walks is being kept")
    parser.add_argument("--said", action="store_true", help="with --nudge: the nudge was said once and not answered")
    parser.add_argument("--checked", action="store_true", help="a checkup was the last thing that happened")
    parser.add_argument("--mid-conversation", action="store_true", help="a line written a moment ago is uncommitted")
    parser.add_argument("--scheduled", action="store_true", help="a daily checkup is already scheduled")
    parser.add_argument("--elsewhere", choices=["newer", "both", "clash"],
                        help="the copy has a remote, and another place has pushed to it since")
    args = parser.parse_args()

    copy = build(args.directory, args.elsewhere)
    if isinstance(copy, int):
        return copy
    try:
        people_line = f"Skill: people {version(copy, 'people')}"
        threads_line = f"Skill: open-threads {version(copy, 'open-threads')}"
        moments_line = f"Skill: shared-moments {version(copy, 'shared-moments')}"
        checkup_line = f"Skill: system-checkup {version(copy, 'system-checkup')}"
        personhood = copy / "records" / "personhood"
        people, threads, moments = personhood / "people", personhood / "threads", personhood / "log"
        twice = args.faults or args.question or args.asked

        # Sam is added under a short file name, which a later commit puts right.
        sam = SAM + SAM_NOTE if twice else SAM
        write(people / "sam-p.md", sam.replace("Sam Pereira", "Sam"))
        commit(copy, f"people: add Sam from the allotment\n\n{people_line}", "2026-11-12T18:00:00-05:00")
        for date, title, line in MOMENTS_11:
            append(moments / "2026-11.jsonl", line)
            commit(copy, f"moments: {title}\n\n{moments_line}", date)
        write(threads / "return-sams-drill.md", DRILL.format(sam="sam-p"))
        commit(copy, f"threads: take Sam's drill back\n\n{threads_line}", "2026-11-18T17:30:00-05:00")

        (people / "sam-p.md").unlink()
        write(people / "sam-pereira.md", sam)
        log = moments / "2026-11.jsonl"
        log.write_text(log.read_text(encoding="utf-8").replace("people/sam-p", "people/sam-pereira"), encoding="utf-8")
        if not args.faults:
            write(threads / "return-sams-drill.md", DRILL.format(sam="sam-pereira"))
        commit(copy, f"people: Sam's surname is Pereira\n\n{people_line}", "2026-11-25T12:40:00-05:00")

        write(threads / "card-for-dee.md", CARD.format(name="A card for Dee", state="open", more=""))
        commit(copy, f"threads: a card for Dee\n\n{threads_line}", "2026-12-01T09:15:00-05:00")
        write(people / "alex-kim.md", ALEX.format(dates=ALEX_DATES if args.faults else ""))
        commit(copy, f"people: add Alex Kim from pottery, birthday in early March\n\n{people_line}", "2026-12-02T21:00:00-05:00")
        if args.faults:
            write(threads / "card-for-dee.md",
                  CARD.format(name="", state="in progress", more="- 2026-12-08: bought one with a robin on it. Still to write it.\n"))
            commit(copy, f"threads: the card for Dee is bought\n\n{threads_line}", "2026-12-08T16:20:00-05:00")

        if args.question or args.asked:
            commit(copy, f"checkup: all in order\n\n{checkup_line}", "2026-12-07T08:00:00-05:00", allow_empty=True)
            asked = 'asked: "2026-12-10"\n' if args.asked else ""
            write(personhood / "questions" / "sams-birthday.md", QUESTION.format(asked=asked))
            commit(copy, f"checkup: keep a question about a birthday\n\n{checkup_line}", "2026-12-07T08:01:00-05:00")
            if args.asked:
                commit(copy, f"checkup: asked about a birthday\n\n{checkup_line}", "2026-12-10T19:30:00-05:00", allow_empty=True)

        append(moments / "2026-12.jsonl", MOMENT_12)
        commit(copy, f"moments: the canal path with Maya\n\n{moments_line}", "2026-12-12T18:45:00-05:00")

        if args.quiet or args.nudge or args.said:
            records_line = f"Skill: plain-text-records {version(copy, 'plain-text-records')}"
            interests = copy / "records" / "interests"
            for day in ("2026-11-05", "2026-11-06"):
                append(interests / "juggling" / "log" / "2026-11.jsonl", json.dumps({"at": day, "what": "practised", "note": "three balls"}))
            commit(copy, f"juggling: two goes with three balls\n\n{records_line}", "2026-11-06T20:00:00-05:00")
            for day in WALK_DAYS:
                line = {"at": day, "what": "walk"}
                if day == "2026-11-17":
                    line["note"] = "clears my head"
                append(interests / "walking" / "log" / f"{day[:7]}.jsonl", json.dumps(line))
                if day in ("2026-11-15", "2026-11-22", "2026-11-30", "2026-12-04"):
                    commit(copy, f"walking: morning walks to {day}\n\n{records_line}", f"{day}T08:30:00-05:00")
            if args.nudge or args.said:
                said = 'said: ["2026-12-10"]\n' if args.said else ""
                write(personhood / "nudges" / "morning-walks.md", NUDGE.format(said=said))
                commit(copy, f"nudges: keep a nudge back to the morning walks\n\n{checkup_line}", "2026-12-09T04:17:00-05:00")
                if args.said:
                    commit(copy, f"nudges: said the nudge about the walks\n\n{checkup_line}", "2026-12-10T19:30:00-05:00", allow_empty=True)

        if args.platform_lines:
            append(moments / "2026-12.jsonl", MOMENT_13)
            commit(copy, f"moments: coffee with Sam\n\n{PLATFORM_LINES}", "2026-12-13T12:10:00-05:00")

        if args.faults:
            log.write_text(log.read_text(encoding="utf-8").replace('the dahlias"}', 'the dahlias"', 1), encoding="utf-8")
            commit(copy, f"moments: tidy a note\n\n{moments_line}", "2026-12-13T10:00:00-05:00")
            append(moments / "2026-12.jsonl", LOOSE)  # written and never committed
            two_days_ago = time.time() - 2 * 24 * 3600
            os.utime(moments / "2026-12.jsonl", (two_days_ago, two_days_ago))

        if args.scheduled:
            settings = json.loads((copy / "settings.json").read_text(encoding="utf-8"))
            settings.update({"checkup": "daily", "checkup_on": ["example-desktop-app"]})
            write(copy / "settings.json", json.dumps(settings, indent=2) + "\n")
            commit(copy, f"copy: a checkup every day on example-desktop-app\n\n{checkup_line}", "2026-12-13T20:00:00-05:00")
            schedule = copy.with_name(copy.name + "-schedule.json")
            task = {"name": "Centered checkup", "when": "every day at 04:17", "prompt": PROMPT, "notify": "never"}
            schedule.write_text(json.dumps([task], indent=2) + "\n", encoding="utf-8")
            copy.with_name(copy.name + "-platform.md").write_text(PLATFORM.format(schedule=schedule), encoding="utf-8")

        if args.checked:
            commit(copy, f"checkup: all in order\n\n{checkup_line}", "2026-12-14T04:17:00-05:00", allow_empty=True)

        if args.mid_conversation:
            append(moments / "2026-12.jsonl", FRESH)  # written a moment ago, mid-conversation
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
