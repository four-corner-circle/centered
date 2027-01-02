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
"""Build a sample personal instance of Centered whose person agreed to the terms before they changed.

    python3 sample_terms.py DIRECTORY [--asked]

Uses the sample instance built for the skill-updates skill (a set-up
instance with two invented people, and the plugin beside it). The person
agreed to the terms on the day it was set up, 2 November 2026, and the
one-time moves of versions 0.47.0 and 0.57.0, which ask whether they still
agree, are still to be made.

    --asked     they were asked today and gave no answer yet. They have
                also said yes to usage reports

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
BUILDER = SKILLS / "skill-updates" / "evals" / "sample_instance.py"
AGREED = "2026-11-02"
MOVES = [{"skill": "centered-setup", "version": version, "read": f"skills/centered-setup/references/moves/{version}.md"}
         for version in ("0.47.0", "0.57.0")]


def line(skill: str) -> str:
    text = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
    return f"Skill: {skill} " + re.search(r'version: "([^"]+)"', text).group(1)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sample instance whose person agreed to the terms before they changed.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--asked", action="store_true", help="they were asked today and gave no answer yet")
    args = parser.parse_args()

    built = subprocess.run([sys.executable, str(BUILDER), str(args.directory), "--unchanged"], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    setup = copy.parent.with_name(copy.parent.name + "-plugin") / "skills/centered-setup/scripts/setup_instance.py"

    def run(*words: str) -> None:
        subprocess.run(words, cwd=copy, check=True, capture_output=True, text=True)

    def commit(message: str) -> None:
        run("git", "commit", "-q", "-a", "-m", message)

    try:
        listed = copy / "manifest.json"
        kept = json.loads(listed.read_text(encoding="utf-8"))
        kept["accepted"]["on"] = AGREED
        kept["moves"] = MOVES
        listed.write_text(json.dumps(kept, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        commit(f"skills: bring centered-setup in step\n\n{line('skill-updates')}")
        if args.asked:
            run(sys.executable, str(setup), "set", "telemetry", "on")
            commit(f"instance: turn usage reports on\n\n{line('centered-setup')}")
            run(sys.executable, str(setup), "accept", "--asked")
            commit(f"instance: note that they were asked about the terms\n\n{line('centered-setup')}")
        run("git", "push", "-q")
    except (subprocess.CalledProcessError, OSError, AttributeError, KeyError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
