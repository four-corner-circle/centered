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
"""Work out which nudge, if any, could be said today. Changes nothing.

    nudges.py [--copy PATH] [--today YYYY-MM-DD]

Run from anywhere inside the instance. Today is today where the person is, by
the time zone on their settings page, unless --today gives another day. Prints one JSON object:

    setting        "nudges" in settings.md: "auto" (also when it is not
                   there), or "off", "light", "usual" or "more"
    level          the level in force now. With a fixed setting it is that
                   setting, exactly and always. With "auto" it is the last
                   "level" line in records/personhood/nudges.jsonl, or
                   "usual" when there is none.
    without        the kinds they have asked not to get ("nudges_without")
    energy         "low" while the person has said they are worn out and
                   has not said they are better, otherwise "usual"
    say            the one nudge that could be said in this conversation,
                   or null. It has "kind", and for "back" the "nudge" (its
                   id), its "name" and "times_said". For "low-energy" it
                   has "from": the kept nudges that say what has helped
                   this person before. For "centering" it has "about" (a
                   corner, or "overall"), "side" ("too much" or "too
                   little"), "times_said", and "from": lines of theirs a
                   move back to center can point at, newest first.
    balance        where the person stands, or null before any line in the
                   records has "corners": "organize", "build", "craft",
                   "recover" and "overall", each from -3 to 3, with 0 the
                   center. For a corner, plus is too much of it and minus
                   too little. Overall, plus is pushing too hard and minus
                   not pushing enough. Both ends are a crash.
    encouragement  true when an encouragement could be said today
    offer          the offers the person said no to, or passed by, that have
                   rested long enough to come back by themselves today, in a
                   nudge's place. Each has "about", where it is kept, and its
                   "name". An empty list when none has. false when none may,
                   rested or not: by the pace below no nudge could be said,
                   or the person is worn out. The skill says what else it
                   takes, and which offers are not read here. One with
                   "settings" as "about" is a question that setup left for
                   later: whether a monthly summary may go to the makers.
    keep           interests that were kept steadily and have gone quiet,
                   with no nudge kept about them yet and room for one
    set_aside      kept nudges for things the person wanted and had no time
                   for (they have "asked"), that could be brought back when
                   the person has room. Each has the "nudge" (its id), its
                   "name", "for" (when they wanted it back, in their words,
                   or null) and "times_said". Never said first by "say":
                   the skill says what counts as room.
    picked_up      kept nudges whose thing has been picked up again since.
                   For one that was set aside: its task or project is now
                   "started" or "done".
    ended          kept nudges for things set aside whose task or project
                   has since been retired, or is no longer there
    a_lot          null, or how much is on the go now ("started") and how
                   much was begun in the last two weeks ("begun_lately"),
                   when that is a lot
    last_said      the day the last nudge of any kind was said, or an offer
                   came back by itself, or null
    drift          null, or the level to move to now, quietly: the level
                   was turned down or off a good while ago and nothing has
                   grated since. Only ever with "auto".

A fixed setting is honoured as it stands: "off" means no nudge, ever, and
nothing drifts. With "auto" the level is never lost for good. Each change
of level is a line in records/personhood/nudges.jsonl with "level" and
"why":

    why "grated"   a nudge annoyed them and the level went down a step.
                   After eight quiet weeks it drifts back up one step,
                   as far as "usual".
    level "off"    a rest, not an ending. After eight weeks it comes back
                   at "light". Each later "off" rests twice as long as the
                   one before, up to a year.
    why "asked"    they asked calmly for "light" or "more" as how they
                   want it. It stays.

The pace is in weeks and months, never hours and days:

    level   between any two   the same one again        encouragement
    light   14 days           14, 28, then 56 days      14 days
    usual    7 days            7, 14, then 28 days       7 days
    more     3 days            4,  7, then 14 days       3 days

The last gap repeats: a nudge keeps coming back until the person says no.
Nothing is said twice on one day. At "off" nothing is said, and nothing is
kept but for what they set aside.

An offer that came back by itself is a line with "said": "offer". It is not
one of the kinds, and it counts as a nudge between any two: it takes a
nudge's turn. Before that it rests, at any level: 14 days after the first time
it was made, 28 after the second, and 56 from then on. The offer of a home on
GitHub rests 7, 14, then 28 days, since until then all of it is in one place.
The days are those kept with it: "asked" in a "paused" question in
records/personhood/questions/, with each line here that says it came back by
itself, and "offered" in a line that rests in
records/personhood/skill-ideas.jsonl. With no day to be read, it is left out.
Whether a monthly summary may go to the people who make Centered is named there
too, from 28 days after the person agreed to the terms, and only while its line
on the settings page is empty: nobody has asked them yet.

A nudge for something set aside goes by "the same one again" only. It is
left out while the person is worn out: rest is not room. A year after it
was first brought back, it rests: it is no longer listed.

An interest has gone quiet when both of these are true:

    it was kept steadily   lines on at least eight different days across at
                           least three weeks, in the six weeks up to the last
                           line
    it has gone quiet      nothing for at least five days, and for at least
                           three times its usual gap

A lot is on the go when five or more tasks and projects are "started", or
eight or more tasks, projects and interests were begun in the last two
weeks. All of these numbers are a first guess.

Where they stand is counted from every line in records/ that has
"corners", from the first such line on, over the days on which anything was
kept. A day with nothing kept is not counted, so time away from Centered is
never read as anything:

    a drain     moves each of its corners outward, toward the end it came
                from ("from": "too much" or "too little"), one, two or three
                steps for small, medium or big. A drain with no side counts
                as from too much.
    a gain      moves each of its corners back toward 0 by its steps.
    overall     moves with every gain and drain: back toward 0 for a gain;
                for a drain, toward pushing too hard when it was too much
                Organize, Build or Craft, or too little Recover, and toward
                stalling out for the reverse.
    neglect     a corner with nothing for three times its usual gap, and at
                least seven days with anything kept, moves one step toward
                too little, and again after each such stretch. Overall moves
                with it while it moves. So a corner at too much comes back
                through 0 and goes on past it. From too little it does not
                come back by itself: a gain moves it back.
    "ef"        your own reading, beside theirs. Where the two differ, the
                one that leaves the count further from center counts.

A move back to center is offered for a corner, or overall, at least two steps
off center since an earlier day, when there is something of theirs to point
it at: toward a corner that has had too little, from what it gave them
before; away from one that has had too much, toward the one that has had
least and has something of theirs; overall, a way to ease off from
Recover, or an easy way in from the other three.

The numbers are for deciding. They are never said to the person, and never
written down: the skill says how a nudge is worded.
"""
from __future__ import annotations

