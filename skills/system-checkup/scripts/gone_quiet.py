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
"""Find what a person kept steadily and has since let go quiet. Changes nothing.

    gone_quiet.py [--copy PATH] [--today YYYY-MM-DD]

Run from anywhere inside the copy. Prints one JSON object:

    quiet   a list, one entry for each interest that was kept steadily and
            then stopped, each with:
              interest      the folder under records/interests/
              last          the last day anything was kept for it
              days_kept     how many different days have a line, in the six
                            weeks up to that day
              usual_gap     the usual number of days between one day with a
                            line and the next, over those six weeks
              nudge         the id of the nudge already kept about it in
                            records/personhood/nudges/, or null

An interest is listed when both of these are true:

    it was kept steadily   lines on at least eight different days across at
                           least three weeks, in the six weeks up to the last
                           line
    it has gone quiet      nothing for at least five days, and for at least
                           three times its usual gap

Something tried for a day or two and dropped is never listed. Trying
things is not a habit that lapsed.

The numbers are for deciding whether to keep a nudge. They are never said
to the person: the skill says how a nudge is worded.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import statistics
import sys
from pathlib import Path


def find_copy(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file() and (folder / "records").is_dir():
            return folder
    return None


def days_with_lines(log: Path) -> set[datetime.date]:
    found: set[datetime.date] = set()
    for path in sorted(log.glob("*.jsonl")):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for line in text.splitlines():
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(row, dict) or row.get("sample") is True:
                continue
            try:
                found.add(datetime.date.fromisoformat(str(row.get("at", ""))[:10]))
            except ValueError:
                continue
    return found


def nudges_kept(copy: Path) -> dict[str, str]:
    """What each kept nudge is about, whatever its state: about -> id."""
    kept: dict[str, str] = {}
    for path in sorted((copy / "records" / "personhood" / "nudges").glob("*.md")):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        match = re.search(r"^about:[ \t]*(\S+)", text.partition("\n---")[0], re.MULTILINE)
        if match:
            kept.setdefault(match.group(1).strip("\"'").rstrip("/"), path.stem)
    return kept


def look(copy: Path, today: datetime.date) -> list[dict]:
    quiet = []
    kept = nudges_kept(copy)
    interests = copy / "records" / "interests"
    for folder in sorted(interests.iterdir()) if interests.is_dir() else []:
        days = sorted(day for day in days_with_lines(folder / "log") if day <= today)
        if not days:
            continue
        last = days[-1]
        recent = [day for day in days if (last - day).days < 42]
        weeks = {day.isocalendar()[:2] for day in recent}
        if len(recent) < 8 or len(weeks) < 3:
            continue
        gaps = [(later - earlier).days for earlier, later in zip(recent, recent[1:])]
        usual = statistics.median(gaps)
        silent = (today - last).days
        if silent < 5 or silent < 3 * usual:
            continue
        quiet.append({"interest": folder.name, "last": last.isoformat(),
                      "days_kept": len(recent), "usual_gap": usual,
                      "nudge": kept.get(f"interests/{folder.name}")})
    return quiet


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy (default: here)")
    parser.add_argument("--today", help="look as if it were this day (YYYY-MM-DD)")
    args = parser.parse_args()
    copy = find_copy(args.copy.resolve())
    if copy is None:
        print("gone_quiet: this is not a Centered copy that is set up", file=sys.stderr)
        return 2
    today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
    print(json.dumps({"quiet": look(copy, today)}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
