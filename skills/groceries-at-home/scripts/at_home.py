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
"""Lay out what was bought, and what has happened to it since.

    python3 at_home.py --on DATE [--days N] [--copy PATH] [--json]

Reads the groceries log (records/interests/groceries/log/*.jsonl) and, if
there is one, the food log (records/interests/food/log/*.jsonl) in a
personal instance of Centered. Nothing is written, and nothing here is a stock
count: it is the evidence for a likely picture.

    --on    today's date for the person, YYYY-MM-DD. Always passed in,
            because the clock on the machine may not be on their time.
    --days  how far back to look. Defaults to 60.
    --copy  the personal instance. Defaults to the current directory.
    --json  print JSON instead of text.

For each item bought or mentioned in that time it prints:

    last bought   the day, how many days ago, and the amount if one was said
    usual gap     the middle number of days between buying it, when it has
                  been bought three times or more
    mentions      how many food-log lines since then mention it
    said          the latest "out" or "have" the person told us, if any
    call          one of: out (they said so), have (they said so),
                  probably there, probably low or gone, not known

The call uses only the dates and, for a trip and a word of theirs on one
day, which of the two stands last in the log. Whether something keeps (rice
does, spinach does not) is left to whoever reads this.

Exit codes: 0 printed; 1 there is no groceries log in the instance; 2 the
date could not be read.
"""

from __future__ import annotations

import argparse
import json
import statistics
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
                day = date.fromisoformat(str(line.get("at", ""))[:10])
            except ValueError:
                continue
            yield day, line


def stem(word: str) -> str:
    word = word.lower().strip()
    for ending in ("ies", "es", "s"):
        if word.endswith(ending) and len(word) > len(ending) + 2:
            return word[: -len(ending)]
    return word


def mentions(item: str, text: str) -> bool:
    words = [stem(w) for w in item.split()]
    said = [stem(w.strip(".,;:()")) for w in text.split()]
    return all(w in said for w in words)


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
    parser = argparse.ArgumentParser(description="Lay out what was bought and what has happened to it since.")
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
    interests = args.copy / "records" / "interests"
    log = interests / "groceries" / "log"
    if not log.is_dir():
        print("There is no groceries log in this instance.", file=sys.stderr)
        return 1
    since = today - timedelta(days=args.days)

    items: dict[str, dict] = {}

    def entry(name: str) -> dict:
        return items.setdefault(name.lower().strip(), {"bought": [], "amount": None, "said": None, "bought_since": False})

    for day, line in lines(log):
        if not since <= day <= today:
            continue
        what = line.get("what")
        if what == "trip":
            for bought in line.get("bought", []):
                name = bought.get("item") if isinstance(bought, dict) else bought
                if not name:
                    continue
                found = entry(name)
                found["bought"].append(day)
                found["bought_since"] = True
                found["amount"] = bought.get("amount") if isinstance(bought, dict) else None
        elif what in ("out", "have") and line.get("item"):
            entry(line["item"]).update(said=(day, what, line.get("note")), bought_since=False)

    eaten = [(day, " ".join([str(line.get("ate", ""))]
                            + [str(part.get("food", "")).rsplit("/", 1)[-1].replace("-", " ") + " " + str(part.get("what", ""))
                               for part in line.get("parts") or []]))
             for day, line in lines(interests / "food" / "log") if since <= day <= today]

    report = []
    for name in sorted(items):
        found = items[name]
        days = sorted(found["bought"])
        last = days[-1] if days else None
        gaps = [(b - a).days for a, b in zip(days, days[1:]) if (b - a).days > 0]
        usual = round(statistics.median(gaps)) if len(gaps) >= 2 else None
        said = found["said"]
        start = max([d for d in (last, said[0] if said else None) if d], default=since)
        count = sum(1 for day, text in eaten if day >= start and mentions(name, text))
        if said and (last is None or said[0] > last or said[0] == last and not found["bought_since"]):
            call = said[1]
        elif last is None:
            call = "not known"
        elif usual is None:
            call = "not known"
        elif (today - last).days >= usual:
            call = "probably low or gone"
        else:
            call = "probably there"
        report.append({
            "item": name,
            "last_bought": last.isoformat() if last else None,
            "days_ago": (today - last).days if last else None,
            "amount": found["amount"],
            "times_bought": len(days),
            "usual_gap_days": usual,
            "eaten_since": count,
            "said": {"at": said[0].isoformat(), "what": said[1], "note": said[2]} if said else None,
            "call": call,
        })

    if args.json:
        print(json.dumps({"on": today.isoformat(), "looked_back_days": args.days, "items": report}, indent=2))
        return 0
    print(f"What the records show on {today.isoformat()}, looking back {args.days} days. Not a stock count.")
    for row in report:
        bits = []
        if row["last_bought"]:
            bits.append(f"last bought {row['last_bought']} ({row['days_ago']} days ago"
                        + (f", {row['amount']}" if row["amount"] else "") + ")")
            bits.append(f"bought {row['times_bought']} times")
        if row["usual_gap_days"]:
            bits.append(f"usual gap {row['usual_gap_days']} days")
        bits.append(f"food log mentions since: {row['eaten_since']}")
        if row["said"]:
            bits.append(f"they said '{row['said']['what']}' on {row['said']['at']}"
                        + (", before that trip" if row["said"]["at"] == row["last_bought"] and row["call"] != row["said"]["what"] else "")
                        + (f" ({row['said']['note']})" if row["said"]["note"] else ""))
        print(f"- {row['item']}: {row['call']}. " + "; ".join(bits))
    return 0


if __name__ == "__main__":
    sys.exit(main())
