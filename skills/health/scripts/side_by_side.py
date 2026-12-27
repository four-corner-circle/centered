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
"""Lay a stretch of days side by side: food, body readings and shopping.

    python3 side_by_side.py --from DATE --to DATE [--copy PATH] [--json]

Reads, in a personal instance of Centered, whichever of these are there:

    records/interests/food/log/           what was eaten, and when
    records/interests/body-readings/log/  readings such as hrv and weight
    records/interests/groceries/log/      trips to the shops
    records/interests/bowel-movements/log/  bowel movements and their Bristol type
    records/interests/health/log/         other health happenings

If the food-numbers skill is installed, its food_totals.py is run for the
calories, protein, carbohydrate and fat of each day. Installed means that
manifest.json lists it: its script can sit beside this one when the
person does not have it. An instance with no manifest.json yet, as when
someone is trying Centered, has every skill that is there. Nothing is
written.

    --from, --to  the days to cover, as YYYY-MM-DD. Always passed in,
                  because the clock on the machine may not be on the
                  person's time.
    --copy        the personal instance. Defaults to the current directory.
    --json        print JSON instead of a table.

One row for each day. "last ate" is the latest time of day on a food line
that has a time, and is empty when none has. A day with more than one
value for a reading shows them all, in order. "bowel" shows the Bristol
type of each movement that day, "?" for one with no type and "none" for a
day the person said they did not go.

Exit codes: 0 printed; 2 a date could not be read, or --to is before
--from.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path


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


def lines(folder: Path):
    if not folder.is_dir():
        return
    for path in sorted(folder.glob("*.jsonl")):
        for raw in read_page(path).split("\n"):
            try:
                line = json.loads(raw)
                at = str(line.get("at", ""))
                date.fromisoformat(at[:10])
            except ValueError:
                continue
            yield at, line


def installed(copy: Path, name: str) -> bool:
    """Whether the person has a skill: manifest.json lists every skill they
    have. With no manifest.json yet, every skill that is there counts."""
    try:
        manifest = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return True
    except (OSError, ValueError):
        return False
    listed = manifest.get("skills", []) if isinstance(manifest, dict) else []
    return any(isinstance(entry, dict) and entry.get("name") == name for entry in listed)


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
    parser = argparse.ArgumentParser(description="Lay a stretch of days side by side.")
    parser.add_argument("--from", dest="start", required=True, help="first day, YYYY-MM-DD")
    parser.add_argument("--to", dest="end", required=True, help="last day, YYYY-MM-DD")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="the personal instance (default: here)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()
    args.copy = the_copy(args.copy)

    try:
        start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    except ValueError as error:
        print(f"Could not read a date: {error}", file=sys.stderr)
        return 2
    if end < start:
        print("--to is before --from.", file=sys.stderr)
        return 2
    interests = args.copy / "records" / "interests"
    days: dict[str, dict] = {}
    day = start
    while day <= end:
        days[day.isoformat()] = {"date": day.isoformat(), "weekday": day.strftime("%a"), "food_lines": 0,
                                 "last_ate": None, "readings": {}, "bowel": [], "shops": 0, "other": []}
        day += timedelta(days=1)

    for at, line in lines(interests / "food" / "log"):
        row = days.get(at[:10])
        if row:
            row["food_lines"] += 1
            if len(at) > 10:
                row["last_ate"] = max(row["last_ate"] or "", at[11:16])
    names: list[str] = []
    for at, line in sorted(lines(interests / "body-readings" / "log"), key=lambda found: found[0]):
        row = days.get(at[:10])
        if row and "value" in line:
            name = str(line.get("reading", "reading"))
            if line.get("measure"):
                name += f" ({line['measure']})"
            if name not in names:
                names.append(name)
            value = str(line["value"]) + (f"/{line['over']}" if "over" in line else "")
            row["readings"].setdefault(name, []).append(value)
    for at, line in lines(interests / "groceries" / "log"):
        row = days.get(at[:10])
        if row and line.get("what") == "trip":
            row["shops"] += 1
    bowel = False
    for at, line in sorted(lines(interests / "bowel-movements" / "log"), key=lambda found: found[0]):
        row = days.get(at[:10])
        if row:
            bowel = True
            kind = line.get("bristol", "?")  # a list when one movement had more than one form
            kind = "+".join(str(part) for part in kind) if isinstance(kind, list) else str(kind)
            row["bowel"].append("none" if line.get("went") is False else kind)
    for at, line in lines(interests / "health" / "log"):
        row = days.get(at[:10])
        if row:
            row["other"].append(str(line.get("what", "")))

    counted = False
    # Numbers only for a person who has food-numbers: a removed skill's script
    # can still sit beside this one.
    totals = Path(__file__).resolve().parents[2] / "food-numbers" / "scripts" / "food_totals.py"
    if installed(args.copy, "food-numbers") and totals.is_file():
        ran = subprocess.run([sys.executable, str(totals), "--from", args.start, "--to", args.end,
                              "--copy", str(args.copy), "--json"], capture_output=True, text=True)
        if ran.returncode == 0:
            for found in json.loads(ran.stdout)["days"]:
                if found["counted"]:
                    counted = True
                    days[found["date"]]["food"] = {key: found[key] for key in ("kcal", "protein_g", "carbs_g", "fat_g")}
                    days[found["date"]]["food"]["lines_without_numbers"] = found["lines"] - found["counted"]

    if args.json:
        print(json.dumps({"days": list(days.values()), "readings": names}, indent=2))
        return 0
    head = ["day", "food lines", "last ate"]
    if counted:
        head += ["kcal", "protein g", "carbs g", "fat g"]
    head += names + (["bowel"] if bowel else []) + ["shops", "other"]
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    for row in days.values():
        cells = [f"{row['weekday']} {row['date']}", str(row["food_lines"] or ""), row["last_ate"] or ""]
        if counted:
            food = row.get("food")
            cells += [str(food[key]) if food else "" for key in ("kcal", "protein_g", "carbs_g", "fat_g")]
        cells += [", ".join(row["readings"].get(name, [])) for name in names]
        if bowel:
            cells.append(", ".join(row["bowel"]))
        cells += [str(row["shops"] or ""), "; ".join(row["other"])]
        print("| " + " | ".join(cells) + " |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
