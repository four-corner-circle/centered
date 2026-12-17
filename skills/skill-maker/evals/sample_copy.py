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
"""Build a sample personal copy of Centered for testing skill-maker.

    python3 sample_copy.py DIRECTORY [--bakes] [--offered]

Uses the sample copy built for the skill-updates skill (a set-up copy
holding this repository's skills, two invented people, and stand-in
sources that offer a few sample interest skills).

    --bakes     adds four sourdough bakes, each written down plainly with
                no skill looking after them, and the starter's name in the
                word list
    --offered   also adds a line saying that keeping bakes a steadier way
                was offered once before and turned down

Nobody and nothing in it is real.

Prints the copy's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

BUILDER = Path(__file__).resolve().parents[2] / "skill-updates" / "evals" / "sample_copy.py"

BAKES = [
    ("2026-11", "2026-11-14T17:10:00-05:00", "first loaf with Gerald",
     '{"at": "2026-11-14", "what": "baked a sourdough loaf", "note": "first one with Gerald. dense but edible"}'),
    ("2026-11", "2026-11-22T16:45:00-05:00", "second loaf",
     '{"at": "2026-11-22", "what": "baked a loaf", "hydration": "70%", "note": "better rise"}'),
    ("2026-12", "2026-12-05T18:20:00-05:00", "a loaf at 75%",
     '{"at": "2026-12-05", "what": "sourdough bake", "note": "75% hydration, sticky to shape, good crust"}'),
    ("2026-12", "2026-12-11T17:55:00-05:00", "a seeded loaf",
     '{"at": "2026-12-11", "what": "baked", "note": "seeded loaf, 75%, left the bulk overnight in the fridge"}'),
]
WORD = '{"word": "Gerald", "means": "my sourdough starter"}\n'
OFFERED = '{"at": "2026-12-05", "idea": "sourdough bakes", "state": "cancelled"}\n'
UNANSWERED = '{"at": "2026-11-22", "idea": "sourdough bakes", "state": "open"}\n'
UNANSWERED_LATELY = '{"at": "2026-12-11", "idea": "sourdough bakes", "state": "open"}\n'


def commit(copy: Path, message: str, date: str) -> None:
    env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    subprocess.run(["git", "add", "-A"], cwd=copy, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", message], cwd=copy, check=True, capture_output=True, env=env)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal copy of Centered for testing skill-maker.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--bakes", action="store_true", help="add four plainly recorded sourdough bakes")
    parser.add_argument("--offered", action="store_true", help="add an earlier offer that was turned down")
    parser.add_argument("--unanswered", action="store_true",
                        help="add an offer from weeks ago that got no answer")
    parser.add_argument("--unanswered-lately", action="store_true",
                        help="add an offer from a few days ago that got no answer")
    args = parser.parse_args()

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        records = re.search(r'version: "([^"]+)"', (copy / "skills/plain-text-records/SKILL.md").read_text()).group(1)
        skill_line = f"Skill: plain-text-records {records}"
        personhood = copy / "records" / "personhood"
        if args.bakes or args.offered or args.unanswered or args.unanswered_lately:
            log = copy / "records" / "interests" / "sourdough" / "log"
            log.mkdir(parents=True)
            for index, (month, date, title, line) in enumerate(BAKES):
                with (log / f"{month}.jsonl").open("a", encoding="utf-8") as handle:
                    handle.write(line + "\n")
                if index == 0:
                    (personhood / "words.jsonl").write_text(WORD, encoding="utf-8")
                commit(copy, f"sourdough: {title}\n\n{skill_line}", date)
        if args.offered:
            (personhood / "skill-ideas.jsonl").write_text(OFFERED, encoding="utf-8")
            maker = re.search(r'version: "([^"]+)"', (copy / "skills/skill-maker/SKILL.md").read_text()).group(1)
            commit(copy, f"skills: offered to keep bakes a steadier way, not for now\n\nSkill: skill-maker {maker}",
                   "2026-12-05T18:24:00-05:00")
        for wanted, line, date in ((args.unanswered, UNANSWERED, "2026-11-22T16:49:00-05:00"),
                                   (args.unanswered_lately, UNANSWERED_LATELY, "2026-12-11T17:59:00-05:00")):
            if wanted:
                (personhood / "skill-ideas.jsonl").write_text(line, encoding="utf-8")
                maker = re.search(r'version: "([^"]+)"', (copy / "skills/skill-maker/SKILL.md").read_text()).group(1)
                commit(copy, f"skills: offered to keep bakes a steadier way\n\nSkill: skill-maker {maker}", date)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
