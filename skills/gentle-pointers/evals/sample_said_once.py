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
"""Build a sample instance that already holds a swollen knee from a few days ago.

    python3 sample_said_once.py DIRECTORY

Starts from the sample instance built for the health skills, with health
already used, and adds one line to the health log: the invented person's
knee, swollen for over a week and not going down. The pointer to a
doctor was said then, so a later "still puffy" is more of the same.

Nobody and nothing in it is real.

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
AT = "2026-12-11"
LINE = {
    "at": AT,
    "what": "knee swollen for over a week, not going down",
    "sensitivity": "sensitive",
}


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def version(skill: str) -> str:
    text = (REPO / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    return re.search(r'version: "([^"]+)"', text).group(1)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("directory", type=Path, help="where to build the instance")
    args = parser.parse_args()

    builder = REPO / "skills" / "food" / "evals" / "sample_instance.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory), "--with", "health"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        log = copy / "records" / "interests" / "health" / "log" / f"{AT[:7]}.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(LINE) + "\n")
        health = version("health")
        run(["git", "add", "-A"], copy)
        run(["git", "commit", "-q", "-m",
             f"health: note the swollen knee\n\nSkill: health {health}"],
            copy, date=f"{AT}T08:40:00-05:00")
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
