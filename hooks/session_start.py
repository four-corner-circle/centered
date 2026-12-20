#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Start a conversation in a person's copy of Centered, where a plugin
carries Centered's skills.

Run as a session-start hook. The platform sends one JSON object on standard
input, with the conversation's working folder as "cwd". What this hands the
platform depends on the folder, taken from the top of its repository:

    a copy whose manifest.json names a plugin
        brings the copy up to date with sync_copy.py pull, then says to
        read the plugin's AGENTS.md first, where Centered's skills are, what
        the pull printed, and which of the plugin's skills the app does not
        list are in use here: the interest and shared skills on the
        person's list, with what each is for
    a folder where the person is trying Centered (trying.md, no manifest)
        says to read AGENTS.md first, and where Centered's skills are
    a folder with nothing in it yet that a copy may not hold
        a few lines: setup is there if the person wants it
    anywhere else, a folder with an AGENTS.md of its own included
        nothing

    session_start.py --format claude     Claude Code and Cowork
    session_start.py --format portable   clients of Agent Plugins 1.1

AGENTS.md is named, not handed over: a platform may cap what a hook hands
over, and Claude Code moves anything over 10,000 characters to a file.

Exit codes: 0, so that a conversation never fails to start because of this;
2 when the format is not given.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
SYNC = SKILLS / "plain-text-records" / "scripts" / "sync_copy.py"
SETUP = SKILLS / "centered-setup" / "scripts" / "setup_copy.py"
PULL_SECONDS = 40
PRINTED = 1500  # the most of what the pull printed that is handed over
WHEN_WANTED = ("interest", "shared")  # kinds the app does not list: they join the list when wanted
NAMED = 5000  # the most that is handed over about the skills in use that the app does not list


def top(cwd: Path) -> Path:
    """The top of the repository the conversation is in, or the folder
    itself outside one."""
    try:
        done = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=cwd, capture_output=True,
                              text=True, timeout=10)
        if done.returncode == 0 and done.stdout.strip():
            return Path(done.stdout.strip())
    except (OSError, subprocess.SubprocessError):
        pass
    return cwd


def manifest(folder: Path) -> dict | None:
    try:
        page = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return page if isinstance(page, dict) else None


def could_become_a_copy(folder: Path) -> bool:
    """Whether the folder holds nothing a copy may not: setup's own test."""
    try:
        spec = importlib.util.spec_from_file_location("centered_setup_copy", SETUP)
        setup = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(setup)
        return setup.others(folder) == 0
    except Exception:  # an unreadable setup says nothing about the folder
        return False


def pull(folder: Path) -> str:
    """Bring the copy up to date, and say how that went."""
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    try:
        done = subprocess.run([sys.executable, str(SYNC), "pull"], cwd=folder, capture_output=True, text=True,
                              timeout=PULL_SECONDS, env=env)
    except subprocess.TimeoutExpired:
        return ("Step 1 of AGENTS.md could not finish as the conversation began: the pull took too long. "
                "Run it yourself now.")
    except OSError:
        return "Step 1 of AGENTS.md could not run as the conversation began. Run it yourself now."
    printed = done.stdout.strip()
    if done.returncode != 0 or not printed:
        return "Step 1 of AGENTS.md did not finish as the conversation began. Run it yourself now."
    if len(printed) > PRINTED:
        return ("Step 1 of AGENTS.md has been done as the conversation began, and printed more than fits "
                "here. Run it again yourself, to see what it printed, and go by \"Keeping in step\" in "
                "plain-text-records.")
    return ("Step 1 of AGENTS.md has been done: this copy was brought up to date as the conversation "
            "began. Do not run it again now. It printed this, and \"Keeping in step\" in plain-text-records "
            f"says what to do with it:\n\n{printed}")


def description(skill: Path) -> str:
    """What a skill is for, from the top of its SKILL.md."""
    try:
        text = skill.read_text(encoding="utf-8")
    except OSError:
        return ""
    top = text.split("\n---", 1)[0] if text.startswith("---") else ""
    for line in top.splitlines():
        if line.startswith("description:"):
            return line.split(":", 1)[1].strip().strip("'\"")
    return ""


def in_use(found: dict) -> str:
    """The plugin's skills on the person's list that the app does not list."""
    names = sorted(entry["name"] for entry in found.get("skills", [])
                   if isinstance(entry, dict) and entry.get("type") in WHEN_WANTED and isinstance(entry.get("name"), str)
                   and (SKILLS / entry["name"] / "SKILL.md").is_file())
    if not names:
        return ""
    lines, left = [], []
    for name in names:
        line = f"- {name}, in {SKILLS / name}: {description(SKILLS / name / 'SKILL.md')}"
        if sum(len(kept) + 1 for kept in lines) + len(line) <= NAMED:
            lines.append(line)
        else:
            left.append(name)
    more = (f"\n\nAnd {len(left)} more, whose descriptions are at the top of each one's SKILL.md: "
            f"{', '.join(left)}." if left else "")
    return ("These of Centered's skills are in use here too, though your app does not list them. Each is in the "
            "plugin. Know when each applies, and read the whole of one when it does:\n\n" + "\n".join(lines) + more)


def beside(folder: Path, trying: bool) -> str:
    where = ("this folder is where the person is trying Centered with its sample records" if trying else
             "this folder is the person's own copy of it: their records and settings, and any skills of their own")
    return (
        f"Centered is installed as a plugin, and {where} ({folder}). Before anything else, read "
        f"{ROOT / 'AGENTS.md'} and follow it. Centered's own skills are in the plugin, in {SKILLS}: where "
        "AGENTS.md or a skill names a file under `skills/`, a skill of the person's own is in this folder and "
        "any other is in the plugin. Run every script from the top of this folder, by the plugin's path, as "
        f"in `python3 \"{SYNC}\" push`."
    )


def context(cwd: Path) -> str | None:
    """What to add to the conversation, or None."""
    folder = top(cwd)
    if (folder / "AGENTS.md").is_file():
        return None
    found = manifest(folder)
    if found is not None:
        if not isinstance(found.get("plugin"), dict):
            return None
        pulled = pull(folder)
        found = manifest(folder) or found  # the pull may have brought a newer list
        return "\n\n".join(part for part in (beside(folder, False), pulled, in_use(found)) if part)
    if (folder / "trying.md").is_file():
        return beside(folder, True)
    if could_become_a_copy(folder):
        return (
            f"Centered is installed as a plugin, and this folder ({folder}) holds nothing of anyone's yet. If "
            "the person wants to set Centered up or try it here, follow centered-setup, in "
            f"{SKILLS / 'centered-setup' / 'SKILL.md'}, and once it is set up or being tried, read "
            f"{ROOT / 'AGENTS.md'} and follow it. Otherwise nothing of Centered's applies here: say nothing "
            "about it."
        )
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Start a conversation in a copy of Centered.")
    parser.add_argument("--format", choices=("claude", "portable"), required=True)
    args = parser.parse_args()
    try:
        event = json.load(sys.stdin)
        cwd = Path(event["cwd"])
        text = context(cwd) if cwd.is_absolute() and cwd.is_dir() else None
    except Exception:  # whatever goes wrong, the conversation starts
        return 0
    if not text:
        return 0
    if args.format == "claude":
        result = {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}
    else:
        result = {"additional_context": text}
    json.dump(result, sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
