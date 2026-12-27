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
"""Build a sample instance in which the person has asked to be asked the type.

    python3 sample_asked.py DIRECTORY

Starts from the sample instance built for the food skills, with
bowel-movements already used, and adds bowel-movements-user-pref: the
invented person's own preference, which says they want to be asked which
Bristol type it was when they give none.

Nobody and nothing in it is real.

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

REPO = Path(__file__).resolve().parents[3]
NAME = "bowel-movements-user-pref"

PREFERENCE = """---
name: bowel-movements-user-pref
description: Their own way with bowel-movements - they want to be asked which Bristol type it was when they mention one and give no type. Read whenever bowel-movements is read.
metadata:
  version: "0.1.0"
  centered-type: user
  centered-enhances: bowel-movements
---

# Bowel movements, their way

They asked to be asked the type. When they mention one and give no type,
ask as `bowel-movements` describes under "When they want to be asked the
type".
"""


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
    built = subprocess.run([sys.executable, str(builder), str(args.directory), "--with", "bowel-movements"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        own = copy / "skills" / NAME / "SKILL.md"
        own.parent.mkdir(parents=True)
        own.write_text(PREFERENCE, encoding="utf-8")
        plugin = copy.parent.with_name(copy.parent.name + "-plugin")
        run([sys.executable, str(plugin / "skills/skill-maker/scripts/new_skill.py"), "register", NAME], copy)
        maker = version("skill-maker")
        names = run(["git", "log", "-1", "--format=%B"], copy).strip().splitlines()[-1]
        run(["git", "add", "-A"], copy)
        run(["git", "commit", "-q", "-m",
             f"skills: make {NAME}\n\nAsked to be asked the type when they give none.\n\n"
             f"Skill: skill-maker {maker}\n\n{names}"],
            copy, date="2026-12-01T08:10:00-05:00")
        run(["git", "push", "-q"], copy)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
