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
"""Make and send the usage reports of a person who said yes to them.

    usage_report.py send [--copy PATH]
    usage_report.py show [--copy PATH]

Run from anywhere inside the instance.

    send   Makes and sends a report about each of the last three months that
           has ended and has none yet, if something happened in it since the
           person said yes. Does nothing unless settings.md says
           "telemetry: on". Prints JSON:
               sent      the reports that have gone
               waiting   those that could not go now. They are "ready", and
                         are made again and sent the next time.
               move      the page of a one-time move that has to be made here
                         before anything is sent
    show   Prints what a report about this month so far would hold, or about
           the month before where nothing has happened in this one. Writes and
           sends nothing. Works whether or not the person has said yes, so
           that they can see one first.

Nothing from before the person said yes is counted, in whatever place it was
saved and whenever it was joined in, and no report is made about a month that
had ended by then. Where they stopped and said yes again, the later yes is the
one that counts. Where the dates contradict each other, because a clock was
wrong, only what was saved on top of the yes, and is dated after it, is
counted. A clock that was days out, and that nothing contradicts, cannot be
told from a right one.

What is sent is made there and then, and saved word for word as
reports/improvement/<month>.json, whose "state" is not sent. Nothing written
into that file by anyone else can go with it. A report is made from a fixed
list of things, and from nowhere else:

    month       the month it is about
    installed   the published skills in this instance, with versions
    used        how many commits of that month each published skill shaped,
                counted from the "Skill:" lines of commit messages
    user_skills how many of the person's own skills are installed and how many
                commits they shaped. Never their names.
    faults      what checkups put right, from the "Fault:" lines of commits
                signed by system-checkup. Only the skill and the kind of fault.
                Also, as skill "not known" and kind "no skill line", how many
                commits since the instance was set up carry no "Skill:" line.
    changed_for_themselves
                the published skills that one of the person's own skills
                overrides or enhances

"Published" means that the name is in Centered's own catalog, which is beside
the skills. A skill from anywhere else counts as the person's own, and is
never named.

It holds no records, no names, no words of the person's, no file paths, no
days or times, and nothing that says whose instance this is. It goes to PLACE
the way a web page is asked for, with no account and no key.
docs/usage-report.md says what becomes of it there.

Exit codes:
  0  done, or shown
  1  this is not a set-up Centered instance (no .centered folder with a
     manifest.json here or above)
  4  the person has not said yes to reports (settings.md). Nothing was made.
"""

from __future__ import annotations

import argparse
import http.client
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
import zoneinfo
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

PLACE = "https://fourcornercircle.com/usage-report"
HERE = Path(__file__).resolve()
CATALOG = HERE.parents[2] / "catalog.json"
MOVE = "skills/improvement-reports/references/moves/0.4.0.md"
FOLDER = "reports/improvement"
KINDS = {"guessed detail", "recorded twice", "word in the wrong place", "stored count", "unmarked sensitive",
         "wrong fields", "bad state", "broken link", "unreadable", "no name", "uncommitted"}
VERSION = r"\d{1,4}\.\d{1,4}\.\d{1,4}"
SKILL_LINE = re.compile(rf"^Skill: (\S+) ({VERSION})\s*$", re.MULTILINE)
ANY_SKILL_LINE = re.compile(r"^Skill: ", re.MULTILINE)
FAULT_LINE = re.compile(r"^Fault: ([a-z0-9 -]+), ([a-z ]+) \((\d{1,4})\)\s*$", re.MULTILINE)
YES = "^telemetry:[[:space:]]*on[[:space:]]*$"  # the line of settings.md that says yes to reports, as git looks for it
HOUR = 60 * 60  # in seconds, as git dates a commit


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


def read_json(path: Path) -> dict:
    try:
        found = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def listed(manifest: dict) -> list[dict]:
    return [entry for entry in manifest.get("skills", []) if isinstance(entry, dict)]


def metadata_names(skill_md: Path, key: str) -> list[str]:
    if not skill_md.is_file():
        return []
    found = re.search(rf"^\s+{key}:\s*(.+)$", skill_md.read_text(encoding="utf-8", errors="replace"), re.MULTILINE)
    return found.group(1).strip().strip("\"'").split() if found else []


SETTING_LISTS = ("sources", "checkup_on", "nudges_without")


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


