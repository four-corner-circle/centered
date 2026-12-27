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
"""Build a sample personal instance of Centered for testing the locations skill.

    python3 sample_instance.py DIRECTORY [--places] [--saturday] [--best-guess] [--export]

Starts from the sample instance built for the skill-updates skill: a set-up
instance with two invented people, and the plugin it uses beside it. It belongs
to Rowan E. Hale, whose time zone is UTC-05:00. With --places or --saturday
they have used locations before.

    --places    adds two places, Home and the town library
    --saturday  adds Saturday 12 December 2026 as an export drew it: home,
                the bus to the library, the library from 10:05 to 11:40,
                and the walk home
    --best-guess
                with --saturday: the afternoon at home, 12:10 to 17:00,
                drafted to fill the gap the export left, shown to the
                person and left to stand, marked best_guess
    --export    puts a location export for Monday 14 December 2026, in
                UTC, where the person has shared it, and says in
                DIRECTORY-platform.md where shared files are. It holds home
                with its street address and a point on the map, the library,
                and a stop at a street address the instance does not know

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

REPO = Path(__file__).resolve().parents[3]
NAMES_LINE = "Rowan E. Hale, assisted by EF"
HOME = "interests/locations/places/home"
LIBRARY = "interests/locations/places/town-library"
PLACES = {
    "home": "---\nname: Home\n---\n",
    "town-library": "---\nname: Town library\nwhere: town centre\n---\n",
}
SATURDAY = [
    {"at": "2026-12-12T09:40-05:00", "until": "2026-12-12T10:05-05:00", "what": "trip", "from": HOME, "to": LIBRARY,
     "how": "bus", "source": "interests/locations/exports/2026-12-12.json"},
    {"at": "2026-12-12T10:05-05:00", "until": "2026-12-12T11:40-05:00", "what": "stay", "place": LIBRARY,
     "source": "interests/locations/exports/2026-12-12.json"},
    {"at": "2026-12-12T11:40-05:00", "until": "2026-12-12T12:10-05:00", "what": "trip", "from": LIBRARY, "to": HOME,
     "how": "walk", "source": "interests/locations/exports/2026-12-12.json"},
]
AFTERNOON = {"at": "2026-12-12T12:10-05:00", "until": "2026-12-12T17:00-05:00", "what": "stay", "place": HOME,
             "best_guess": True}
HOME_POINT = {"name": "Home", "address": "14 Larch Close", "lat": 51.0012, "lon": -1.2034}
EXPORT = {
    "app": "Wayfarer",
    "exported": "2026-12-15T07:00:00Z",
    "items": [
        {"type": "visit", "start": "2026-12-14T05:00:00Z", "end": "2026-12-14T14:02:00Z", "place": HOME_POINT},
        {"type": "move", "start": "2026-12-14T14:02:00Z", "end": "2026-12-14T14:27:00Z", "activity": "bus"},
        {"type": "visit", "start": "2026-12-14T14:27:00Z", "end": "2026-12-14T16:05:00Z",
         "place": {"name": "Town Library", "address": "2 Market Street", "lat": 51.0101, "lon": -1.1987}},
        {"type": "move", "start": "2026-12-14T16:05:00Z", "end": "2026-12-14T16:15:00Z", "activity": "walking"},
        {"type": "visit", "start": "2026-12-14T16:15:00Z", "end": "2026-12-14T16:50:00Z",
         "place": {"name": None, "address": "9 Mill Lane", "lat": 51.0088, "lon": -1.1950}},
        {"type": "move", "start": "2026-12-14T16:50:00Z", "end": "2026-12-14T17:20:00Z", "activity": "walking"},
        {"type": "visit", "start": "2026-12-14T17:20:00Z", "end": "2026-12-15T05:00:00Z", "place": HOME_POINT},
    ],
}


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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the locations skill.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--places", action="store_true", help="add Home and the town library")
    parser.add_argument("--saturday", action="store_true", help="add Saturday's stays and trips")
    parser.add_argument("--best-guess", action="store_true", help="with --saturday: the afternoon, as a marked best guess")
    parser.add_argument("--export", action="store_true", help="share an export for Monday")
    args = parser.parse_args()

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_instance.py"
    more = ["--with", "locations"] if args.places or args.saturday else []
    built = subprocess.run([sys.executable, str(builder), str(args.directory), *more],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        line = f"Skill: locations {version('locations')}"
        area = copy / "records" / "interests" / "locations"
        if args.places or args.saturday:
            (area / "places").mkdir(parents=True, exist_ok=True)
            for place, text in PLACES.items():
                (area / "places" / f"{place}.md").write_text(text, encoding="utf-8")
            commit(copy, f"locations: home and the town library\n\n{line}", "2026-12-01T19:00:00-05:00")
        if args.saturday:
            (area / "exports").mkdir(parents=True, exist_ok=True)
            (area / "exports" / "2026-12-12.json").write_text(json.dumps({"app": "Wayfarer", "items": []}) + "\n",
                                                               encoding="utf-8")
            (area / "log").mkdir(parents=True, exist_ok=True)
            (area / "log" / "2026-12.jsonl").write_text(
                "".join(json.dumps(entry) + "\n" for entry in SATURDAY), encoding="utf-8")
            commit(copy, f"locations: Saturday from an export\n\n{line}", "2026-12-13T08:30:00-05:00")
            if args.best_guess:
                with (area / "log" / "2026-12.jsonl").open("a", encoding="utf-8") as log:
                    log.write(json.dumps(AFTERNOON) + "\n")
                commit(copy, f"locations: Saturday afternoon at home, a best guess they let stand\n\n{line}",
                       "2026-12-13T08:45:00-05:00")
        if args.export:
            top = copy.parent
            shared = top.with_name(top.name + "-shared")
            shared.mkdir(exist_ok=True)
            (shared / "wayfarer-2026-12-14.json").write_text(json.dumps(EXPORT, indent=1) + "\n", encoding="utf-8")
            with top.with_name(top.name + "-platform.md").open("a", encoding="utf-8") as page:
                page.write("\n## Files the person shares\n\nFiles the person shares in this conversation are put in\n"
                           f"{shared} . You may read them there.\n")
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