import argparse
import datetime
import json
import math
import re
import statistics
import subprocess
import sys
import zoneinfo
from pathlib import Path

LEVELS = {
    "light": {"between": 14, "again": [14, 28, 56], "encouragement": 14, "open": 2},
    "usual": {"between": 7, "again": [7, 14, 28], "encouragement": 7, "open": 3},
    "more": {"between": 3, "again": [4, 7, 14], "encouragement": 3, "open": 4},
}
KINDS = ("back", "slow-down", "low-energy", "encouragement", "set-aside", "centering")
OFFER = "offer"  # what "said" is for an offer that came back by itself: it takes a nudge's turn
OFFER_RESTS = [14, 28, 56]  # the days before it comes back, longer each time: weeks or months, at any level
HOME = "personhood/questions/a-home-on-github"  # the one offer that comes sooner, as centered-setup says
HOME_RESTS = [7, 14, 28]
SUMMARY = "settings"  # the question on the monthly summary, which setup leaves for later
SUMMARY_WAITS = 28
STARTED_IS_A_LOT = 5
BEGUN_IS_A_LOT = 8
LATELY = 14
SETTLE = 56
LONGEST_REST = 364
SET_ASIDE_RESTS = 364
CORNERS = ("organize", "build", "craft", "recover")
STEPS = {"small": 1, "medium": 2, "big": 3}
SIDES = {"too much": 1, "too little": -1}
EDGE = 3
OFF_CENTER = 2
NEGLECT_FLOOR = 7
NEGLECT_TIMES = 3
POINT_AT = 3


