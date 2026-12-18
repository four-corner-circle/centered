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
"""Gather what the records say about a day, or add up time spent on something.

    python3 timeline.py day DATE [--to DATE] [--copy PATH]
    python3 timeline.py spent LINK --from DATE [--to DATE] [--copy PATH]

Reads every record under records/ in a personal copy of Centered. Nothing
is written: the timeline keeps nothing of its own.

day     prints, as JSON, everything dated on each day from DATE to --to
        (default: the same day), in time order:
          - each log line whose day it is: its "day" if it has one, or
            else the day of its "at" (or "on", for a game ahead), and each
            line whose "at" to "until" runs over the day;
          - each record whose "when", "until", "after", "by" or "ended"
            falls on the day; a looser date, such as "2027-03", is
            included with "loose": true;
          - each birthday and other date that comes round every year, from
            "born" and "dates" on a person's record.
        Exports kept under an exports/ folder are never read.

spent   prints, as JSON, the time from DATE to --to that went on LINK (a
        link such as interests/projects/projects/redo-the-spare-room): every
        log line and every record whose "about" holds LINK, or holds a task
        whose "project" is LINK. Time is "until" minus "at", or "hours".
        What is about LINK and has no time is listed as not counted.

Days are passed in as YYYY-MM-DD, because the clock on the machine may not
be on the person's time.

Exit codes: 0 printed; 1 there are no records in the copy; 2 a date could
not be read.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

DATED = ("when", "until", "after", "by", "ended")
SKIP = {"words.jsonl", "relationships.jsonl"}


def scalar(value: str):
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        return [part.strip().strip('"') for part in value[1:-1].split(",") if part.strip()]
    return value.strip('"').strip("'")


def frontmatter(path: Path) -> dict:
    """The fields at the top of a record, with one level of lists of mappings (`dates`)."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return {}
    if not text.startswith("---"):
        return {}
    fields: dict = {}
    current = None
    for line in text[3:].split("\n---", 1)[0].splitlines():
        if not line.strip():
            continue
        if not line.startswith((" ", "-")):
            key, sep, value = line.partition(":")
            if sep:
                current = key.strip()
                fields[current] = scalar(value) if value.strip() else []
            continue
        stripped = line.strip()
        if current is None or not isinstance(fields.get(current), list):
            continue
        if stripped.startswith("- "):
            item = stripped[2:]
            key, sep, value = item.partition(":")
            fields[current].append({key.strip(): scalar(value)} if sep and not item.startswith('"') else scalar(item))
        elif fields[current] and isinstance(fields[current][-1], dict):
            key, sep, value = stripped.partition(":")
            if sep:
                fields[current][-1][key.strip()] = scalar(value)
    return fields


def moment(value) -> datetime | None:
    try:
        return datetime.fromisoformat(str(value))
    except ValueError:
        return None


def hours_between(start, end) -> float | None:
    a, b = moment(start), moment(end)
    if a is None or b is None or len(str(start)) < 13 or len(str(end)) < 13:
        return None
    if (a.tzinfo is None) != (b.tzinfo is None):
        a, b = a.replace(tzinfo=None), b.replace(tzinfo=None)
    return round((b - a).total_seconds() / 3600, 2)


def days_of(line: dict) -> tuple[str, str]:
    """First and last day a log line is about."""
    if line.get("day"):
        return str(line["day"])[:10], str(line["day"])[:10]
    start = str(line.get("at") or line.get("on") or "")[:10]
    end = str(line.get("until") or "")[:10]
    return start, end if len(end) == 10 and end > start else start


def log_lines(records: Path):
    for path in sorted(records.rglob("*.jsonl")):
        if "exports" in path.relative_to(records).parts or path.name in SKIP:
            continue
        for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            try:
                line = json.loads(raw) if raw.strip() else None
            except json.JSONDecodeError:
                line = None
            if isinstance(line, dict):
                yield f"{path.relative_to(records)}:{number}", line