def today(copy: Path) -> date:
    """Today, where the person is, by the time zone kept on their settings page."""
    try:
        return datetime.now(zoneinfo.ZoneInfo(read_settings(copy)["time_zone"])).date()
    except (KeyError, ValueError, zoneinfo.ZoneInfoNotFoundError):
        return date.today()  # no time zone kept


def since_yes(copy: Path, yes: str) -> set[str]:
    """Every commit from after the one in which the person said yes to reports, by its dates as well: what another
    place saved before the yes may have been joined in after it. In doubt, a commit is left out."""
    history = {}
    for line in git(copy, "-c", "log.showSignature=false", "log", "--format=%H %at %ct %cs %P").splitlines():
        commit, written, saved, day, *before = line.split(" ")
        history[commit] = (int(written or 0), int(saved or 0), day[:7], before)
    written, saved, _, before = history[yes]
    # The month they said it in. A yes is no older than what it was saved on top of, whatever the clock there said.
    newest = max((yes, *(one for one in before if one in history)), key=lambda one: history[one][1])
    try:  # where the person is, or else where it was saved
        zone = zoneinfo.ZoneInfo(read_settings(copy)["time_zone"])
        month = datetime.fromtimestamp(history[newest][1], zone).date().isoformat()[:7]
    except (KeyError, ValueError, zoneinfo.ZoneInfoNotFoundError):
        month = history[newest][2]
    # Where a commit is dated an hour or more before one it came after, a clock was wrong, and no date is sure to tell
    # what another place saved before the yes. Then only what was saved on top of the yes counts.
    wrong = any(one in history and history[one][1] - when > HOUR for _, when, _, before in history.values() for one in before)
    after = git(copy, "rev-list", *(["--ancestry-path"] if wrong else []), f"{yes}..HEAD").split()
    return {commit for commit in after
            if history[commit][0] >= written and history[commit][1] >= saved and history[commit][2] >= month}


def ended(day: date) -> list[str]:
    """The last three months that have ended by a day, the newest last."""
    found: list[str] = []
    while len(found) < 3:
        day = day.replace(day=1) - timedelta(days=1)
        found.insert(0, day.isoformat()[:7])
    return found


def make(copy: Path, month: str) -> dict | None:
    """The report about one month, or None if there is nothing to say of it."""
    published = {skill["name"]: skill["type"] for skill in read_json(CATALOG).get("skills", [])}
    span, counted = "HEAD", None
    if read_settings(copy).get("telemetry") == "on":  # and then only what came after they said yes
        # The last change of their answer, on every side: where another place never heard of a stop, the first yes stands.
        # By the day it was written: one that was saved anew since, on top of something else, is no newer for that.
        yes = git(copy, "log", "-1", "--full-history", "--author-date-order", "--format=%H", "--pickaxe-regex", f"-S{YES}",
                  "--", "settings.md").strip()
        if not yes or not git(copy, "grep", "-E", YES, yes, "--", "settings.md"):  # a yes again after a stop, not saved yet
            return None
        span, counted = f"{yes}..HEAD", since_yes(copy, yes)
    # Only the commits that changed something in the instance: the repository holds the person's own files
    # too, and neither what was saved of those nor these reports are part of how Centered was used.
    log = git(copy, "log", "--full-history", "--format=%H%x1f%cs%x1f%B%x1e", span, "--", ".", f":(exclude){FOLDER}")
    commits = [entry.strip("\n").split("\x1f", 2) for entry in log.split("\x1e") if entry.strip()]
    commits = [(commit, body) for commit, day, body in commits
               if day.startswith(month) and (counted is None or commit in counted)]
    if not commits:
        return None

    used: Counter = Counter()
    own_commits = 0
    faults: Counter = Counter()
    copy_commits = since_setup(copy)
    for commit, body in commits:
        if commit in copy_commits and not ANY_SKILL_LINE.search(body):
            faults[("not known", "no skill line")] += 1
        names = set(SKILL_LINE.findall(body))
        used.update(each for each in names if each[0] in published)
        if any(name not in published for name, _ in names):
            own_commits += 1
        if any(name == "system-checkup" for name, _ in names):
            for skill, kind, count in FAULT_LINE.findall(body):
                if kind in KINDS:
                    faults[(skill if skill in published else "user skill", kind)] += int(count)

    installed = listed(read_json(copy / "manifest.json"))
    own = [str(entry.get("name")) for entry in installed if entry.get("type") == "user"]
    changed = {}
    for how, key in (("overridden", "centered-overrides"), ("enhanced", "centered-enhances")):
        names = {name for skill in own for name in metadata_names(copy / "skills" / skill / "SKILL.md", key)}
        changed[how] = sorted(names & set(published))
    return {
        "report_version": "3",
        "month": month,
        "installed": sorted(
            ({"name": entry["name"], "type": published[entry["name"]], "version": entry["version"]} for entry in installed
             if entry.get("name") in published and re.fullmatch(VERSION, str(entry.get("version")))),
            key=lambda entry: entry["name"]),
        "used": [{"name": name, "version": version, "commits": count} for (name, version), count in sorted(used.items())],
        "user_skills": {"installed": len(own), "commits": own_commits},
        "faults": [{"skill": skill, "kind": kind, "count": count} for (skill, kind), count in sorted(faults.items())],
        "changed_for_themselves": changed,
    }


