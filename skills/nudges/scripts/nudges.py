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

Run from anywhere inside the copy. Prints one JSON object:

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
                   this person before.
    encouragement  true when an encouragement could be said today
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
                   has since been cancelled, or is no longer there
    a_lot          null, or how much is on the go now ("started") and how
                   much was begun in the last two weeks ("begun_lately"),
                   when that is a lot
    last_said      the day the last nudge of any kind was said, or null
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
Nothing is said twice on one day. At "off" nothing is said or kept.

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

The numbers are for deciding. They are never said to the person, and never
written down: the skill says how a nudge is worded.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

LEVELS = {
    "light": {"between": 14, "again": [14, 28, 56], "encouragement": 14, "open": 2},
    "usual": {"between": 7, "again": [7, 14, 28], "encouragement": 7, "open": 3},
    "more": {"between": 3, "again": [4, 7, 14], "encouragement": 3, "open": 4},
}
KINDS = ("back", "slow-down", "low-energy", "encouragement", "set-aside")
STARTED_IS_A_LOT = 5
BEGUN_IS_A_LOT = 8
LATELY = 14
SETTLE = 56
LONGEST_REST = 364
SET_ASIDE_RESTS = 364


def find_copy(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file() and (folder / "records").is_dir():
            return folder
    return None


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def day_of(value: object) -> datetime.date | None:
    try:
        return datetime.date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def rows(path: Path) -> list[dict]:
    found = []
    for line in read(path).splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(row, dict) and row.get("sample") is not True:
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
        if fields.get("sample") == "true":
            continue
        added = git(copy, "log", "--diff-filter=A", "--format=%as", "--", path.relative_to(copy).as_posix()).split()
        kept.append({"id": path.stem, "name": fields.get("name", path.stem), "state": fields.get("state", "open"),
                     "about": fields.get("about", "").rstrip("/"), "kept": day_of(added[-1]) if added else None,
                     "asked": fields.get("asked", ""), "for": fields.get("for", "")})
    return kept


def a_lot(copy: Path, today: datetime.date) -> dict | None:
    interests = copy / "records" / "interests"
    pages = [*(interests / "tasks" / "tasks").glob("*.md"), *(interests / "projects" / "projects").glob("*.md")]
    mine = {path.relative_to(copy).as_posix(): front(path) for path in pages}
    mine = {path: fields for path, fields in mine.items() if fields.get("sample") != "true"}
    started = sum(1 for fields in mine.values() if fields.get("state") == "started")
    since = (today - datetime.timedelta(days=LATELY)).isoformat()
    begun = set()
    for line in git(copy, "log", f"--since={since}T00:00:00", "--diff-filter=A", "--name-only", "--format=",
                    "--", "records/interests").splitlines():
        parts = line.split("/")
        if line in mine and mine[line].get("state") not in ("done", "cancelled"):
            begun.add(line)
        elif len(parts) > 3 and parts[2] not in ("tasks", "projects") and (interests / parts[2]).is_dir():
            first = git(copy, "log", "--diff-filter=A", "--format=%as", "--", f"records/interests/{parts[2]}").split()
            if first and first[-1] >= since:
                begun.add(parts[2])
    if started >= STARTED_IS_A_LOT or len(begun) >= BEGUN_IS_A_LOT:
        return {"started": started, "begun_lately": len(begun)}
    return None


SETTING_LISTS = ("sources", "checkup_on", "nudges_without")


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md. A copy
    from before that page has them in settings.json."""
    page = copy / "settings.md"
    if not page.is_file():
        try:
            found = json.loads((copy / "settings.json").read_text(encoding="utf-8"))
            return found if isinstance(found, dict) else {}
        except (OSError, ValueError):
            return {}
    found = {}
    for line in page.read_text(encoding="utf-8").splitlines():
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
        if row.get("said") in KINDS:
            said.append((day, row["said"], str(row.get("about", "")).rstrip("/")))
    said.sort()
    last_said = said[-1][0] if said else None
    changes.sort(key=lambda change: change[0])
    level = setting if setting != "auto" else (changes[-1][1] if changes else "usual")
    result = {"setting": setting, "level": level, "without": without, "energy": energy, "say": None, "encouragement": False,
              "keep": [], "set_aside": [], "picked_up": [], "ended": [], "a_lot": None,
              "last_said": last_said.isoformat() if last_said else None, "drift": None}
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
            if not record.is_file() or page.get("state") == "cancelled":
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

    asked = since(("back", "slow-down", "low-energy", "set-aside"))
    if said_today or (asked is not None and asked < pace["between"]):
        return result

    if energy == "low":
        if "low-energy" not in without:
            helped = [{"nudge": nudge["id"], "name": nudge["name"]} for nudge in kept
                      if nudge["state"] != "cancelled" and not nudge["asked"]]
            result["say"] = {"kind": "low-energy", "from": helped}
        return result

    slowed = since(("slow-down",))
    if result["a_lot"] and "slow-down" not in without and (slowed is None or slowed >= pace["again"][-1]):
        result["say"] = {"kind": "slow-down"}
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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy (default: here)")
    parser.add_argument("--today", help="look as if it were this day (YYYY-MM-DD)")
    args = parser.parse_args()
    copy = find_copy(args.copy.resolve())
    if copy is None:
        print("nudges: this is not a Centered copy that is set up", file=sys.stderr)
        return 2
    today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
    print(json.dumps(look(copy, today), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
