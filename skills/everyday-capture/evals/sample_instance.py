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
"""Build a sample personal instance of Centered for testing everyday-capture.

    python3 sample_instance.py DIRECTORY

Uses the sample instance built for the skill-updates skill (a set-up instance
with two invented people, and the plugin beside it), then adds one
occasion to the log: coffee with Dee on Monday 14 December 2026. Nobody in
it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
COFFEE = '{"at": "2026-12-14", "what": "coffee", "with": ["personhood/people/deirdre-walsh"]}\n'
WISH = '{"at": "2025-12-09", "what": "heard a cello on the radio; would love to learn the cello one day"}\n'


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing everyday-capture.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--earlier-wish", action="store_true",
                        help="a year ago the person said they would love to learn the cello one day")
    args = parser.parse_args()

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        log = copy / "records" / "personhood" / "log" / "2026-12.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(COFFEE, encoding="utf-8")
        version = re.search(r'version: "([^"]+)"', (SKILLS / "shared-moments/SKILL.md").read_text()).group(1)
        date = "2026-12-14T18:40:00-05:00"
        env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
        subprocess.run(["git", "add", "records"], cwd=copy, check=True, capture_output=True)
        subprocess.run(
            ["git", "commit", "-q", "-m", f"moments: coffee with Dee\n\nSkill: shared-moments {version}"],
            cwd=copy, check=True, capture_output=True, env=env,
        )
        if args.earlier_wish:
            wish = copy / "records" / "interests" / "cello" / "log" / "2025-12.jsonl"
            wish.parent.mkdir(parents=True, exist_ok=True)
            wish.write_text(WISH, encoding="utf-8")
            date = "2025-12-09T08:15:00-05:00"
            env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
            own = re.search(r'version: "([^"]+)"', (SKILLS / "everyday-capture/SKILL.md").read_text()).group(1)
            subprocess.run(["git", "add", "records"], cwd=copy, check=True, capture_output=True)
            subprocess.run(
                ["git", "commit", "-q", "-m",
                 f"cello: would love to learn it one day\n\nSkill: everyday-capture {own}\n\nRowan E. Hale, assisted by EF"],
                cwd=copy, check=True, capture_output=True, env=env,
            )
        subprocess.run(["git", "push", "-q"], cwd=copy, check=True, capture_output=True)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
