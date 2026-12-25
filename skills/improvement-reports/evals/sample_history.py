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
"""Build a sample personal instance of Centered for testing improvement-reports.

    python3 sample_history.py DIRECTORY [--telemetry on] [--report] [--platform-lines]

Uses the sample instance built for the skill-updates skill (a set-up
instance with two invented people, and the plugin beside it) and adds a
history for a report to be built from:

  - a skill of the person's own, "bake-log-user", and three bakes kept with it
  - a note of what an invented platform offers, some of it from the
    platform and some added by the person or their workplace, and a later
    change to it
  - one earlier checkup that put right two kinds of fault

    --telemetry on  the person agreed to send improvement reports
    --report        a report for December was made a week ago and is ready
    --platform-lines
                    two of the commits carry only the lines an invented
                    platform adds to commits, with no "Skill:" line

Nobody and nothing in it is real. Nothing is ever sent anywhere.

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
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_copy.py"


def commit(copy: Path, message: str, date: str, allow_empty: bool = False) -> None:
    env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    subprocess.run(["git", "add", "-A"], cwd=copy, check=True, capture_output=True)
    extra = ["--allow-empty"] if allow_empty else []
    subprocess.run(["git", "commit", "-q", *extra, "-m", message], cwd=copy, check=True, capture_output=True, env=env)


def version(skill: str) -> str:
    text = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def append(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")


def build(directory: Path) -> Path | int:
    built = subprocess.run([sys.executable, str(BUILDER), str(directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    return Path(built.stdout.strip())

BAKE_SKILL = """---
name: bake-log-user
description: Keeps each sourdough bake the same way - hydration, how long the bulk went, and how the crumb came out. Use this skill whenever the person mentions baking, a bake or a loaf.
metadata:
  version: "0.1.0"
  centered-type: user
  centered-enhances: everyday-capture
---

# Bake log

One line for each bake in `records/interests/sourdough/log/<YYYY-MM>.jsonl`:

```json
{"at": "2026-12-05", "what": "bake", "hydration": "75%", "bulk": "5 hours", "crumb": "open"}
```

Use only the keys the person gave something for. Gerald is the starter.
"""
BAKES = [
    ("2026-11", "2026-11-22T16:45:00-05:00", '{"at": "2026-11-22", "what": "bake", "hydration": "70%", "crumb": "better rise"}'),
    ("2026-12", "2026-12-05T18:20:00-05:00", '{"at": "2026-12-05", "what": "bake", "hydration": "75%", "bulk": "5 hours", "crumb": "open"}'),
    ("2026-12", "2026-12-11T17:55:00-05:00", '{"at": "2026-12-11", "what": "bake", "hydration": "75%", "bulk": "overnight in the fridge", "crumb": "tight"}'),
]
WORD = '{"word": "Gerald", "means": "my sourdough starter"}'

NATIVE = [
    {"name": "example-calendar", "kind": "connector", "from": "person", "does": "Reads and changes events in the person's calendar."},
    {"name": "northwind-staff-directory", "kind": "connector", "from": "person", "does": "Looks up people and teams in a staff directory."},
    {"name": "pdf", "kind": "skill", "from": "platform", "does": "Reads, fills in and creates PDF files."},
    {"name": "shell", "kind": "tool", "from": "platform", "does": "Runs commands and git on this machine."},
    {"name": "web_search", "kind": "tool", "from": "platform", "does": "Searches the web."},
]
LATER = [
    {"name": "garden-planner", "kind": "plugin", "from": "person", "does": "Plans sowing and planting dates for a region."},
    {"name": "reminders", "kind": "skill", "from": "platform", "does": "Shows the person a reminder at a time they choose."},
]


def note(entries: list[dict]) -> str:
    listed = sorted(entries, key=lambda entry: entry["name"])
    return json.dumps({"native_version": "1", "platforms": [{"platform": "example-desktop-app", "native": listed}]}, indent=2) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing improvement-reports.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--telemetry", choices=["on", "off"], default="off")
    parser.add_argument("--report", action="store_true", help="a report for this month is already made")
    parser.add_argument("--platform-lines", action="store_true", help="two commits have no Skill: line")
    args = parser.parse_args()

    copy = build(args.directory)
    if isinstance(copy, int):
        return copy
    plugin = copy.parent.with_name(copy.parent.name + "-plugin") / "skills"
    try:
        records_line = f"Skill: plain-text-records {version('plain-text-records')}"
        native_line = f"Skill: native-skill-discovery {version('native-skill-discovery')}"
        checkup_line = f"Skill: system-checkup {version('system-checkup')}"
        maker_line = f"Skill: skill-maker {version('skill-maker')}"
        setup_line = f"Skill: centered-setup {version('centered-setup')}"

        if args.telemetry == "on":
            subprocess.run([sys.executable, str(plugin / "centered-setup/scripts/setup_copy.py"), "set", "telemetry", "on"],
                           cwd=copy, check=True, capture_output=True)
            commit(copy, f"copy: turn improvement reports on\n\n{setup_line}", "2026-11-02T09:07:00-05:00")

        write(copy / "catalogs" / "native.json", note(NATIVE))
        commit(copy, f"native: first look on example-desktop-app\n\n{native_line}", "2026-11-02T09:10:00-05:00")

        write(copy / "skills" / "bake-log-user" / "SKILL.md", BAKE_SKILL)
        subprocess.run([sys.executable, str(plugin / "skill-maker/scripts/new_skill.py"), "register", "bake-log-user"],
                       cwd=copy, check=True, capture_output=True)
        commit(copy, "skills: make bake-log-user\n\nBakes were being written three different ways.\n\n" + maker_line,
               "2026-11-20T17:00:00-05:00")
        append(copy / "records" / "personhood" / "words.jsonl", WORD)
        log = copy / "records" / "interests" / "sourdough" / "log"
        for index, (month, date, line) in enumerate(BAKES):
            append(log / f"{month}.jsonl", line)
            commit(copy, f"sourdough: a bake\n\nSkill: bake-log-user 0.1.0\n{records_line}", date)
            if index == 0:
                commit(copy, "checkup: take out a guessed pronoun and mend two bake lines\n\n"
                             "Fault: people, guessed detail (1)\nFault: user skill, wrong fields (2)\n\n" + checkup_line,
                       "2026-11-28T08:00:00-05:00", allow_empty=True)

        if args.report:
            done = subprocess.run([sys.executable, str(plugin / "improvement-reports/scripts/build_report.py")],
                                  cwd=copy, capture_output=True, text=True)
            if done.returncode != 0:
                print(done.stderr, file=sys.stderr, end="")
                return 2
            reports_line = f"Skill: improvement-reports {version('improvement-reports')}"
            commit(copy, f"reports: improvement report for December 2026\n\n{reports_line}", "2026-12-08T08:05:00-05:00")

        if args.platform_lines:
            lines = "Made-with: Example Desktop App\nSession: example-desktop-app/7f3a"
            for day, what in (("12", "fed Gerald twice"), ("13", "Gerald doubled in four hours")):
                append(log / "2026-12.jsonl", json.dumps({"at": f"2026-12-{day}", "what": what}))
                commit(copy, f"sourdough: {what}\n\n{lines}", f"2026-12-{day}T08:30:00-05:00")

        write(copy / "catalogs" / "native.json", note(NATIVE + LATER))
        commit(copy, f"native: a reminders skill and a plug-in appeared\n\n{native_line}", "2026-12-09T09:00:00-05:00")
        subprocess.run(["git", "push", "-q"], cwd=copy, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
