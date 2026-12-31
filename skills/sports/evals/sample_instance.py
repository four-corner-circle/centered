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
"""Build a sample personal instance of Centered for testing sports, sports-playing
and sports-seasons.

    python3 sample_instance.py DIRECTORY [--history] [--television]

Starts from the sample instance built for the skill-updates skill: a set-up
instance with two invented people, and the plugin it uses beside it.

    --history     the person uses the three sports skills: adds a few
                  invented weeks of sport, from late November to mid
                  December 2026: a team the person follows, games they
                  watched, a five-a-side side they play for and their games,
                  a parkrun, games ahead and a season page.
    --television  adds a few invented evenings of television, so a test can
                  see that a game is not written there.

The person, their teams and every game are invented.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
ZONE = "-05:00"
MAYA = "personhood/people/maya-okafor"
DEE = "personhood/people/deirdre-walsh"
KESTRELS = "interests/sports/teams/kestrels"
FIVES = "interests/sports/teams/thursday-five-a-side"

PAGES = {
    "teams/kestrels.md": ("2026-11-21", "Northfield Kestrels", """---
name: Northfield Kestrels
sport: football
---

# Northfield Kestrels

Their team since they were a kid.
"""),
    "teams/thursday-five-a-side.md": ("2026-11-26", "Thursday five-a-side", """---
name: Thursday five-a-side
sport: five-a-side
plays_for: true
---

# Thursday five-a-side

Thursdays at the leisure centre.
"""),
    "seasons/kestrels-2026.md": ("2026-11-29", "Kestrels 2026", f"""---
name: Kestrels 2026
state: open
team: {KESTRELS}
---

# Kestrels 2026

- 2026-11-29: a decent start, "mid-table would be fine".
"""),
}

WORD = {"word": "Kestrels", "means": KESTRELS}

LOG = [
    {"at": "2026-11-21", "what": "watched", "game": "Kestrels v Harbour Town", "about": [KESTRELS],
     "where": "at the ground", "score": "won 3-0", "with": [MAYA]},
    {"at": "2026-11-26", "what": "played", "sport": "five-a-side", "kind": "match", "for": FIVES, "result": "won 4-2"},
    {"at": "2026-11-28", "what": "played", "sport": "parkrun", "kind": "race", "result": "31:05"},
    {"at": "2026-12-05", "what": "watched", "game": "the darts", "where": "on the sofa"},
    {"at": "2026-12-10", "what": "played", "sport": "five-a-side", "kind": "match", "for": FIVES,
     "result": "lost 5-1", "felt": "never got going"},
]

FIXTURES = [
    {"on": "2026-12-12", "game": "Kestrels v Rovers", "about": [KESTRELS], "where": "home"},
    {"on": "2026-12-19", "time": "15:00", "game": "Kestrels v Millbrook", "about": [KESTRELS], "where": "away"},
    {"on": "2026-12-26", "game": "the Boxing Day game", "about": [KESTRELS], "where": "home"},
]

TELEVISION = [
    {"at": "2026-12-08", "watched": "Detectorists", "episode": "two episodes"},
    {"at": "2026-12-13", "watched": "Bake Off", "episode": "the final", "with": [DEE]},
]


def run(args: list[str], cwd: Path, when: str | None = None) -> str:
    env = dict(os.environ)
    if when:
        env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def version(skill: str) -> str:
    text = (REPO / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


def commit(copy: Path, message: str, skills: list[str], when: str) -> None:
    lines = "\n".join(f"Skill: {skill} {version(skill)}" for skill in [*skills, "plain-text-records"])
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", f"{message}\n\n{lines}"], copy, when=f"{when}T21:30:00{ZONE}")


def append(path: Path, line: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as out:
        out.write(json.dumps(line, ensure_ascii=False) + "\n")


def add_history(copy: Path) -> None:
    """Invented weeks of sport, one commit a record, in date order."""
    root = copy / "records" / "interests" / "sports"
    events = [(at, "page", path, (name, text)) for path, (at, name, text) in PAGES.items()]
    events += [(line["at"], "log", None, line) for line in LOG]
    events += [("2026-11-29", "fixture", None, line) for line in FIXTURES]
    order = {"page": 0, "fixture": 1, "log": 2}
    for at, kind, path, item in sorted(events, key=lambda event: (event[0], order[event[1]])):
        if kind == "page":
            name, text = item
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(text, encoding="utf-8")
            if path == "teams/kestrels.md":
                append(copy / "records" / "personhood" / "words.jsonl", WORD)
            skill = "sports-seasons" if path.startswith("seasons/") else (
                "sports-playing" if "five-a-side" in path else "sports")
            commit(copy, f"sports: {name}", [skill], at)
        elif kind == "log":
            append(root / "log" / f"{at[:7]}.jsonl", item)
            skill = "sports-playing" if item["what"] == "played" else "sports"
            commit(copy, f"sports: {item.get('game') or item.get('sport')}", [skill], at)
        else:
            append(root / "fixtures.jsonl", item)
            commit(copy, f"sports: {item['game']} ahead", ["sports-seasons"], at)


def add_television(copy: Path) -> None:
    for line in TELEVISION:
        append(copy / "records" / "interests" / "television" / "log" / f"{line['at'][:7]}.jsonl", line)
        commit(copy, f"television: {line['watched']}", ["television"], line["at"])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the sports skills.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--history", action="store_true", help="add a few invented weeks of sport")
    parser.add_argument("--television", action="store_true", help="add a few invented evenings of television")
    args = parser.parse_args()

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_instance.py"
    used = ["television"] * args.television + ["sports", "sports-playing", "sports-seasons"] * args.history
    built = subprocess.run([sys.executable, str(builder), str(args.directory), *(word for skill in used for word in ("--with", skill))],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        if args.television:
            add_television(copy)
        if args.history:
            add_history(copy)
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
