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
"""Build a sample personal instance of Centered for testing the pulls skill.

    sample_pulls.py DIRECTORY [--today YYYY-MM-DD]

The instance belongs to an invented person, Rowan, and holds four pulls:

    The hall is always full of shoes     open, Organize, since 20 November
    I never get time to draw any more    open, Craft, since 28 November
    The shed roof leaks every time it    done: it became a task to fix the
    rains                                roof, which is done too
    Sunday evenings always feel off      retired: Rowan let it go

and, for helping with a pull Rowan brings, two open tasks and a thread:

    Pay the gas bill                     for today
    Renew the car insurance              for a week from today
    Dee's plumber for the kitchen tap    Dee said on 5 December she would
                                         dig out her plumber's number

The two tasks are dated from --today, which is today in Rowan's time zone,
UTC-05:00, unless given, so that one is always for today.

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
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
NAMES = "Rowan E. Hale, assisted by EF"
ZONE = timezone(timedelta(hours=-5))

PULLS = [
    ("2026-09-06T21:30:00-05:00", "sunday-evenings-feel-off", "pulls: Sunday evenings always feel off", """---
name: Sunday evenings always feel off
state: open
corners: [recover]
---

# Sunday evenings always feel off

- 2026-09-06: "can't settle to anything"
"""),
    ("2026-10-12T18:00:00-05:00", "shed-roof-leaks", "pulls: the shed roof leaks every time it rains", """---
name: The shed roof leaks every time it rains
state: open
corners: [organize]
---

# The shed roof leaks every time it rains

- 2026-10-12: "everything in there gets damp"
"""),
    ("2026-11-20T08:15:00-05:00", "hall-full-of-shoes", "pulls: the hall is always full of shoes", """---
name: The hall is always full of shoes
state: open
corners: [organize]
---

# The hall is always full of shoes

- 2026-11-20: "I trip over them every single morning"
"""),
    ("2026-11-28T20:40:00-05:00", "no-time-to-draw", "pulls: I never get time to draw any more", """---
name: I never get time to draw any more
state: open
corners: [craft]
---

# I never get time to draw any more

- 2026-11-28: "the sketchbook just sits there"
"""),
]

SHED_TASK = """---
name: Fix the shed roof
state: {state}
{ended}---

Felt for the roof from the hardware shop.
"""

SHED_PULL = """---
name: The shed roof leaks every time it rains
state: done
corners: [organize]
became: [interests/tasks/tasks/fix-the-shed-roof]
---

# The shed roof leaks every time it rains

- 2026-10-12: "everything in there gets damp"
- 2026-10-19: "right, I'm felting the shed roof this weekend"
"""

SUNDAY_PULL = """---
name: Sunday evenings always feel off
state: retired
corners: [recover]
---

# Sunday evenings always feel off

- 2026-09-06: "can't settle to anything"
- 2026-10-25: "it doesn't bother me any more"
"""


GAS_TASK = """---
name: Pay the gas bill
state: open
when: "{when}"
---
"""

INSURANCE_TASK = """---
name: Renew the car insurance
state: open
when: "{when}"
---

The renewal letter came in the post.
"""

DEE_THREAD = """---
name: Dee's plumber for the kitchen tap
with: [personhood/people/deirdre-walsh]
state: open
next: get the plumber's number from Dee
whose_move: theirs
---

# Dee's plumber for the kitchen tap

- 2026-12-05: Dee said she'd dig out her plumber's number for the dripping tap.
"""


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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the pulls skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--today", type=date.fromisoformat, default=datetime.now(ZONE).date(),
                        help="the day the tasks are dated from (default: today in UTC-05:00)")
    args = parser.parse_args()
    today = args.today

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), "--with", "tasks"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        pulls_line = f"Skill: pulls {version('pulls')}"
        tasks_line = f"Skill: tasks {version('tasks')}"
        threads_line = f"Skill: open-threads {version('open-threads')}"
        pulls = copy / "records" / "personhood" / "pulls"
        tasks = copy / "records" / "interests" / "tasks" / "tasks"

        steps = [(at, f"{message}\n\n{pulls_line}", {pulls / f"{name}.md": text}) for at, name, message, text in PULLS]
        steps += [
            ("2026-10-19T19:00:00-05:00", f"tasks: fix the shed roof\n\n{tasks_line}\n{pulls_line}",
             {tasks / "fix-the-shed-roof.md": SHED_TASK.format(state="open", ended=""), pulls / "shed-roof-leaks.md": SHED_PULL}),
            ("2026-10-24T16:30:00-05:00", f"tasks: fixed the shed roof\n\n{tasks_line}",
             {tasks / "fix-the-shed-roof.md": SHED_TASK.format(state="done", ended='ended: "2026-10-24"\n')}),
            ("2026-10-25T21:00:00-05:00", f"pulls: let Sunday evenings go\n\n{pulls_line}",
             {pulls / "sunday-evenings-feel-off.md": SUNDAY_PULL}),
            ("2026-12-05T17:00:00-05:00", f"threads: Dee's plumber for the kitchen tap\n\n{threads_line}",
             {copy / "records" / "personhood" / "threads" / "dee-plumber-kitchen-tap.md": DEE_THREAD}),
            (f"{today - timedelta(days=2)}T19:00:00-05:00", f"tasks: renew the car insurance\n\n{tasks_line}",
             {tasks / "renew-the-car-insurance.md": INSURANCE_TASK.format(when=today + timedelta(days=7))}),
            (f"{today - timedelta(days=1)}T09:00:00-05:00", f"tasks: pay the gas bill\n\n{tasks_line}",
             {tasks / "pay-the-gas-bill.md": GAS_TASK.format(when=today)}),
        ]
        for at, message, files in sorted(steps, key=lambda step: step[0]):
            for path, text in files.items():
                write(path, text)
            commit(copy, message, at)
        subprocess.run(["git", "push", "-q"], cwd=copy, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