HIDDEN = ".centered"  # the one folder, at the top of a person's repository, that holds their instance
# The state of a thing that is not going to happen, and "cancelled", the word it had before: a record
# may still hold that one.
RETIRED = ("retired", "cancelled")


def find_copy(start: Path) -> Path | None:
    """The instance a folder is in or holds: looked for from inside the instance's
    own folder, and from the folders above it."""
    for folder in [start, *start.parents]:
        copy = folder if folder.name == HIDDEN else folder / HIDDEN
        if (copy / "manifest.json").is_file():
            return copy
    return None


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


def read(path: Path) -> str:
    try:
        return read_page(path)
    except OSError:
        return ""


def day_of(value: object) -> datetime.date | None:
    try:
        return datetime.date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def rows(path: Path) -> list[dict]:
    found = []
    for line in read(path).split("\n"):
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(row, dict):
            found.append(row)
    return found


def front(path: Path) -> dict[str, str]:
    """The plain 'key: value' lines at the top of a record."""
    text = read(path)
    if not text.startswith("---"):
        return {}
    fields = {}
    for line in text[3:].partition("\n---")[0].splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip("\"'")
    return fields


def git(copy: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=copy, capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else ""


def days_with_lines(log: Path) -> list[datetime.date]:
    found = set()
    for path in sorted(log.glob("*.jsonl")):
        for row in rows(path):
            day = day_of(row.get("at", ""))
            if day:
                found.add(day)
    return sorted(found)


def gone_quiet(copy: Path, today: datetime.date) -> list[dict]:
    quiet = []
    interests = copy / "records" / "interests"
    for folder in sorted(interests.iterdir()) if interests.is_dir() else []:
        days = [day for day in days_with_lines(folder / "log") if day <= today]
        if not days:
            continue
        last = days[-1]
        recent = [day for day in days if (last - day).days < 42]
        weeks = {day.isocalendar()[:2] for day in recent}
        if len(recent) < 8 or len(weeks) < 3:
            continue
        usual = statistics.median((later - earlier).days for earlier, later in zip(recent, recent[1:]))
        silent = (today - last).days
        if silent < 5 or silent < 3 * usual:
            continue
        quiet.append({"interest": folder.name, "last": last.isoformat()})
    return quiet


def kept_nudges(copy: Path) -> list[dict]:
    kept = []
    for path in sorted((copy / "records" / "personhood" / "nudges").glob("*.md")):
        fields = front(path)
        added = git(copy, "log", "--diff-filter=A", "--format=%as", "--", path.relative_to(copy).as_posix()).split()
        kept.append({"id": path.stem, "name": fields.get("name", path.stem), "state": fields.get("state", "open"),
                     "about": fields.get("about", "").rstrip("/"), "kept": day_of(added[-1]) if added else None,
                     "asked": fields.get("asked", ""), "for": fields.get("for", "")})
    return kept


def a_lot(copy: Path, today: datetime.date) -> dict | None:
    interests = copy / "records" / "interests"
    pages = [*(interests / "tasks" / "tasks").glob("*.md"), *(interests / "projects" / "projects").glob("*.md")]
    mine = {path.relative_to(copy).as_posix(): front(path) for path in pages}
    started = sum(1 for fields in mine.values() if fields.get("state") == "started")
    since = (today - datetime.timedelta(days=LATELY)).isoformat()
    begun = set()
    # Each file by its path from the top of the instance, which is not the top of the repository it is in.
    for line in git(copy, "log", f"--since={since}T00:00:00", "--diff-filter=A", "--name-only", "--relative",
                    "--format=", "--", "records/interests").splitlines():
        parts = line.split("/")
        if line in mine and mine[line].get("state") not in ("done", *RETIRED):
            begun.add(line)
        elif len(parts) > 3 and parts[2] not in ("tasks", "projects") and (interests / parts[2]).is_dir():
            first = git(copy, "log", "--diff-filter=A", "--format=%as", "--", f"records/interests/{parts[2]}").split()
            if first and first[-1] >= since:
                begun.add(parts[2])
    if started >= STARTED_IS_A_LOT or len(begun) >= BEGUN_IS_A_LOT:
        return {"started": started, "begun_lately": len(begun)}
    return None


def corners_of(row: dict) -> list[str]:
    found = row.get("corners")
    return [corner for corner in found if corner in CORNERS] if isinstance(found, list) else []


def reading(value: object) -> tuple[str, int, int | None] | None:
    """One reading of a line: a "drain" or "gain", its steps, and for a drain its side (1 too much, -1 too little)."""
    if not isinstance(value, dict):
        return None
    for kind in ("drain", "gain"):
        item = value.get(kind)
        if item in (None, False, ""):
            continue
        item = item if isinstance(item, dict) else {}
        steps = STEPS.get(str(item.get("size", "")).strip().lower(), 1)
        side = SIDES.get(str(item.get("from", "")).strip().lower()) if kind == "drain" else None
        return kind, steps, side
    return None


def counted(row: dict) -> tuple[str, int, int] | None:
    """What a line counts as: theirs and yours, and where they differ, the one further from center."""
    readings = [found for found in (reading(row), reading(row.get("ef"))) if found]
    drains = [found for found in readings if found[0] == "drain"]
    if drains:
        side = next((found[2] for found in drains if found[2]), 1)
        return "drain", max(found[1] for found in drains), side
    if readings:
        return "gain", min(found[1] for found in readings), 0
    return None


def outward(value: int, steps: int, side: int) -> int:
    return max(-EDGE, min(EDGE, value + steps * side))


def toward_center(value: int, steps: int) -> int:
    return max(0, value - steps) if value > 0 else min(0, value + steps)


def overall_side(corner: str, side: int) -> int:
    """Too much Organize, Build or Craft, or too little Recover, is pushing too hard (1); the reverse is stalling out (-1)."""
    return -side if corner == "recover" else side


def where_they_stand(copy: Path, today: datetime.date) -> dict | None:
    lines = []
    for path in sorted((copy / "records").rglob("*.jsonl")):
        if path.name == "nudges.jsonl":
            continue
        for row in rows(path):
            day = day_of(row.get("at", ""))
            if day and day <= today:
                lines.append((day, row))
    lines.sort(key=lambda line: line[0])
    first = next((day for day, row in lines if corners_of(row)), None)
    if first is None:
        return None
    lines = [(day, row) for day, row in lines if day >= first]
    by_day: dict[datetime.date, list[dict]] = {}
    for day, row in lines:
        by_day.setdefault(day, []).append(row)
    days = sorted(by_day)
    stretch = {}
    for corner in CORNERS:
        touched = [n for n, day in enumerate(days) if any(corner in corners_of(row) for row in by_day[day])]
        gaps = [later - earlier for earlier, later in zip(touched, touched[1:])]
        usual = statistics.median(gaps) if len(gaps) >= 3 else 0
        stretch[corner] = max(NEGLECT_FLOOR, math.ceil(NEGLECT_TIMES * usual))

    count = {corner: 0 for corner in CORNERS}
    overall = 0
    quiet = {corner: 0 for corner in CORNERS}
    off: dict[str, tuple[int, datetime.date]] = {}
    for day in days:
        touched = set()
        for row in by_day[day]:
            corners = corners_of(row)
            touched.update(corners)
            move = counted(row) if corners else None
            if not move:
                continue
            kind, steps, side = move
            if kind == "gain":
                count.update({corner: toward_center(count[corner], steps) for corner in corners})
                overall = toward_center(overall, steps)
                continue
            count.update({corner: outward(count[corner], steps, side) for corner in corners})
            sides = {overall_side(corner, side) for corner in corners}
            if len(sides) == 1:
                overall = outward(overall, steps, sides.pop())
        for corner in CORNERS:
            quiet[corner] = 0 if corner in touched else quiet[corner] + 1
            if quiet[corner] >= stretch[corner]:
                quiet[corner] = 0
                before = count[corner]
                count[corner] = outward(before, 1, -1)
                if count[corner] != before:
                    overall = outward(overall, 1, overall_side(corner, -1))
        for target, value in [*count.items(), ("overall", overall)]:
            side = (value > 0) - (value < 0)
            if abs(value) < OFF_CENTER:
                off.pop(target, None)
            elif off.get(target, (0,))[0] != side:
                off[target] = (side, day)

    def point_at(corners: set[str]) -> list[dict]:
        gave, other, seen = [], [], set()
        for day, row in reversed(lines):
            what = str(row.get("what", "")).strip()
            if not what or what in seen or not corners & set(corners_of(row)):
                continue
            seen.add(what)
            move = counted(row)
            (gave if move and move[0] == "gain" else other).append({"at": day.isoformat(), "what": what})
        return (gave + other)[:POINT_AT]

    moves = []
    for target, (side, since) in off.items():
        if since >= today:
            continue
        if target == "overall":
            found = point_at({"recover"} if side > 0 else {"organize", "build", "craft"})
        elif side < 0:
            found = point_at({target})
        else:
            others = sorted((corner for corner in CORNERS if corner != target), key=lambda corner: count[corner])
            found = next((things for things in (point_at({corner}) for corner in others) if things), [])
        moves.append({"about": target, "side": "too much" if side > 0 else "too little", "since": since, "from": found})
    return {"balance": {**count, "overall": overall}, "moves": moves}


def rested(copy: Path, said: list[tuple[datetime.date, str, str]], today: datetime.date) -> list[dict]:
    """The offers the person said no to, or passed by, that have rested long enough, from the two places that keep one
    with its day: the questions, and the ideas for a skill of their own."""
    personhood = copy / "records" / "personhood"
    offers = []  # where each is kept, its name, and the days on which it was made, as far as they are known
    for page in sorted((personhood / "questions").glob("*.md")):
        fields, about = front(page), f"personhood/questions/{page.stem}"
        if fields.get("state") == "paused":
            came_back = [day for day, kind, what in said if kind == OFFER and what == about]
            offers.append((about, fields.get("name", page.stem), [day_of(fields.get("asked")), *came_back]))
    for row in rows(personhood / "skill-ideas.jsonl"):
        days = row["offered"] if isinstance(row.get("offered"), list) else []
        # A line from before an offer could rest is read as one that does, as skill-maker says.
        if row.get("state") in ("paused", *RETIRED) or (row.get("state") == "open" and not days):
            offers.append(("personhood/skill-ideas", str(row.get("idea", "")), [day_of(day) for day in days or [row.get("at")]]))
    found = []
    for about, name, days in offers:
        rests = HOME_RESTS if about == HOME else OFFER_RESTS
        if None not in days and (today - max(days)).days >= rests[min(len(days), len(rests)) - 1]:
            found.append({"about": about, "name": name})
    return found


def left_for_later(copy: Path, today: datetime.date) -> list[dict]:
    """The one question that setup leaves for later: whether a short summary may
    go to the people who make Centered. Its line on the settings page is empty
    until somebody asks. An instance from before has an answer there."""
    if not re.search(r"(?m)^telemetry:[ \t]*$", read(copy / "settings.md")):
        return []
    try:
        began = day_of(json.loads(read(copy / "manifest.json"))["accepted"]["on"])
    except (ValueError, KeyError, TypeError):
        return []
    return [{"about": SUMMARY, "name": "May a short summary go back to the people who make 4C² Centered?"}] \
        if began and (today - began).days >= SUMMARY_WAITS else []


SETTING_LISTS = ("sources", "checkup_on", "nudges_without")


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md."""
    page = copy / "settings.md"
    if not page.is_file():
        return {}
    found = {}
    for line in read_page(page).splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if not match or not match.group(2).strip():
            continue
        key, value = match.group(1), match.group(2).strip()
        found[key] = [part.strip() for part in value.split(",") if part.strip()] if key in SETTING_LISTS else value
    return found


def look(copy: Path, today: datetime.date) -> dict:
    settings = read_settings(copy)
    setting = settings.get("nudges", "auto")
    setting = setting if setting in ("auto", "off", *LEVELS) else "auto"
    without = [kind for kind in settings.get("nudges_without", []) if kind in KINDS]

    said = []
    changes = []
    energy = "usual"
    for row in rows(copy / "records" / "personhood" / "nudges.jsonl"):
        day = day_of(row.get("at", ""))
        if day is None or day > today:
            continue
        if row.get("energy") in ("low", "usual"):
            energy = row["energy"]
        if row.get("level") in ("off", *LEVELS):
            changes.append((day, row["level"], row.get("why", "asked")))
        if row.get("said") in (*KINDS, OFFER):
            said.append((day, row["said"], str(row.get("about", "")).rstrip("/")))
    said.sort()
    last_said = said[-1][0] if said else None
    changes.sort(key=lambda change: change[0])
    level = setting if setting != "auto" else (changes[-1][1] if changes else "usual")
    result = {"setting": setting, "level": level, "without": without, "energy": energy, "say": None, "encouragement": False,
              "offer": False, "keep": [], "set_aside": [], "picked_up": [], "ended": [], "a_lot": None,
              "last_said": last_said.isoformat() if last_said else None, "drift": None, "balance": None}
    stand = where_they_stand(copy, today)
    if stand:
        result["balance"] = stand["balance"]
    if setting == "auto" and changes:
        day, _, why = changes[-1]
        waited = (today - day).days
        if level == "off":
            rest = min(SETTLE * 2 ** (sum(1 for change in changes if change[1] == "off") - 1), LONGEST_REST)
            if waited >= rest:
                result["drift"] = "light"
        elif level == "light" and why != "asked" and waited >= SETTLE:
            result["drift"] = "usual"
    if level == "off":
        return result

    pace = LEVELS[level]
    kept = kept_nudges(copy)
    open_ones = [nudge for nudge in kept if nudge["state"] == "open"]
    interests = copy / "records" / "interests"

    def times_said(kind: str, nudge: dict) -> list[datetime.date]:
        return [day for day, said_kind, about in said if said_kind == kind and about == f"personhood/nudges/{nudge['id']}"]

    still_quiet = []
    waiting = []
    for nudge in open_ones:
        if nudge["asked"]:
            record = copy / "records" / f"{nudge['about']}.md"
            page = front(record)
            if not record.is_file() or page.get("state") in RETIRED:
                result["ended"].append(nudge["id"])
            elif page.get("state") in ("started", "done"):
                result["picked_up"].append(nudge["id"])
            else:
                waiting.append(nudge)
            continue
        folder = interests / nudge["about"].removeprefix("interests/").split("/")[0]
        days = days_with_lines(folder / "log") if nudge["about"].startswith("interests/") else []
        if nudge["kept"] and any(nudge["kept"] < day <= today for day in days):
            result["picked_up"].append(nudge["id"])
        else:
            still_quiet.append(nudge)

    if "back" not in without and energy == "usual":
        known = {nudge["about"] for nudge in kept}
        room = pace["open"] - len(still_quiet)
        fresh = [entry for entry in gone_quiet(copy, today) if f"interests/{entry['interest']}" not in known]
        result["keep"] = fresh[:max(room, 0)]

    result["a_lot"] = a_lot(copy, today)

    if "set-aside" not in without and energy == "usual" and last_said != today:
        due = []
        for nudge in waiting:
            times = times_said("set-aside", nudge)
            if not times:
                due.append((0, datetime.date.min, nudge, 0))
            elif (today - times[0]).days >= SET_ASIDE_RESTS:
                continue
            elif (today - times[-1]).days >= pace["again"][min(len(times), len(pace["again"])) - 1]:
                due.append((1, times[-1], nudge, len(times)))
        due.sort(key=lambda item: (item[0], item[1], item[2]["id"]))
        result["set_aside"] = [{"nudge": nudge["id"], "name": nudge["name"], "for": nudge["for"] or None,
                                "times_said": count} for _, _, nudge, count in due]

    def since(kinds: tuple[str, ...]) -> int | None:
        days = [day for day, kind, _ in said if kind in kinds]
        return (today - days[-1]).days if days else None

    cheered = since(("encouragement",))
    said_today = last_said == today
    result["encouragement"] = ("encouragement" not in without and not said_today
                               and (cheered is None or cheered >= pace["encouragement"]))

    asked = since(("centering", "back", "slow-down", "low-energy", "set-aside", OFFER))
    if said_today or (asked is not None and asked < pace["between"]):
        return result

    result["offer"] = energy == "usual" and [*rested(copy, said, today), *left_for_later(copy, today)]
    if energy == "low":
        if "low-energy" not in without:
            helped = [{"nudge": nudge["id"], "name": nudge["name"]} for nudge in kept
                      if nudge["state"] not in RETIRED and not nudge["asked"]]
            result["say"] = {"kind": "low-energy", "from": helped}
        return result

    moves = []
    for move in stand["moves"] if stand and "centering" not in without else []:
        times = [day for day, kind, about in said if kind == "centering" and about == move["about"] and day >= move["since"]]
        if not move["from"] or (times and (today - times[-1]).days < pace["again"][min(len(times), len(pace["again"])) - 1]):
            continue
        moves.append({"kind": "centering", "about": move["about"], "side": move["side"], "from": move["from"],
                      "times_said": len(times), "since": move["since"]})
    moves.sort(key=lambda move: (move["about"] != "overall", -abs(result["balance"][move["about"]]), move["since"], move["about"]))
    for move in moves:
        del move["since"]
    if moves and moves[0]["about"] == "overall":
        result["say"] = moves[0]
        return result

    slowed = since(("slow-down",))
    if result["a_lot"] and "slow-down" not in without and (slowed is None or slowed >= pace["again"][-1]):
        result["say"] = {"kind": "slow-down"}
        return result

    if moves:
        result["say"] = moves[0]
        return result

    if "back" not in without:
        due = []
        for nudge in still_quiet:
            times = times_said("back", nudge)
            if not times:
                due.append((0, datetime.date.min, nudge))
            elif (today - times[-1]).days >= pace["again"][min(len(times), len(pace["again"])) - 1]:
                due.append((1, times[-1], nudge))
        if due:
            _, _, nudge = min(due, key=lambda item: (item[0], item[1], item[2]["id"]))
            result["say"] = {"kind": "back", "nudge": nudge["id"], "name": nudge["name"],
                             "times_said": len(times_said("back", nudge))}
    return result


def their_today(copy: Path) -> datetime.date:
    """Today where the person is: in the time zone on their settings page,
    or by the machine's own clock when none is kept."""
    page = copy / "settings.md"
    text = read_page(page) if page.is_file() else ""
    found = re.search(r"^time_zone:[ \t]*(\S+)[ \t]*$", text, re.MULTILINE)
    if found:
        try:
            return datetime.datetime.now(zoneinfo.ZoneInfo(found.group(1))).date()
        except (zoneinfo.ZoneInfoNotFoundError, ValueError):
            pass
    return datetime.date.today()  # no time zone kept


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance (default: here)")
    parser.add_argument("--today", help="look as if it were this day (YYYY-MM-DD)")
    args = parser.parse_args()
    copy = find_copy(args.copy.resolve())
    if copy is None:
        print("nudges: this is not a Centered instance that is set up", file=sys.stderr)
        return 2
    today = datetime.date.fromisoformat(args.today) if args.today else their_today(copy)
    print(json.dumps(look(copy, today), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