def pages(records: Path):
    for path in sorted(records.rglob("*.md")):
        if "exports" in path.relative_to(records).parts:
            continue
        fields = frontmatter(path)
        if fields:
            yield str(path.relative_to(records).with_suffix("")), fields


def gather_day(records: Path, day: str) -> list[dict]:
    found = []
    for where, line in log_lines(records):
        first, last = days_of(line)
        if first and first <= day <= last:
            found.append({"from": where, "time": str(line.get("at") or line.get("time") or ""), **{"line": line}})
    for link, fields in pages(records):
        for key in DATED:
            value = str(fields.get(key) or "")
            if not value or isinstance(fields.get(key), list):
                continue
            if value[:10] == day:
                found.append({"from": link, "field": key, "time": value, "name": fields.get("name"),
                              "state": fields.get("state")})
            elif len(value) < 10 and day.startswith(value):
                found.append({"from": link, "field": key, "time": value, "name": fields.get("name"),
                              "state": fields.get("state"), "loose": True})
        yearly = []
        born = str(fields.get("born") or "")
        if len(born) == 10 and born[5:] == day[5:]:
            yearly.append({"what": "birthday", "date": born})
        for entry in fields.get("dates") or []:
            if isinstance(entry, dict) and str(entry.get("date", ""))[-5:] == day[5:]:
                yearly.append(entry)
        for entry in yearly:
            found.append({"from": link, "name": fields.get("name"), "yearly": entry, "time": day})
    return sorted(found, key=lambda item: (len(item["time"]) > 10, item["time"]))


def spent(records: Path, link: str, start: str, end: str) -> dict:
    tasks = {name for name, fields in pages(records) if fields.get("project") == link}
    targets = {link} | tasks

    def about(item: dict) -> bool:
        held = item.get("about") or []
        held = [held] if isinstance(held, str) else held
        return bool(targets & set(held))

    counted, not_counted, total = [], [], 0.0
    items = [(where, line) for where, line in log_lines(records)]
    items += [(name, {**fields, "at": fields.get("when")}) for name, fields in pages(records)
              if fields.get("when") and "about" in fields]
    for where, item in items:
        first, _ = days_of(item)
        if not about(item) or not first or not start <= first <= end:
            continue
        time = item.get("hours")
        try:
            time = float(time) if time is not None else hours_between(item.get("at"), item.get("until"))
        except ValueError:
            time = None
        if time is None:
            not_counted.append(where)
            continue
        total += time
        counted.append({"from": where, "hours": time, "day": first})
    return {"about": link, "from": start, "to": end, "hours": round(total, 2), "counted": counted,
            "not_counted": not_counted}


def main() -> int:
    parser = argparse.ArgumentParser(description="Gather a day, or time spent, from the records.",
                                     epilog="Exit codes: 0 printed; 1 no records; 2 a date could not be read.")
    sub = parser.add_subparsers(dest="action", required=True)
    one = sub.add_parser("day", help="everything dated on a day")
    one.add_argument("date")
    one.add_argument("--to")
    one.add_argument("--copy", type=Path, default=Path.cwd())
    two = sub.add_parser("spent", help="time spent on something")
    two.add_argument("link")
    two.add_argument("--from", dest="start", required=True)
    two.add_argument("--to")
    two.add_argument("--copy", type=Path, default=Path.cwd())
    args = parser.parse_args()

    records = args.copy / "records"
    if not records.is_dir():
        print("There are no records in this copy.", file=sys.stderr)
        return 1
    try:
        first = date.fromisoformat(args.date if args.action == "day" else args.start)
        last = date.fromisoformat(args.to) if args.to else first
    except ValueError as error:
        print(f"Could not read a date: {error}", file=sys.stderr)
        return 2
    if args.action == "spent":
        print(json.dumps(spent(records, args.link.removesuffix(".md"), first.isoformat(), last.isoformat()),
                         indent=1, ensure_ascii=False))
        return 0
    days, day = {}, first
    while day <= last:
        days[day.isoformat()] = gather_day(records, day.isoformat())
        day += timedelta(days=1)
    print(json.dumps(days, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
