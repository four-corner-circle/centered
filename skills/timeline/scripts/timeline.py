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
"""Gather what the records say about a day, set a day out in steps, or add
up time spent on something.

    python3 timeline.py day DATE [--to DATE] [--copy PATH]
    python3 timeline.py spans DATE [--from HH:MM] [--until HH:MM] [--copy PATH]
    python3 timeline.py spent LINK --from DATE [--to DATE] [--copy PATH]

Reads every record under records/ in a personal instance of Centered, but not
what Centered keeps there for its own use: the nudges it said, when the person
was worn out, and what it offered to make for them. Nothing is written: the
timeline keeps nothing of its own.

day     prints, as JSON, everything dated on each day from DATE to --to
        (default: the same day), in time order:
          - each log line whose day it is: its "day" if it has one, or
            else the day of its "at" (or "on", for a game ahead), and each
            line whose "at" to "until" runs over the day;
          - each record whose "when", "until", "after", "by" or "ended"
            falls on the day;
          - each record on the days between its "when" and its "until",
            such as a week away, with "goes_on": "day 3 of 7". One that was
            called off or ended sooner is on none of the days that were
            left, its "until" among them;
          - each step of a task whose own "when" falls on the day, as
            "step";
          - each birthday and other date that comes round every year, from
            "born" and "dates" on a person's record, as "yearly";
          - each of those dates marked "once: true", as "once", on its own
            day and in no other year.
        What is known only by its month or its year is on no day: it is
        there once, with "loose": true, under that month or year, such as
        "2027-03". Of several days, one with nothing on it is left out.
        Exports kept under an exports/ folder are never read.

spans   prints, as JSON, DATE set out in steps of a quarter of an hour, from
        --from, when the person's day started, to --until. Left out, they are
        the first and the last time anything was recorded that day. A step
        belongs to whatever was going on at its middle: a log line from its
        "at" to its "until", or a plan marked done, from its "when" to its
        "until". Steps that hold the same things join into one span, and steps
        that hold nothing join into a gap ("gap": true). Two lines are the
        same thing when everything but their times is the same. A moment,
        which has a time and no end, and a plan not marked done fill no time:
        each is listed with the span or gap it falls in, under "moments" or
        "planned". What falls before --from or after --until is listed under
        "outside", and lines about the day with no time on it, or written on
        another day, under "no_time". Times are read as they are written: the
        person's own time when it happened. A day here runs from midnight to
        midnight.

spent   prints, as JSON, the time from DATE to --to that went on LINK (a
        link such as interests/projects/projects/redo-the-spare-room): every
        log line and every record whose "about" holds LINK, or holds a task
        whose "project" is LINK. Time is "until" minus "at", or "hours".
        What is about LINK and has no time is listed as not counted, and so
        is a plan not marked done: one that was called off, is still to
        come, or was never said to have happened. Hours known only by a
        month or a year are counted when all of it that has come by today
        is asked for. When only a part of it is, they are listed as not
        counted, with their "hours". A line marked "best_guess" is counted,
        with "best_guess": true beside it, and the hours that rest on
        guesses are added up as "best_guess_hours".

Days are passed in as YYYY-MM-DD, because the clock on the machine may not
be on the person's time. Today is taken in the time zone on their settings
page.

Exit codes: 0 printed; 1 there are no records in the instance; 2 a date or a
time could not be read.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zoneinfo
from datetime import date, datetime, timedelta
from pathlib import Path

DATED = ("when", "until", "after", "by", "ended")
# Tables that hold no days, and what Centered keeps for its own use.
SKIP = {"words.jsonl", "relationships.jsonl", "nudges.jsonl", "skill-ideas.jsonl"}
RETIRED = ("retired", "cancelled")  # "cancelled" is the word "retired" had before


def scalar(value: str):
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        return [part.strip().strip('"') for part in value[1:-1].split(",") if part.strip()]
    return value.strip('"').strip("'")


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
    """The fields at the top of a record, with one level of lists of mappings (`dates`)."""
    try:
        text = read_page(path)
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


def over(fields: dict, day: str) -> bool:
    """Whether something that was to run on to this day was called off, or had
    ended before it. With no first day kept, only "ended" tells: "until" may
    be the day a thing of theirs left them."""
    when, ended = (str(fields.get(key) or "")[:10] for key in ("when", "ended"))
    return when != day and (when > "" and fields.get("state") in RETIRED or "" < ended < day[:len(ended)])


def goes_on(fields: dict, day: str) -> str | None:
    """Which day of something this is, such as "day 3 of 7", on the days
    between its first and its last. None on those two and on any other, and
    where it was called off or had ended by then."""
    first, last = (moment(str(fields.get(key) or "")[:10]) for key in ("when", "until"))
    this = moment(day)
    if first is None or last is None or not first < this < last or over(fields, day):
        return None
    return f"day {(this - first).days + 1} of {(last - first).days + 1}"


def log_lines(records: Path):
    for path in sorted(records.rglob("*.jsonl")):
        if "exports" in path.relative_to(records).parts or path.name in SKIP:
            continue
        for number, raw in enumerate(read_page(path).split("\n"), 1):
            try:
                line = json.loads(raw) if raw.strip() else None
            except json.JSONDecodeError:
                line = None
            if isinstance(line, dict):
                yield f"{path.relative_to(records).as_posix()}:{number}", line


def pages(records: Path):
    for path in sorted(records.rglob("*.md")):
        if "exports" in path.relative_to(records).parts:
            continue
        fields = frontmatter(path)
        if fields:
            yield path.relative_to(records).with_suffix("").as_posix(), fields


def gather_day(records: Path, day: str) -> list[dict]:
    found = []
    for where, line in log_lines(records):
        first, last = days_of(line)
        if first and len(first) < 10 and day.startswith(first):
            found.append({"from": where, "time": first, "line": line, "loose": True})
        elif first and first <= day <= last:
            found.append({"from": where, "time": str(line.get("at") or line.get("time") or ""), **{"line": line}})
    for link, fields in pages(records):
        dated = [({"field": key}, fields.get(key)) for key in DATED]
        dated += [({"step": step}, step.get("when")) for step in fields.get("steps") or [] if isinstance(step, dict)]
        for what, value in dated:
            if not value or isinstance(value, list):
                continue
            if what == {"field": "until"} and over(fields, value[:10]):
                continue  # it was only the last day that was planned
            if value[:10] == day:
                found.append({"from": link, **what, "time": value, "name": fields.get("name"),
                              "state": fields.get("state")})
            elif len(value) < 10 and day.startswith(value):
                found.append({"from": link, **what, "time": value, "name": fields.get("name"),
                              "state": fields.get("state"), "loose": True})
        going = goes_on(fields, day)
        if going:
            found.append({"from": link, "goes_on": going, "time": day, "name": fields.get("name"),
                          "state": fields.get("state")})
        yearly = []
        born = str(fields.get("born") or "")
        if len(born) == 10 and born[5:] == day[5:]:
            yearly.append({"what": "birthday", "date": born})
        for entry in fields.get("dates") or []:
            if not isinstance(entry, dict):
                continue
            date = str(entry.get("date") or "")
            if str(entry.get("once")).lower() == "true":
                if date and (date[:10] == day or len(date) < 10 and day.startswith(date)):
                    found.append({"from": link, "name": fields.get("name"), "once": entry, "time": date,
                                  **({"loose": True} if len(date) < 10 else {})})
            elif date[-5:] == day[5:]:
                yearly.append(entry)
        for entry in yearly:
            found.append({"from": link, "name": fields.get("name"), "yearly": entry, "time": day})
    return sorted(found, key=lambda item: (len(item["time"]) > 10, item["time"]))


def stretch(records: Path, first: date, last: date) -> dict[str, list[dict]]:
    """Each day from the first to the last with something on it. What is known
    only by its month or its year is on none of them: it is given once, under
    that month or year. One day asked for by itself is there though empty."""
    days = {first.isoformat(): []} if first == last else {}
    day = first
    while day <= last:
        for item in gather_day(records, day.isoformat()):
            here = days.setdefault(item["time"] if item.get("loose") else day.isoformat(), [])
            if item not in here:
                here.append(item)
        day += timedelta(days=1)
    return dict(sorted(days.items()))


STEP = 15  # minutes: about a quarter of an hour
NOT_THE_THING = ("at", "until", "day", "hours", "source", "note")


def minute_of(value, day: str, end: bool = False) -> int | None:
    """Minutes from the day's midnight, as written, for a time on or around
    the day: a time before it is 0, one after it the day's end. None for a
    value with no time of day."""
    text = str(value or "")
    when = moment(text)
    if when is None or len(text) < 13:
        return None
    if text[:10] < day:
        return 0
    if text[:10] > day:
        return 24 * 60 if end else None
    return when.hour * 60 + when.minute


def clock(minutes: int) -> str:
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def set_out(records: Path, day: str, start: int | None = None, end: int | None = None) -> dict:
    timed, moments, planned, no_time = [], [], [], []
    for where, line in log_lines(records):
        first, last = days_of(line)
        if not first or not first <= day <= last:
            continue
        shown = {"from": where, "line": line}
        written = str(line.get("at") or "")
        begin = minute_of(written, day) if written[:10] <= day else None
        if line.get("day") and written[:10] != str(line["day"])[:10]:
            begin = None  # written on another day about this one
        if begin is None:
            no_time.append(shown)
            continue
        until = minute_of(line.get("until"), day, end=True)
        if until is not None and until > begin:
            key = json.dumps({k: v for k, v in line.items() if k not in NOT_THE_THING}, sort_keys=True)
            timed.append((begin, until, key, shown))
        else:
            moments.append((begin, shown))
    for link, fields in pages(records):
        when = str(fields.get("when") or "")
        if when[:10] != day:
            continue
        begin = minute_of(when, day)
        if begin is None:
            continue
        shown = {"from": link, "name": fields.get("name"), "when": when, "until": fields.get("until"),
                 "state": fields.get("state")}
        until = minute_of(fields.get("until"), day, end=True)
        if fields.get("state") == "done" and until is not None and until > begin:
            timed.append((begin, until, link, shown))
        else:
            planned.append((begin, shown))
    times = [a for a, *_ in timed] + [b for _, b, *_ in timed] + [a for a, _ in moments + planned]
    if start is None and times:
        start = min(times)
    if end is None and times:
        end = max(times)
    if start is None and end is not None:
        start = max(end - STEP, 0)
    if end is None and start is not None:
        end = start + STEP
    found = {"day": day, "from": None, "until": None, "spans": [], "no_time": no_time}
    if start is None or end is None:
        return found  # nothing recorded with a time, and no times given
    start = start // STEP * STEP
    end = max(-(-end // STEP) * STEP, start + STEP)
    found["from"], found["until"] = clock(start), clock(min(end, 24 * 60))
    spans: list[dict] = []
    for step in range(start, end, STEP):
        middle = step + STEP / 2
        here = [(begin, key, shown) for begin, until, key, shown in timed if begin <= middle < until]
        things = sorted({key for _, key, _ in here})
        if spans and spans[-1]["things"] == things:
            span = spans[-1]
        else:
            span = {"from": clock(step), "things": things, "lines": []}
            spans.append(span)
        span["to"] = clock(min(step + STEP, 24 * 60))
        for begin, _, shown in sorted(here, key=lambda item: item[0]):
            if shown not in span["lines"]:
                span["lines"].append(shown)
    placed = [shown for span in spans for shown in span["lines"]]
    outside = [shown for _, _, _, shown in sorted(timed, key=lambda item: item[0]) if shown not in placed]
    for name, items in (("moments", moments), ("planned", planned)):
        for begin, shown in sorted(items, key=lambda item: item[0]):
            span = next((s for s in spans if s["from"] <= clock(begin) < s["to"]), None)
            if span is None:
                outside.append(shown)
            else:
                span.setdefault(name, []).append(shown)
    for span in spans:
        if not span.pop("things"):
            span["gap"] = True
            del span["lines"]
        found["spans"].append({"from": span.pop("from"), "to": span.pop("to"), **span})
    if outside:
        found["outside"] = outside
    return found


def hhmm(value: str | None) -> int | None:
    """Minutes from midnight for HH:MM, up to 24:00."""
    if value is None:
        return None
    hours, sep, minutes = value.partition(":")
    if not (sep and hours.isdigit() and minutes.isdigit() and len(minutes) == 2):
        raise ValueError(f"not a time of day: {value!r}")
    total = int(hours) * 60 + int(minutes)
    if int(minutes) > 59 or total > 24 * 60:
        raise ValueError(f"not a time of day: {value!r}")
    return total


def their_today(copy: Path) -> date:
    """Today where the person is: in the time zone on their settings page,
    or by the machine's own clock when none is kept."""
    page = copy / "settings.md"
    text = read_page(page) if page.is_file() else ""
    found = re.search(r"^time_zone:[ \t]*(\S+)[ \t]*$", text, re.MULTILINE)
    if found:
        try:
            return datetime.now(zoneinfo.ZoneInfo(found.group(1))).date()
        except (zoneinfo.ZoneInfoNotFoundError, ValueError):
            pass
    return date.today()  # no time zone kept


