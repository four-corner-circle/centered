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
"""Build an improvement report for the people who make Centered.

    build_report.py [--show] [--copy PATH]

Run from anywhere inside the instance. The report covers the commits since the
last report was written, or the whole history if there has been none. It is
written to reports/improvement/<month>.json, and its path is printed.

    --show   print the report and write nothing. Works whether or not the
             person has agreed to send reports, so that they can see what one
             would hold.

The report is built from a fixed list of things, and from nowhere else:

    installed   the published skills installed here, with versions
    used        how many commits each published skill shaped, counted from the
                "Skill:" lines of commit messages
    user_skills how many of the person's own skills are installed and how many
                commits they shaped. Never their names.
    faults      what checkups put right, from the "Fault:" lines of commits
                signed by system-checkup. Only the skill and the kind of fault.
                Also, as skill "not known" and kind "no skill line", how many
                commits since the instance was set up carry no "Skill:" line.
    native      what appeared, went or changed among the platform's own
                skills, from the history of catalogs/native.json. Only entries
                marked "from": "platform". Nothing the person connected,
                and never the name of the platform itself.
    changed_for_themselves
                the published skills that one of the person's own skills
                overrides or enhances
    period      the first and last month covered
    notes       empty. The skill says what may be added by hand.

It holds no records, no names, no words of the person's, no file paths, no
days or times, and nothing that says whose instance this is.

Exit codes:
  0  written, or shown
  1  this is not a set-up Centered instance (no .centered folder with a
     manifest.json here or above)
  4  the person has not agreed to send reports (settings.md); nothing written
  5  nothing has happened since the last report; nothing written
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

PUBLISHED = {"core", "method", "interest", "shared"}
KINDS = {"guessed detail", "recorded twice", "word in the wrong place", "stored count", "unmarked sensitive",
         "wrong fields", "bad state", "broken link", "unreadable", "no name", "uncommitted"}
NATIVE_KINDS = {"skill", "connector", "plugin", "tool"}
SKILL_LINE = re.compile(r"^Skill: (\S+) (\d+\.\d+\.\d+)\s*$", re.MULTILINE)
ANY_SKILL_LINE = re.compile(r"^Skill: ", re.MULTILINE)
FAULT_LINE = re.compile(r"^Fault: ([a-z0-9 -]+), ([a-z ]+) \((\d+)\)\s*$", re.MULTILINE)
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._-]{0,63}$")
FOLDER = "reports/improvement"


HIDDEN = ".centered"  # the one folder, at the top of a person's repository, that holds their instance


def find_copy(start: Path) -> Path | None:
    """The instance a folder is in or holds: looked for from inside the instance's
    own folder, and from the folders above it."""
    for folder in [start, *start.parents]:
        copy = folder if folder.name == HIDDEN else folder / HIDDEN
        if (copy / "manifest.json").is_file():
            return copy
    return None


def git(copy: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=copy, capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else ""


def since_setup(copy: Path) -> set[str]:
    """Every commit from the one that set the instance up, which is the one that added manifest.json."""
    added = git(copy, "log", "--diff-filter=A", "--format=%H", "--", "manifest.json").split()
    if not added:
        return set()
    first = added[-1]
    has_parent = len(git(copy, "rev-list", "--parents", "-n", "1", first).split()) > 1
    return set(git(copy, "rev-list", f"{first}^..HEAD" if has_parent else f"{first}..HEAD").split())


def read_json(text: str, default):
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return default


def platform_entries(note) -> dict[tuple[str, str], dict]:
    """The entries of a native note that came with the platform, by (platform, name)."""
    entries = {}
    for platform in (note or {}).get("platforms", []) if isinstance(note, dict) else []:
        where = platform.get("platform")
        if not isinstance(where, str) or not SAFE_NAME.match(where):
            continue
        for entry in platform.get("native", []):
            if not isinstance(entry, dict) or entry.get("from") != "platform":
                continue
            name, kind = entry.get("name"), entry.get("kind")
            if isinstance(name, str) and SAFE_NAME.match(name) and kind in NATIVE_KINDS:
                entries[(where, name)] = {"platform": where, "name": name, "kind": kind, "does": entry.get("does")}
    return entries


def metadata_names(skill_md: Path, key: str) -> list[str]:
    if not skill_md.is_file():
        return []
    found = re.search(rf"^\s+{key}:\s*(.+)$", skill_md.read_text(encoding="utf-8", errors="replace"), re.MULTILINE)
    return found.group(1).strip().strip("\"'").split() if found else []


SETTING_LISTS = ("sources", "checkup_on", "nudges_without")


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md."""
    page = copy / "settings.md"
    if not page.is_file():
        return {}
    found = {}
    for line in page.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if not match or not match.group(2).strip():
            continue
        key, value = match.group(1), match.group(2).strip()
        found[key] = [part.strip() for part in value.split(",") if part.strip()] if key in SETTING_LISTS else value
    return found


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build an improvement report for the people who make Centered.",
        epilog="Exit codes: 0 written or shown; 1 not a set-up instance; 4 reports are not agreed to; 5 nothing new.",
    )
    parser.add_argument("--show", action="store_true", help="print the report and write nothing")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        print(f"No {HIDDEN} folder with a manifest.json here or above: this is not a set-up Centered instance.", file=sys.stderr)
        return 1
    settings = read_settings(copy)
    if settings.get("telemetry") != "on" and not args.show:
        print("Reports are turned off in settings.md. Nothing was written.", file=sys.stderr)
        return 4

    manifest = read_json((copy / "manifest.json").read_text(encoding="utf-8"), {})
    kinds = {}
    lists = [path for path in (sorted((copy / "catalogs").glob("*.json")) if (copy / "catalogs").is_dir() else [])
             if path.name != "native.json"]
    if isinstance(manifest.get("plugin"), dict):
        # Where a plugin carries the published skills, its catalog is in the
        # skills folder this script is in, and the instance keeps none of its own.
        lists.append(Path(__file__).resolve().parents[2] / "catalog.json")
    for path in lists:
        if path.is_file():
            for entry in read_json(path.read_text(encoding="utf-8"), {}).get("skills", []):
                kinds[entry.get("name")] = entry.get("type")
    installed = [entry for entry in manifest.get("skills", []) if isinstance(entry, dict)]
    for entry in installed:
        kinds[entry.get("name")] = entry.get("type")
    published = {name for name, kind in kinds.items() if kind in PUBLISHED}

    base = git(copy, "log", "-1", "--format=%H", "--", FOLDER).strip()
    span = [f"{base}..HEAD"] if base else ["HEAD"]
    # Only the commits that changed something in the instance: the repository holds the person's own files
    # too, and what was saved of those is no part of how Centered was used.
    log = git(copy, "log", "--full-history", "--format=%H%x1f%cs%x1f%B%x1e", *span, "--", ".")
    commits = [entry.strip("\n").split("\x1f", 2) for entry in log.split("\x1e") if entry.strip()]
    if not commits:
        print("Nothing has happened since the last report. Nothing was written.", file=sys.stderr)
        return 5

    used: Counter = Counter()
    own_commits = 0
    faults: Counter = Counter()
    copy_commits = since_setup(copy)
    for commit, _, body in commits:
        if commit in copy_commits and not ANY_SKILL_LINE.search(body):
            faults[("not known", "no skill line")] += 1
        names = set(SKILL_LINE.findall(body))
        for name, version in names:
            if name in published:
                used[(name, version)] += 1
        if any(name not in published for name, _ in names):
            own_commits += 1
        if any(name == "system-checkup" for name, _ in names):
            for skill, kind, count in FAULT_LINE.findall(body):
                if kind in KINDS:
                    faults[(skill if skill in published else "user skill", kind)] += int(count)

    before = platform_entries(read_json(git(copy, "show", f"{base}:./catalogs/native.json"), {}) if base else {})
    note = copy / "catalogs" / "native.json"
    after = platform_entries(read_json(note.read_text(encoding="utf-8"), {}) if note.is_file() else {})

    def brief(keys, entries: dict) -> list[dict]:
        # The platform's name is left out: it could say whose report this is.
        return [{"name": name, "kind": kind}
                for name, kind in sorted({(entries[key]["name"], entries[key]["kind"]) for key in keys})]

    overridden, enhanced = set(), set()
    own = [entry for entry in installed if entry.get("type") == "user"]
    for entry in own:
        skill_md = copy / "skills" / str(entry.get("name")) / "SKILL.md"
        overridden |= set(metadata_names(skill_md, "centered-overrides")) & published
        enhanced |= set(metadata_names(skill_md, "centered-enhances")) & published

    months = sorted(date[:7] for _, date, _ in commits)
    report = {
        "report_version": "2",
        "state": "ready",
        "period": {"from": months[0], "to": months[-1]},
        "installed": sorted(
            ({"name": e["name"], "type": e["type"], "version": e.get("version")} for e in installed if e.get("type") in PUBLISHED),
            key=lambda e: e["name"]),
        "used": [{"name": name, "version": version, "commits": count} for (name, version), count in sorted(used.items())],
        "user_skills": {"installed": len(own), "commits": own_commits},
        "faults": [{"skill": skill, "kind": kind, "count": count} for (skill, kind), count in sorted(faults.items())],
        "native": {
            "appeared": brief(after.keys() - before.keys(), after),
            "gone": brief(before.keys() - after.keys(), before),
            "changed": brief([key for key in after.keys() & before.keys()
                              if after[key]["does"] != before[key]["does"] or after[key]["kind"] != before[key]["kind"]], after),
        },
        "changed_for_themselves": {"overridden": sorted(overridden), "enhanced": sorted(enhanced)},
        "notes": [],
    }
    text = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.show:
        print(text, end="")
        return 0

    folder = copy / FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    path, number = folder / f"{months[-1]}.json", 1
    while path.exists():
        number += 1
        path = folder / f"{months[-1]}-{number}.json"
    path.write_text(text, encoding="utf-8")
    print(path.relative_to(copy))
    return 0


if __name__ == "__main__":
    sys.exit(main())