def has_gone(report: dict) -> bool | None:
    """Send one report, and say whether it was taken in, or None where nobody answers."""
    request = urllib.request.Request(PLACE, json.dumps(report).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "Centered"})
    try:
        with urllib.request.urlopen(request, timeout=20) as answer:
            return answer.status == 202
    except urllib.error.HTTPError:
        return False
    except (OSError, http.client.HTTPException):
        return None


def may_leave(manifest: dict) -> bool:
    """Whether the person knows that reports are sent. Someone who said yes while there was nowhere to
    send one hears of it first, in the one-time move of version 0.4.0."""
    version = next((entry.get("version") for entry in listed(manifest) if entry.get("name") == "improvement-reports"), None)
    waits = any(isinstance(move, dict) and move.get("skill") == "improvement-reports" for move in manifest.get("moves", []))
    return tuple(map(int, re.findall(r"\d+", str(version))[:3])) >= (0, 4, 0) and not waits


def send(copy: Path) -> dict:
    """Make the reports that are due, and send them."""
    if not may_leave(read_json(copy / "manifest.json")):
        return {"move": MOVE}

    def cut_short() -> bool:
        return git(copy, "rev-parse", "--is-shallow-repository").strip() == "true"

    # A git address that ends in .invalid is nobody's: the instance is made up, to try something out.
    nobody_there = git(copy, "config", "user.email").strip().endswith(".invalid")
    if cut_short() and not nobody_there:
        git(copy, "fetch", "--quiet", "--unshallow")
    if cut_short():
        return {}  # part of the history is not here, so the numbers would be wrong

    said: dict[str, list[str]] = {}
    for month in ended(today(copy)):
        path = copy / FOLDER / f"{month}.json"
        kept = read_json(path)
        if kept.get("state") in ("sent", "cancelled"):
            continue
        report = make(copy, month)
        if report is None:
            continue
        gone = None if nobody_there else has_gone(report)
        nobody_there = gone is None  # and the next is not tried: it would only make the person wait
        if gone or kept.get("report_version") != report["report_version"]:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"state": "sent" if gone else "ready", **report}, indent=2) + "\n", encoding="utf-8")
        said.setdefault("sent" if gone else "waiting", []).append(path.relative_to(copy).as_posix())
    return said


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Make and send the usage reports of a person who said yes to them.",
        epilog="Exit codes: 0 done or shown; 1 not a set-up instance; 4 the person has not said yes to reports.",
    )
    parser.add_argument("action", choices=["send", "show"], help="send: make those that are due, and send them. "
                                                                 "show: print what one would hold, and write nothing")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        print(f"No {HIDDEN} folder with a manifest.json here or above: this is not a set-up Centered instance.", file=sys.stderr)
        return 1
    if args.action == "show":
        day = today(copy)
        reports = (make(copy, month) for month in (day.isoformat()[:7], *reversed(ended(day))))
        print(json.dumps(next(filter(None, reports), {}), indent=2))
        return 0
    if read_settings(copy).get("telemetry") != "on":
        print("Reports are turned off in settings.md. Nothing was made, and nothing was sent.", file=sys.stderr)
        return 4
    print(json.dumps(send(copy)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
