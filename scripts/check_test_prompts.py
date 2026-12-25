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
"""Build every made-up instance the skills' tests begin with, to see that each can still be made.

    check_test_prompts.py [SKILL ...] [--jobs N] [--github]

A test in skills/NAME/evals/evals.json begins with its "setup": a command run
from that skill's own folder, where COPY stands for a path with nothing there
yet. Each different setup is run once, in a place of its own and with none of
this machine's git settings, several at a time. Name a skill to build only
what its tests begin with; the whole of it takes two or three minutes.

A builder that stands for a time of day, such as the evening, stops with 3 at
any other. Its setup is then run again as if it were four in the afternoon.

It also says when two tests of a skill have the same id, and when a file a
test names is not there. It does not run the tests themselves: that takes an
assistant. Needs git and uv, as the builders do.

Exit codes: 0 every test has what it begins with; 1 one or more has not.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "skills"
AFTERNOON = "--now 16:00"
WRONG_TIME = 3
LONGEST = 300  # seconds for one setup


def gather(names: list[str]) -> tuple[dict[str, list[tuple[str, int]]], list[tuple[str, str]]]:
    """Every different setup, with the tests that begin with it, and what is wrong with the pages themselves."""
    setups: dict[str, list[tuple[str, int]]] = {}
    faults = []
    for page in sorted(SKILLS.glob("*/evals/evals.json")):
        skill = page.parents[1].name
        if names and skill not in names:
            continue
        seen = set()
        for test in json.loads(page.read_text(encoding="utf-8"))["evals"]:
            if test["id"] in seen:
                faults.append((skill, f"two tests have the id {test['id']}"))
            seen.add(test["id"])
            faults += [(skill, f"test {test['id']} names {name}, which is not there") for name in test.get("files", [])
                       if not (page.parents[1] / name).is_file()]
            # The same from any skill's folder, so that a builder two skills share runs once.
            setup = re.sub(r"(?<!\S)evals/", f"../{skill}/evals/", test["setup"])
            setups.setdefault(setup, []).append((skill, test["id"]))
    return setups, faults


def build(setup: str, folder: Path, env: dict[str, str]) -> str:
    """Run one setup in a place of its own. What went wrong, in a line, or nothing."""
    with tempfile.TemporaryDirectory(prefix="centered-tests-") as place:
        for number, command in enumerate((setup, f"{setup} {AFTERNOON}")):
            copy = Path(place) / str(number) / "copy"
            home = copy.with_name("home")
            home.mkdir(parents=True)
            words = re.sub(r"\bCOPY\b", lambda _: shlex.quote(str(copy)), command)
            try:
                done = subprocess.run(["bash", "-c", words], cwd=folder, env={**env, "HOME": str(home)}, capture_output=True,
                                      text=True, timeout=LONGEST)
            except subprocess.TimeoutExpired:
                return f"it was still running after {LONGEST} seconds"
            if done.returncode != WRONG_TIME:
                break
        if done.returncode:
            said = (done.stderr.strip() or done.stdout.strip() or "nothing").splitlines()
            return f"it ended with {done.returncode} and said: {said[-1][:300]}"
        return "" if copy.is_dir() else "it ended well, and made nothing at that path"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0],
                                     epilog="Exit codes: 0 every test has what it begins with; 1 one or more has not.")
    parser.add_argument("skills", nargs="*", metavar="SKILL", help="build only what the tests of this skill begin with")
    parser.add_argument("--jobs", type=int, default=(os.cpu_count() or 2) + 2, metavar="N", help="how many to build at a time")
    parser.add_argument("--github", action="store_true", help="print each fault as a GitHub annotation")
    args = parser.parse_args()
    for name in args.skills:
        if not (SKILLS / name / "evals" / "evals.json").is_file():
            parser.error(f"no skill called {name} has tests")

    began = time.monotonic()
    setups, faults = gather(args.skills)
    env = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", PYTHONDONTWRITEBYTECODE="1")
    if not env.get("UV_CACHE_DIR"):
        # Each setup has a home of its own, and what uv has fetched once is not fetched again for it.
        env["UV_CACHE_DIR"] = subprocess.run(["uv", "cache", "dir"], capture_output=True, text=True, check=True).stdout.strip()
    with ThreadPoolExecutor(max(1, args.jobs)) as pool:
        said = pool.map(lambda item: build(item[0], SKILLS / item[1][0][0], env), setups.items())
        for (setup, tests), why in zip(setups.items(), said):
            if why:
                named = ", ".join(f"{skill} {number}" for skill, number in tests)
                faults.append((tests[0][0], f"nothing to begin with for {named}: {setup}: {why}"))
    for skill, text in faults:
        print(f"::error file=skills/{skill}/evals/evals.json::{text}" if args.github else f"{skill}: {text}")
    tests = sum(len(found) for found in setups.values())
    print(f"{tests} tests begin with {len(setups)} different setups. {len(faults) or 'No'} fault{'' if len(faults) == 1 else 's'}, "
          f"in {time.monotonic() - began:.0f} seconds.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
