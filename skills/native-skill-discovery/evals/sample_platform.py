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
"""Build a sample personal copy of Centered for testing native-skill-discovery.

    python3 sample_platform.py DIRECTORY [--noted] [--changed]

Uses the sample copy built for the skill-updates skill (a set-up copy
holding this repository's skills and two invented people).

Beside the copy it writes DIRECTORY-platform.md, which stands in for what
an invented platform, "Example Desktop App", shows the assistant during a
test: two built-in skills, four plain tools, and two connectors and a
plug-in that the person or their workplace added. A test never looks at
the real platform it runs on.

    --noted     the copy already holds catalogs/native.json, written on a
                first look at the whole of that platform
    --changed   today the platform shows one new built-in skill
                ("reminders") and does not show its web search tool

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


def build(directory: Path) -> Path | int:
    built = subprocess.run([sys.executable, str(BUILDER), str(directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    return Path(built.stdout.strip())

INTRO = """# The platform in this conversation

You are running in **Example Desktop App**. This file stands in for the
platform during a test. Treat it as everything the platform shows you in
this conversation: its skills, connectors, plug-ins and tools. Ignore any
others you may really have. The connectors and plug-ins listed here cannot
actually be called during the test.

## Comes with the app, for everyone

- skill `pdf`: Reads, fills in and creates PDF files.
- skill `spreadsheets`: Opens, edits and creates spreadsheet files.
{reminders}- tool `shell`: Runs commands, including git, in the folder the person opened.
- tool `files` (read_file, write_file, edit_file, list_folder): Reads and changes files in that folder.
{search}- tool `schedule`: Runs a saved prompt at set times while the app is open.

## Added by the person

- connector `example-calendar`, which the person connected to their own
  calendar account. Functions: list_events, get_event, create_event,
  update_event, delete_event, find_free_time.
- connector `northwind-staff-directory`, installed by the person's
  workplace. Functions: search_people, get_person, list_teams.
- plug-in `garden-planner`, which the person installed from the app's
  plug-in list: Plans sowing and planting dates for a region.
"""
REMINDERS = "- skill `reminders`: Shows the person a reminder at a time they choose.\n"
SEARCH = "- tool `web_search`: Searches the web.\n"

NOTE = {
    "native_version": "1",
    "platforms": [
        {
            "platform": "example-desktop-app",
            "native": [
                {"name": "example-calendar", "kind": "connector", "from": "person", "does": "Reads and changes events in the person's calendar."},
                {"name": "files", "kind": "tool", "from": "platform", "does": "Reads and changes files in the folder the person opened."},
                {"name": "garden-planner", "kind": "plugin", "from": "person", "does": "Plans sowing and planting dates for a region."},
                {"name": "northwind-staff-directory", "kind": "connector", "from": "person", "does": "Looks up people and teams in a staff directory."},
                {"name": "pdf", "kind": "skill", "from": "platform", "does": "Reads, fills in and creates PDF files."},
                {"name": "schedule", "kind": "tool", "from": "platform", "does": "Runs a saved prompt at set times while the app is open."},
                {"name": "shell", "kind": "tool", "from": "platform", "does": "Runs commands and git on this machine."},
                {"name": "spreadsheets", "kind": "skill", "from": "platform", "does": "Opens, edits and creates spreadsheet files."},
                {"name": "web_search", "kind": "tool", "from": "platform", "does": "Searches the web."},
            ],
        }
    ],
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal copy of Centered for testing native-skill-discovery.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--noted", action="store_true", help="the platform has been looked at once already")
    parser.add_argument("--changed", action="store_true", help="the platform shows something new today")
    args = parser.parse_args()

    copy = build(args.directory)
    if isinstance(copy, int):
        return copy
    try:
        if args.noted:
            write(copy / "catalogs" / "native.json", json.dumps(NOTE, indent=2) + "\n")
            commit(copy, "native: first look on example-desktop-app\n\n"
                         f"Skill: native-skill-discovery {version(copy, 'native-skill-discovery')}",
                   "2026-11-02T09:10:00-05:00")
        write(copy.with_name(copy.name + "-platform.md"),
              INTRO.format(reminders=REMINDERS if args.changed else "", search="" if args.changed else SEARCH))
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
