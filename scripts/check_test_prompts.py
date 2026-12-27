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
from that skill's own folder, where INSTANCE stands for a path with nothing there
yet. Each different setup is run once, in a place of its own and with none of
this machine's git settings, several at a time. Name a skill to build only
what its tests begin with; the whole of it takes two or three minutes.

A builder that stands for a time of day, such as the evening, stops with 3 at
any other. Its setup is then run again as if it were four in the afternoon.

The checkup of the plugin beside each instance then looks it over. It has to
find a fault where the setup puts one in, and none in any other: so records in
good order, in the shape the skills give them, are never called faulty.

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

PLACE = re.compile(r"\bINSTANCE\b")  # in a setup, the path it builds at
SKILLS = Path(__file__).resolve().parent.parent / "skills"
AFTERNOON = "--now 16:00"
WRONG_TIME = 3
# What a setup says when it puts something in the instance for the checkup to find.
FAULTS = {"--about-me", "--bad-marks", "--faults", "--hand-edit", "--ignored-records", "--mid-conversation",
          "--no-own-record", "--own-old-word", "--own-page", "--read-only-own", "--word-from-before", "off-main"}
FOUND = 3  # how the checkup ends when it finds a fault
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
    if not PLACE.search(setup):
        return "it does not say INSTANCE, so it was not run: it would build in the skill's own folder"
    with tempfile.TemporaryDirectory(prefix="centered-tests-") as place:
        for number, command in enumerate((setup, f"{setup} {AFTERNOON}")):
            copy = Path(place) / str(number) / "copy"
            home = copy.with_name("home")
            home.mkdir(parents=True)
            words = PLACE.sub(lambda _: shlex.quote(str(copy)), command)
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
        if not copy.is_dir():
            return "it ended well, and made nothing at that path"
        return look_over(copy, bool(FAULTS & set(setup.split())), env)


def look_over(copy: Path, faulty: bool, env: dict[str, str]) -> str:
    """What the checkup says of an instance that it should not, in a line, or nothing."""
    checkup = copy.with_name("copy-plugin") / "skills" / "system-checkup" / "scripts" / "checkup.py"
    if not checkup.is_file():
        return ""  # the plugin is somewhere else, or there is none yet
    done = subprocess.run([sys.executable, str(checkup)], cwd=copy, env=env, capture_output=True, text=True, timeout=LONGEST)
    if done.returncode not in (0, 1, FOUND):  # 1 where the instance is not set up yet
        return f"the checkup ended with {done.returncode} in it: {(done.stderr.strip() or 'nothing').splitlines()[-1][:300]}"
    if faulty and done.returncode != FOUND:
        return "the checkup does not find the fault that is put in it"
    if done.returncode == FOUND and not faulty:
        first = json.loads(done.stdout)["faults"][0]
        return f"the checkup finds a fault that is not meant: {first['check']} at {first['path']}: {first['problem']}"
    return ""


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
                faults.append((tests[0][0], f"what {named} would begin with is not right: {setup}: {why}"))
    for skill, text in faults:
        print(f"::error file=skills/{skill}/evals/evals.json::{text}" if args.github else f"{skill}: {text}")
    tests = sum(len(found) for found in setups.values())
    print(f"{tests} tests begin with {len(setups)} different setups. {len(faults) or 'No'} fault{'' if len(faults) == 1 else 's'}, "
          f"in {time.monotonic() - began:.0f} seconds.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
