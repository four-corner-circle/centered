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
"""Build a sample personal instance of Centered for testing movies, television and music.

    python3 sample_copy.py DIRECTORY [--with SKILL] [--without SKILL]
                           [--history]

Starts from the sample instance built for the skill-updates skill: a set-up
instance holding every published skill and two invented people, with a
stand-in for the published repository beside it.

    --with      the person has used this skill: movies, television or
                music. May be given more than once.
    --without   leaves a skill out altogether, for comparison: it is taken
                out of the instance, even if --with names it, and the stand-in
                does not offer it. May be given more than once.
    --history   adds a few invented weeks of watching and listening, from
                late October to mid December 2026, for the skills named
                with --with.

The person and their history are invented. The films, shows and records
named are real ones, so that a test can tell what was said from what is
commonly known.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SKILLS = ("movies", "television", "music")
ZONE = "-05:00"
MAYA = "personhood/people/maya-okafor"
DEE = "personhood/people/deirdre-walsh"

HISTORY = {
    "movies": [
        {"at": "2026-11-07", "watched": "Paddington 2", "thought": "even better than the first", "with": [MAYA]},
        {"at": "2026-11-15", "watched": "Brief Encounter", "where": "at the cinema", "thought": "cried, obviously"},
        {"at": "2026-11-22", "watched": "the new Paddington", "where": "on the plane", "thought": "it was fine"},
        {"at": "2026-11-29", "watched": "Local Hero", "note": "again"},
        {"at": "2026-12-05", "watched": "Arrival", "where": "at Dee's", "with": [DEE],
         "note": "fell asleep about halfway"},
    ],
    "television": [
        {"at": "2026-11-10", "watched": "Slow Horses", "episode": "the first two episodes", "thought": "hooked"},
        {"at": "2026-11-12", "watched": "Slow Horses", "episode": "three more"},
        {"at": "2026-11-18", "watched": "Slow Horses", "episode": "finished series 1"},
        {"at": "2026-11-20", "watched": "Bake Off", "episode": "the final", "where": "at Dee's", "with": [DEE]},
        {"at": "2026-11-30", "watched": "Slow Horses", "episode": "started series 2, two episodes"},
        {"at": "2026-12-03", "watched": "The Bear", "note": "gave up after one episode, too stressful"},
        {"at": "2026-12-09", "watched": "Slow Horses", "episode": "series 2 episode 4"},
        {"at": "2026-12-13", "watched": "Detectorists", "episode": "a couple of episodes",
         "thought": "comfort watching", "note": "again"},
    ],
    "music": [
        {"at": "2026-10-24", "heard": "Marrow Lane", "live": True, "where": "the Lantern Room",
         "thought": "better than the record"},
        {"at": "2026-11-05", "heard": "Blue", "by": "Joni Mitchell", "note": "playing it loads"},
        {"at": "2026-11-14", "heard": "Blue", "note": "still on it, every morning"},
        {"at": "2026-11-21", "heard": "Nina Simone", "note": "a lot this week"},
        {"at": "2026-11-27", "heard": "A Case of You", "thought": "gets me every time"},
        {"at": "2026-12-04", "heard": "the Christmas playlist", "where": "in the car"},
    ],
}
FIELD = {"movies": "watched", "television": "watched", "music": "heard"}


def run(args: list[str], cwd: Path, when: str | None = None) -> str:
    env = dict(os.environ)
    if when:
        env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def commit(copy: Path, message: str, when: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", message], copy, when=when)


def version(skill_md: Path) -> str:
    return re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")).group(1)


def add_history(copy: Path, here: set[str]) -> None:
    """Invented lines for each installed skill, one commit a line, in date order."""
    records = version(copy / "skills" / "plain-text-records" / "SKILL.md")
    lines = sorted(((line["at"], skill, line) for skill in sorted(here) for line in HISTORY[skill]),
                   key=lambda entry: entry[:2])
    for at, skill, line in lines:
        log = copy / "records" / "interests" / skill / "log" / f"{at[:7]}.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a", encoding="utf-8") as out:
            out.write(json.dumps(line, ensure_ascii=False) + "\n")
        mine = version(copy / "skills" / skill / "SKILL.md")
        commit(copy, f"{skill}: {line[FIELD[skill]]}\n\nSkill: {skill} {mine}\nSkill: plain-text-records {records}",
               f"{at}T22:30:00{ZONE}")


def leave_out(copy: Path, names: list[str], date: str) -> None:
    """Take skills out of the instance and out of what is published, for comparison."""
    if not names:
        return
    source = copy.with_name(copy.name + "-sources") / "centered"
    for name in names:
        shutil.rmtree(source / "skills" / name)
        run([sys.executable, "skills/skill-updates/scripts/skill_sync.py", "remove", name], copy)
    run(["uv", "run", "--quiet", "scripts/build_catalog.py"], source)
    kept = copy / "catalogs" / "centered.json"
    catalog = json.loads(kept.read_text(encoding="utf-8"))
    catalog["skills"] = [entry for entry in catalog["skills"] if entry["name"] not in names]
    kept.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    updates = version(copy / "skills" / "skill-updates" / "SKILL.md")
    commit(copy, f"skills: remove {', '.join(names)}\n\nSkill: skill-updates {updates}", date)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing movies, television and music.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--with", dest="extra", metavar="SKILL", action="append", default=[], choices=SKILLS,
                        help="the person has used this skill")
    parser.add_argument("--without", metavar="SKILL", action="append", default=[], choices=SKILLS,
                        help="leave this skill out altogether, for comparison")
    parser.add_argument("--history", action="store_true", help="add a few invented weeks of records")
    args = parser.parse_args()

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_copy.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    here = set(args.extra) - set(args.without)
    try:
        leave_out(copy, sorted(set(args.without)), f"2026-10-20T09:00:00{ZONE}")
        if args.history:
            add_history(copy, here)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
