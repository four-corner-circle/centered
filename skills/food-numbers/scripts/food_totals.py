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
"""Add up calories, protein, carbohydrate and fat from the food log.

    python3 food_totals.py --from DATE [--to DATE] [--targets]
                           [--copy PATH] [--json]

Reads records/interests/food/log/*.jsonl in a personal instance of Centered.
Each line's numbers come from its "parts": a part either points at a food
in records/interests/food/foods/ with a number of servings, or carries its
own numbers. Nothing is written. Totals are worked out fresh every time.

    --from, --to  the days to cover, as YYYY-MM-DD. --to defaults to the
                  same day as --from. The day is always passed in,
                  because the clock on the machine may not be on the
                  person's time.
    --targets     also print the daily targets in
                  records/interests/food/targets.md, if there are any, and
                  what is left of each for every day covered.
    --copy        the personal instance. Defaults to the current directory.
    --json        print one JSON object instead of text.

For each day it prints the totals, how many lines were counted, how many
had no numbers, and whether any of the numbers are estimates.

Exit codes: 0 printed; 1 there is no food log in the instance; 2 a date could
not be read.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path

KEYS = ("kcal", "protein_g", "carbs_g", "fat_g")


def read_page(page: Path) -> str:
    """A page or a log of the person's as text. A line that is not in UTF-8 was
    saved by an older program, most often on Windows, and is read as those
    write one."""
    def text_of(line: bytes) -> str:
        try:
            return line.decode("utf-8")
        except UnicodeDecodeError:
            return line.decode("cp1252", errors="replace")

    return "\n".join(map(text_of, page.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n").split(b"\n")))


def frontmatter(path: Path) -> dict:
    """The plain 'key: value' fields at the top of a record."""
    fields: dict = {}
    try:
        text = read_page(path)
    except OSError:
        return fields
    if not text.startswith("---"):
        return fields
    for line in text[3:].split("\n---", 1)[0].splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith((" ", "-")):
            fields[key.strip()] = value.strip().strip('"')
    return fields


def number(value) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def count_line(line: dict, records: Path, foods: dict) -> tuple[dict | None, bool, list[str]]:
    """Numbers for one log line: totals or None, whether estimated, problems."""
    parts = line.get("parts")
    if parts is None:
        return None, False, []
    totals = dict.fromkeys(KEYS, 0.0)
    estimated, problems = False, []
    for part in parts:
        if "food" in part:
            link = part["food"]
            if link not in foods:
                foods[link] = frontmatter(records / f"{link}.md")
            source, times = foods[link], number(part.get("servings", 1)) or 0.0
            if not source:
                problems.append(f"no record for {link}")
                continue
        else:
            source, times = part, 1.0
        if number(source.get("kcal")) is None:
            problems.append(f"no calories for {part.get('food') or part.get('what') or 'a part'}")
            continue
        for key in KEYS:
            totals[key] += (number(source.get(key)) or 0.0) * times
        if source.get("numbers", "estimate") == "estimate":
            estimated = True
    return totals, estimated, problems


def the_copy(given: Path) -> Path:
    """The instance to read. A person's instance is one hidden folder, .centered, at
    the top of a repository of theirs: it is found from anywhere in that
    repository. A folder given that holds records itself is read as it is."""
    here = given.resolve()
    if here.name == ".centered":
        return here
    if (here / ".centered").is_dir():
        return here / ".centered"
    if (here / "records").is_dir():
        return given
    for folder in here.parents:
        if folder.name == ".centered":
            return folder
        if (folder / ".centered").is_dir():
            return folder / ".centered"
    return given


def main() -> int:
    parser = argparse.ArgumentParser(description="Add up calories and macros from the food log.")
    parser.add_argument("--from", dest="start", required=True, help="first day, YYYY-MM-DD")
    parser.add_argument("--to", dest="end", help="last day, YYYY-MM-DD (default: the same day)")
    parser.add_argument("--targets", action="store_true", help="also show targets and what is left")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="the personal instance (default: here)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()
    args.copy = the_copy(args.copy)

    try:
        start = date.fromisoformat(args.start)
        end = date.fromisoformat(args.end) if args.end else start
    except ValueError as error:
        print(f"Could not read a date: {error}", file=sys.stderr)
        return 2
    records = args.copy / "records"
    log = records / "interests" / "food" / "log"
    if not log.is_dir():
        print("There is no food log in this instance.", file=sys.stderr)
        return 1

    days: dict[str, dict] = {}
    day = start
    while day <= end:
        days[day.isoformat()] = {"date": day.isoformat(), **dict.fromkeys(KEYS, 0.0), "lines": 0,
                                 "counted": 0, "not_counted": [], "estimates": False, "problems": []}
        day += timedelta(days=1)
    foods: dict = {}
    unreadable = []
    for path in sorted(log.glob("*.jsonl")):
        for n, raw in enumerate(read_page(path).split("\n"), 1):
            if not raw.strip():
                continue
            try:
                line = json.loads(raw)
            except json.JSONDecodeError:
                unreadable.append(f"{path.name}:{n}")
                continue
            entry = days.get(str(line.get("at", ""))[:10])
            if entry is None:
                continue
            entry["lines"] += 1
            totals, estimated, problems = count_line(line, records, foods)
            entry["problems"] += problems
            if totals is None:
                entry["not_counted"].append(line.get("ate", ""))
                continue
            entry["counted"] += 1
            entry["estimates"] = entry["estimates"] or estimated
            for key in KEYS:
                entry[key] += totals[key]
    for entry in days.values():
        for key in KEYS:
            entry[key] = round(entry[key])

    targets = None
    if args.targets:
        fields = frontmatter(records / "interests" / "food" / "targets.md")
        targets = {key: round(number(fields[key])) for key in KEYS if number(fields.get(key)) is not None} or None
        if targets:
            for entry in days.values():
                entry["left"] = {key: targets[key] - entry[key] for key in targets}

    if args.json:
        print(json.dumps({"days": list(days.values()), "targets": targets, "unreadable": unreadable}, indent=2))
        return 0
    if targets:
        print("Targets: " + ", ".join(f"{key} {value}" for key, value in targets.items()))
    for entry in days.values():
        if not entry["lines"]:
            print(f"{entry['date']}: nothing in the log")
            continue
        text = (f"{entry['date']}: {entry['kcal']} kcal, protein {entry['protein_g']} g, "
                f"carbs {entry['carbs_g']} g, fat {entry['fat_g']} g "
                f"({entry['counted']} of {entry['lines']} lines counted"
                + (", includes estimates" if entry["estimates"] else "") + ")")
        print(text)
        for words in entry["not_counted"]:
            print(f"    no numbers yet: {words}")
        for problem in entry["problems"]:
            print(f"    {problem}")
        if targets:
            print("    left: " + ", ".join(f"{key} {value}" for key, value in entry["left"].items()))
    for where in unreadable:
        print(f"Could not read {where}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
