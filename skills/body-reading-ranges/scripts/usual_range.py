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
"""Work out a person's own usual range for a body reading.

    python3 usual_range.py --reading NAME --on DATE [--days N]
                           [--copy PATH] [--json]

Reads records/interests/body-readings/log/*.jsonl in a personal instance of
Centered. Nothing is written: the range is worked out fresh every time.

    --reading  the reading's name as the log has it, such as hrv or weight
    --on       today's date for the person, YYYY-MM-DD. Always passed in,
               because the clock on the machine may not be on their time.
    --days     how far back the usual range looks. Defaults to 60.
    --copy     the personal instance. Defaults to the current directory.
    --json     print JSON instead of text.

Readings are only compared like with like, so they are grouped by their
"measure", "unit" and "from". For each group it prints:

    usual range  the middle half of the readings in that time (from the
                 25th to the 75th percentile), when there are at least 14
    seen         the lowest and highest in that time
    last 7 days  their average, when there are at least 3
    latest       the newest reading and whether it is under, inside or
                 over the usual range

With fewer than 14 readings there is no usual range yet, and it says so.

Exit codes: 0 printed; 1 no such reading in the log; 2 the date could not
be read.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from datetime import date, timedelta
from pathlib import Path

ENOUGH = 14


def tidy(value: float) -> float | int:
    value = round(value, 1)
    return int(value) if value == int(value) else value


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


def main() -> int:
    parser = argparse.ArgumentParser(description="Work out a person's own usual range for a body reading.")
    parser.add_argument("--reading", required=True, help="the reading's name, such as hrv")
    parser.add_argument("--on", required=True, help="today's date for the person, YYYY-MM-DD")
    parser.add_argument("--days", type=int, default=60, help="how far back to look (default 60)")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="the personal instance (default: here)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()
    args.copy = the_copy(args.copy)

    try:
        today = date.fromisoformat(args.on)
    except ValueError as error:
        print(f"Could not read the date: {error}", file=sys.stderr)
        return 2
    since = today - timedelta(days=args.days)
    log = args.copy / "records" / "interests" / "body-readings" / "log"
    groups: dict[tuple, list] = {}
    for path in sorted(log.glob("*.jsonl")) if log.is_dir() else []:
        for raw in read_page(path).split("\n"):
            try:
                line = json.loads(raw)
                at = str(line.get("at", ""))
                day = date.fromisoformat(at[:10])
                value = float(line["value"])
            except (ValueError, KeyError, TypeError):
                continue
            if str(line.get("reading", "")).lower() != args.reading.lower() or not since <= day <= today:
                continue
            key = (line.get("measure"), line.get("unit"), line.get("from"))
            groups.setdefault(key, []).append((at, day, value))
    if not groups:
        print(f"No '{args.reading}' readings in the last {args.days} days.", file=sys.stderr)
        return 1

    report = []
    for (measure, unit, source), readings in sorted(groups.items(), key=lambda g: -len(g[1])):
        readings.sort()
        values = [value for _, _, value in readings]
        latest_at, _, latest = readings[-1]
        week = [value for _, day, value in readings if day > today - timedelta(days=7)]
        row = {
            "reading": args.reading, "measure": measure, "unit": unit, "from": source,
            "readings": len(values),
            "seen": {"lowest": tidy(min(values)), "highest": tidy(max(values))},
            "last_7_days_average": tidy(statistics.fmean(week)) if len(week) >= 3 else None,
            "latest": {"at": latest_at, "value": tidy(latest)},
            "usual_range": None,
        }
        if len(values) >= ENOUGH:
            low, _, high = statistics.quantiles(values, n=4, method="inclusive")
            row["usual_range"] = {"from": tidy(low), "to": tidy(high)}
            row["latest"]["sits"] = "under" if latest < low else "over" if latest > high else "inside"
        report.append(row)

    if args.json:
        print(json.dumps({"on": today.isoformat(), "looked_back_days": args.days, "groups": report}, indent=2))
        return 0
    for row in report:
        label = ", ".join(str(v) for v in (row["measure"], row["unit"], row["from"]) if v) or "no details"
        print(f"{args.reading} ({label}): {row['readings']} readings in the last {args.days} days")
        if row["usual_range"]:
            print(f"  usual range: {row['usual_range']['from']} to {row['usual_range']['to']}")
        else:
            print(f"  no usual range yet: it takes {ENOUGH} readings and there are {row['readings']}")
        print(f"  seen: {row['seen']['lowest']} to {row['seen']['highest']}")
        if row["last_7_days_average"] is not None:
            print(f"  last 7 days average: {row['last_7_days_average']}")
        sits = f", {row['latest']['sits']} the usual range" if "sits" in row["latest"] else ""
        print(f"  latest: {row['latest']['value']} on {row['latest']['at']}{sits}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