def spent(records: Path, link: str, start: str, end: str, today: str) -> dict:
    tasks = {name for name, fields in pages(records) if fields.get("project") == link}
    targets = {link} | tasks

    def about(item: dict) -> bool:
        held = item.get("about") or []
        held = [held] if isinstance(held, str) else held
        return bool(targets & set(held))

    counted, not_counted, total, guessed = [], [], 0.0, 0.0
    # The first day after what is asked for. When that reaches today, no day after it has come yet.
    beyond = "9999" if end >= today else (date.fromisoformat(end) + timedelta(days=1)).isoformat()
    items = [(where, line) for where, line in log_lines(records)]
    items += [(name, {**fields, "at": fields.get("when")}) for name, fields in pages(records)
              if fields.get("when") and "about" in fields]
    for where, item in items:
        first, _ = days_of(item)
        loose = len(first) < 10  # known only by its month or its year
        last = str(item.get("until") or first)[:10] if loose and not item.get("day") else first
        if not about(item) or not first or first > end or last < start[:len(last)]:
            continue
        time = item.get("hours")
        try:
            time = float(time) if time not in (None, []) else hours_between(item.get("at"), item.get("until"))
        except ValueError:
            time = None
        if time is None or time < 0 or item.get("state", "done") != "done":
            not_counted.append(where)
            continue
        entry = {"from": where, "hours": time, "day": first}
        if item.get("best_guess") is True:
            entry["best_guess"] = True
        if loose and (start > f"{first}-01-01"[:10] or last >= beyond[:len(last)]):  # only a part of it is asked for
            not_counted.append({**entry, "until": last} if last != first else entry)
            continue
        total += time
        guessed += time if "best_guess" in entry else 0
        counted.append(entry)
    found = {"about": link, "from": start, "to": end, "hours": round(total, 2), "counted": counted,
             "not_counted": not_counted}
    if guessed:
        found["best_guess_hours"] = round(guessed, 2)
    return found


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
    parser = argparse.ArgumentParser(description="Gather a day, or time spent, from the records.",
                                     epilog="Exit codes: 0 printed; 1 no records; 2 a date or a time could not be read.")
    sub = parser.add_subparsers(dest="action", required=True)
    one = sub.add_parser("day", help="everything dated on a day")
    one.add_argument("date")
    one.add_argument("--to")
    one.add_argument("--copy", type=Path, default=Path.cwd())
    steps = sub.add_parser("spans", help="a day set out in steps of a quarter of an hour")
    steps.add_argument("date")
    steps.add_argument("--from", dest="start", help="when their day started, as HH:MM")
    steps.add_argument("--until", help="where to stop, as HH:MM")
    steps.add_argument("--copy", type=Path, default=Path.cwd())
    two = sub.add_parser("spent", help="time spent on something")
    two.add_argument("link")
    two.add_argument("--from", dest="start", required=True)
    two.add_argument("--to")
    two.add_argument("--today", help="today's date as YYYY-MM-DD, for testing")
    two.add_argument("--copy", type=Path, default=Path.cwd())
    args = parser.parse_args()
    args.copy = the_copy(args.copy)

    records = args.copy / "records"
    if not records.is_dir():
        print("There are no records in this instance.", file=sys.stderr)
        return 1
    if args.action == "spans":
        try:
            day = date.fromisoformat(args.date).isoformat()
            start, end = hhmm(args.start), hhmm(args.until)
        except ValueError as error:
            print(f"Could not read a date or a time: {error}", file=sys.stderr)
            return 2
        if start is not None and end is not None and end <= start:
            print("--until has to be later than --from.", file=sys.stderr)
            return 2
        print(json.dumps(set_out(records, day, start, end), indent=1, ensure_ascii=False))
        return 0
    try:
        first = date.fromisoformat(args.date if args.action == "day" else args.start)
        last = date.fromisoformat(args.to) if args.to else first
    except ValueError as error:
        print(f"Could not read a date: {error}", file=sys.stderr)
        return 2
    if args.action == "spent":
        print(json.dumps(spent(records, args.link.removesuffix(".md"), first.isoformat(), last.isoformat(),
                               args.today or their_today(args.copy).isoformat()), indent=1, ensure_ascii=False))
        return 0
    print(json.dumps(stretch(records, first, last), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
