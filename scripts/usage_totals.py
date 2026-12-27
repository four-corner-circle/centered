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
"""Add usage reports to the totals of their months, so that no single report has to be kept.

    usage_totals.py WAITING [--folder PATH]

WAITING is a JSON file with the reports as the relay hands them over, each by
an id that says nothing about it: {"id": report, ...}. The relay and the shape
of a report are on docs/usage-report.md, and it only takes in reports of that
shape.

    --folder   where the totals are kept: a folder with a README.md, here
               unless you say so.

Written there:

    totals/<month>.json   how many reports there are about that month, and for
                          each skill how many instances have it, in which
                          versions, how many used it, how often, how many
                          changed it for themselves, and what checkups put
                          right
    totals/added.json     the ids of the reports added this time. One that comes
                          again, because it could not be deleted, is not counted
                          twice.
    README.md             the newest month as a table, between the two lines
                          "<!-- totals -->" and "<!-- end of totals -->"

A name that is in no list of Centered's own skills is not kept: how many there
were is, as "left_out". So is no report for a month that has not begun.

Then the ids of the reports are printed as a JSON list, for the relay to delete.

Exit codes: 0 added, or nothing was waiting; 2 a file could not be read.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / "skills" / "catalog.json"
BEGINS, ENDS = "<!-- totals -->", "<!-- end of totals -->"
MONTHS = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")


def add(total: dict, report: dict, published: dict[str, str]) -> None:
    """Add one report to the totals of its month."""
    def plus(counts: dict, what: str, how_many: int = 1) -> None:
        counts[what] = counts.get(what, 0) + how_many

    def of(name: str) -> dict:
        if name in published:
            return total["skills"].setdefault(name, {})
        plus(total, "left_out")
        return {}

    plus(total, "reports")
    # A skill counts once for each instance, however often a report names it.
    for name, version in {each["name"]: each["version"] for each in report["installed"]}.items():
        skill = of(name)
        plus(skill, "installed")
        plus(skill.setdefault("versions", {}), version)
    used: Counter = Counter()
    for each in report["used"]:
        used[each["name"]] += each["commits"]
    for name, commits in used.items():
        skill = of(name)
        plus(skill, "used")
        plus(skill, "commits", commits)
    for how in ("overridden", "enhanced"):
        for name in set(report["changed_for_themselves"][how]):
            plus(of(name), how)
    own = total.setdefault("user_skills", {})
    plus(own, "instances", 1 if report["user_skills"]["installed"] else 0)
    plus(own, "installed", report["user_skills"]["installed"])
    plus(own, "commits", report["user_skills"]["commits"])
    slips: Counter = Counter()
    for each in report["faults"]:
        slips[(each["skill"], each["kind"])] += each["count"]
    for (name, kind), count in slips.items():
        where = {"user skill": own, "not known": total}.get(name)
        fault = (of(name) if where is None else where).setdefault("faults", {}).setdefault(kind, {})
        plus(fault, "instances")
        plus(fault, "count", count)


def in_words(month: str) -> str:
    return f"{MONTHS[int(month[5:]) - 1]} {month[:4]}"


def how_many(number: int, one: str, more: str) -> str:
    return f"{number} {one if number == 1 else more}"


def page(totals: dict[str, dict], published: dict[str, str]) -> str:
    """The newest month as a table, and where the earlier ones are."""
    if not totals:
        return "No report has come in yet."
    newest, *earlier = sorted(totals, reverse=True)
    total = totals[newest]
    out = [f"## {in_words(newest)}", "", f"{how_many(total['reports'], 'instance', 'instances')} sent a report.", "",
           "| Skill | Have it | In its newest version | Used it | Changes it shaped | Changed it for themselves | Put right by checkups |",
           "|---|---:|---:|---:|---:|---:|---|"]
    for name, skill in sorted(total["skills"].items(), key=lambda each: (-each[1].get("used", 0), -each[1].get("installed", 0), each[0])):
        slips = ", ".join(f"{kind} ({fault['count']})" for kind, fault in sorted(skill.get("faults", {}).items()))
        numbers = (skill.get("installed", 0), skill.get("versions", {}).get(published.get(name), 0), skill.get("used", 0),
                   skill.get("commits", 0), skill.get("overridden", 0) + skill.get("enhanced", 0))
        out.append(f"| {name} | {' | '.join(map(str, numbers))} | {slips} |")
    own = total["user_skills"]
    out += ["", f"{how_many(own['instances'], 'instance has', 'instances have')} skills of their own: "
                f"{how_many(own['installed'], 'skill', 'skills')}, which shaped {how_many(own['commits'], 'change', 'changes')}."]
    unnamed = total.get("faults", {}).get("no skill line", {}).get("count", 0)
    if unnamed:
        out += ["", f"{how_many(unnamed, 'change names', 'changes name')} no skill."]
    nobody = sorted(set(published) - set(total["skills"]))
    if nobody:
        out += ["", f"In no report: {', '.join(nobody)}."]
    if earlier:
        out += ["", "## Earlier months", ""]
        out += [f"- [{in_words(month)}](totals/{month}.json): {how_many(totals[month]['reports'], 'instance', 'instances')}" for month in earlier]
    return "\n".join(out)


def written(value) -> str:
    return json.dumps(value, indent=2, sort_keys=True) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Add usage reports to the totals of their months.",
                                     epilog="Exit codes: 0 added, or nothing was waiting; 2 a file could not be read.")
    parser.add_argument("waiting", type=Path, help='a JSON file with the reports: {"id": report, ...}')
    parser.add_argument("--folder", type=Path, default=Path.cwd(), help="where the totals are kept (default: here)")
    args = parser.parse_args()
    kept, readme = args.folder / "totals", args.folder / "README.md"
    try:
        waiting = json.loads(args.waiting.read_text(encoding="utf-8"))
        published = {skill["name"]: skill["version"] for skill in json.loads(CATALOG.read_text(encoding="utf-8"))["skills"]}
        totals = {path.stem: json.loads(path.read_text(encoding="utf-8")) for path in kept.glob("2*.json")}
        added = json.loads((kept / "added.json").read_text(encoding="utf-8")) if (kept / "added.json").is_file() else []
        before, rest = readme.read_text(encoding="utf-8").split(BEGINS)
        after = rest.split(ENDS)[1]
    except (OSError, ValueError, KeyError, TypeError, IndexError) as error:
        print(f"Could not be read: {error}", file=sys.stderr)
        return 2

    for name, report in waiting.items():
        month = report["month"]
        if name not in added and month <= date.today().isoformat()[:7]:
            add(totals.setdefault(month, {"reports": 0, "skills": {}}), report, published)
    if waiting:
        kept.mkdir(exist_ok=True)
        for month, total in totals.items():
            (kept / f"{month}.json").write_text(written(total), encoding="utf-8")
        (kept / "added.json").write_text(written(sorted(waiting)), encoding="utf-8")
        readme.write_text(f"{before}{BEGINS}\n\n{page(totals, published)}\n\n{ENDS}{after}", encoding="utf-8")
    print(json.dumps(sorted(waiting)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
