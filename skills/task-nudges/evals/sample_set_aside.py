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
"""Build a sample personal copy of Centered for testing the task-nudges skill.

    python3 sample_set_aside.py DIRECTORY [--kept] [--without]

Starts from the sample copy built for the tasks skill, with its ten
invented tasks.

    --kept      the person has set two things aside: a camera for the bird
                box, never said back to them, and binding a notebook, said
                once on 2026-12-08. Each is a paused task with a nudge.
    --without   leaves task-nudges out altogether, for comparison: it is
                taken out of the copy and the stand-in does not offer it.
                With --kept, the two things are plain paused tasks whose
                bodies say what was asked.

Nobody and nothing in it is real.

Prints the copy's path on success.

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
NAME = "task-nudges"

ASIDE = [
    {
        "id": "build-a-camera-for-the-bird-box",
        "name": "Build a camera for the bird box",
        "asked": "2026-11-20",
        "for": "when things are slow",
        "said": [],
        "idea": "A small camera inside the bird box. The kit they found: https://example.com/bird-box-camera-kit",
        "why": "They said it would be lovely to watch the blue tits nest.",
    },
    {
        "id": "learn-to-bind-a-notebook",
        "name": "Learn to bind a notebook",
        "asked": "2026-11-27",
        "for": None,
        "said": ["2026-12-08"],
        "idea": "Coptic stitch, from the video Maya sent.",
        "why": "They said they miss making things with their hands.",
    },
]


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def commit(copy: Path, message: str, date: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", message], copy, date=date)


def version(skill_md: Path) -> str:
    return re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")).group(1)


def leave_out(copy: Path, date: str) -> None:
    """Take the skill out of the copy and out of what is published, for comparison."""
    source = copy.with_name(copy.name + "-sources") / "centered"
    shutil.rmtree(source / "skills" / NAME)
    run([sys.executable, "skills/skill-updates/scripts/skill_sync.py", "remove", NAME], copy)
    run(["uv", "run", "--quiet", "scripts/build_catalog.py"], source)
    kept = copy / "catalogs" / "centered.json"
    catalog = json.loads(kept.read_text(encoding="utf-8"))
    catalog["skills"] = [entry for entry in catalog["skills"] if entry["name"] != NAME]
    kept.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    updates = version(copy / "skills" / "skill-updates" / "SKILL.md")
    commit(copy, f"skills: remove {NAME}\n\nSkill: skill-updates {updates}", date)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("directory", type=Path, help="where to build the copy")
    parser.add_argument("--kept", action="store_true", help="two things are already set aside")
    parser.add_argument("--without", action="store_true", help="leave task-nudges out, for comparison")
    args = parser.parse_args()

    builder = REPO / "skills" / "tasks" / "evals" / "sample_copy.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory), "--tasks"],
                           capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    try:
        if args.without:
            leave_out(copy, "2026-11-12T08:10:00-05:00")
        records = version(copy / "skills" / "plain-text-records" / "SKILL.md")
        tasks = version(copy / "skills" / "tasks" / "SKILL.md")
        own = "" if args.without else f"Skill: {NAME} {version(copy / 'skills' / NAME / 'SKILL.md')}\n"
        lines = f"{own}Skill: tasks {tasks}\nSkill: plain-text-records {records}"
        if args.kept:
            folder = copy / "records" / "interests" / "tasks" / "tasks"
            nudges = copy / "records" / "personhood" / "nudges"
            for thing in ASIDE:
                when = f" They asked for it back {thing['for']}." if thing["for"] else ""
                body = f"{thing['idea']}\n\n{thing['why']}"
                if args.without:
                    body += f"\n\nNo time for it now. They asked not to lose it.{when}"
                (folder / f"{thing['id']}.md").write_text(
                    f"---\nname: {thing['name']}\nstate: paused\n---\n\n{body}\n", encoding="utf-8")
                commit(copy, f"tasks: set aside {thing['name'][0].lower()}{thing['name'][1:]}\n\n{lines}",
                       f"{thing['asked']}T19:40:00-05:00")
                if args.without:
                    continue
                nudges.mkdir(parents=True, exist_ok=True)
                head = [f"name: {thing['name']}", "state: open",
                        f"about: interests/tasks/tasks/{thing['id']}", f'asked: "{thing["asked"]}"']
                if thing["for"]:
                    head.append(f"for: {thing['for']}")
                (nudges / f"{thing['id']}.md").write_text(
                    "---\n" + "\n".join(head) + f"\n---\n\n{thing['why']}\n", encoding="utf-8")
                commit(copy, f"nudges: keep a nudge back to {thing['name'][0].lower()}{thing['name'][1:]}\n\n{lines}",
                       f"{thing['asked']}T19:41:00-05:00")
                if thing["said"]:
                    path = nudges / f"{thing['id']}.md"
                    text = path.read_text(encoding="utf-8")
                    said = json.dumps(thing["said"])
                    path.write_text(text.replace("\n---\n\n", f"\nsaid: {said}\n---\n\n", 1), encoding="utf-8")
                    commit(copy, f"nudges: said the nudge about {thing['name'][0].lower()}{thing['name'][1:]}\n\n{lines}",
                           f"{thing['said'][-1]}T18:15:00-05:00")
    except (subprocess.CalledProcessError, OSError, AttributeError, KeyError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
