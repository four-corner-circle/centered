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
platform depends on the folder, taken from the top of its repository. Where
a conversation is given several repositories it may begin in the folder that
holds them: then it is the one of them that is a set-up copy.

    a copy (signs) whose manifest.json names a plugin
        brings the copy up to date with sync_copy.py pull, then says to
        read the plugin's AGENTS.md first, where Centered's skills are, what
        the pull printed, and which skills in use here the app does not
        list, with what each is for: the person's own, with the skill each
        stands in for or adds to, then the interest and shared skills on
        the person's list that no copy of theirs stands in for
    a copy whose list of skills is lost or damaged (settings.md has the
    line setup writes, and manifest.json is gone or lists no skills)
        says to run centered-setup's restore before anything else
    a folder where the person is trying Centered (trying.md, no manifest)
        says to read AGENTS.md first, and where Centered's skills are
    a copy that holds Centered's skills itself (AGENTS.md, and a manifest
    that names no plugin and lists skills of Centered's that are there)
        a few lines: its own skills are the ones in use, and where to read
        how it moves to the plugin, should the person ask for that
    a folder with nothing in it yet that a copy may not hold
        a few lines: setup is there if the person wants it
    anywhere else, a folder with an AGENTS.md of its own included, or a
    manifest.json that lists skills with no settings page of a copy
        nothing

    session_start.py --format claude     Claude Code and Cowork
    session_start.py --format portable   clients of Agent Plugins 1.1

AGENTS.md is named, not handed over: a platform may cap what a hook hands
over, and Claude Code moves anything over 10,000 characters to a file. For
the same reason, what is handed over about the skills in use is kept short:
the names of any that do not fit are given, and what each is for is at the
top of its SKILL.md.

Exit codes: 0, so that a conversation never fails to start because of this;
2 when the format is not given.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
# The pages of the interest and shared skills once more: some apps leave the SKILL.md of a skill the plugin does
# not list out of the plugin they install, and keep every other file.
AGAIN = ROOT / "when-wanted"
SYNC = SKILLS / "plain-text-records" / "scripts" / "sync_copy.py"
SETUP = SKILLS / "centered-setup" / "scripts" / "setup_copy.py"
PULL_SECONDS = 40
PRINTED = 1500  # the most of what the pull printed that is handed over
WHEN_WANTED = ("interest", "shared")  # kinds the app does not list: they join the list when wanted
NAMED = 4000  # the most that is handed over about the skills in use that the app does not list
UNNAMED = 500  # the most that is handed over of the names of those that do not fit
PUBLISHED = ("core", "method", "interest", "shared")  # the kinds of Centered's own skills
MOVE = SKILLS / "skill-updates" / "references" / "moving-to-the-plugin.md"
# Skills that keep a copy private and in step: only ever used as published, whatever another skill says.
AS_PUBLISHED = ("centered-setup", "outbox", "plain-text-records", "privacy-guard", "skill-updates")
# The line setup writes on the settings page of every copy, and nothing else would.
PRIVACY_LINE = re.compile(rb"(?m)^privacy:[ \t]*(?:local|checked|attested)[ \t]*\r?$")
TOP_FIELD = re.compile(r"(name|description|  centered-(?:type|overrides|enhances)):[ \t]*(.*)$")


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


def side_by_side(folder: Path) -> Path | None:
    """The one set-up copy among repositories that stand side by side in a
    folder which holds nothing else; None in any other folder."""
    try:
        each = [child for child in folder.iterdir() if child.is_dir() and not child.name.startswith(".")]
        copies = [child for child in each if signs(child)[1]] if all((child / ".git").exists() for child in each) else []
    except OSError:
        return None
    return copies[0] if len(copies) == 1 else None


def manifest(folder: Path) -> dict | None:
    try:
        page = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return page if isinstance(page, dict) else None


def signs(folder: Path) -> tuple[bool, bool]:
    """The two signs of a set-up copy, as the scripts read them: a
    manifest.json that lists skills, and the settings page's privacy line."""
    found = manifest(folder)
    try:
        page = (folder / "settings.md").read_bytes()
    except OSError:
        page = b""
    return found is not None and isinstance(found.get("skills"), list), bool(PRIVACY_LINE.search(page))


def plugin_name() -> str:
    """The plugin's name, as its own manifest gives it."""
    for page in (ROOT / ".claude-plugin" / "plugin.json", ROOT / "plugin.json"):
        try:
            given = json.loads(page.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(given, dict) and isinstance(given.get("name"), str) and given["name"]:
            return given["name"]
    return "centered"


def holds_its_own(folder: Path, found: dict | None) -> str | None:
    """In a copy that holds Centered's skills itself, which skills are in use,
    and where to read how it moves to the plugin; elsewhere None."""
    if found is None or isinstance(found.get("plugin"), dict):
        return None
    if not any(isinstance(entry, dict) and entry.get("type") in PUBLISHED and isinstance(entry.get("name"), str)
               and (folder / "skills" / entry["name"] / "SKILL.md").is_file() for entry in found.get("skills", [])):
        return None
    return (
        f"This folder ({folder}) is a person's own copy of Centered that holds Centered's skills itself, and "
        "Centered is installed as a plugin as well. Follow this folder's AGENTS.md. The skills in use are the "
        "ones in its own skills folder, at the versions its manifest.json notes, even where your app offers one "
        f"of them itself, as {plugin_name()}:NAME. Only if the person asks for the plugin to carry Centered's "
        f"skills here, or asks about the plugin, read {MOVE} and follow it."
    )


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


def top_of(skill: Path) -> dict[str, str]:
    """What a skill says about itself at the top of its SKILL.md: its name, what
    it is for, its kind, and any skills it stands in for or adds to."""
    try:
        text = skill.read_text(encoding="utf-8")
    except OSError:
        return {}
    if not text.startswith("---"):
        return {}
    fields: dict[str, str] = {}
    key = None
    for line in text[3:].split("\n---", 1)[0].splitlines():
        found = TOP_FIELD.match(line)
        if found:
            key, value = found.group(1).strip(), found.group(2).strip()
            fields[key] = "" if value in (">", ">-", "|", "|-") else value.strip("'\"")
        elif key == "description" and line.startswith(" ") and line.strip():
            fields[key] = f"{fields[key]} {line.strip()}".strip()
        else:
            key = None
    return fields


def names(text: str) -> list[str]:
    return [name for name in re.split(r"[\s,]+", text) if name]


def own(folder: Path, found: dict) -> tuple[list[tuple[str, str]], list[str], bool]:
    """The person's own skills, in the copy: for each, its name with how it
    stands to another skill, and a line about it; then the published skills a
    copy of theirs stands in for, and whether any of theirs adds to another."""
    listed = {entry.get("name") for entry in found.get("skills", []) if isinstance(entry, dict)
              and entry.get("type") == "user"}
    copies, adds, rest, standing_in = [], [], [], []
    for skill in sorted((folder / "skills").glob("*/SKILL.md")):
        name = skill.parent.name
        top = top_of(skill)
        if top.get("centered-type") != "user" and name not in listed:
            continue  # not the person's own: Centered's skills are in the plugin
        what = top.get("description", "")
        overrides = names(top.get("centered-overrides", ""))[:1]
        enhances = " and ".join(names(top.get("centered-enhances", "")))
        where = f"- {name}, in {skill.parent}:"
        if overrides and overrides[0] in AS_PUBLISHED:
            how = (f"meant to stand in for {overrides[0]}, which is only ever used as published, so it is never "
                   "used")
            copies.append((f"{name} ({how})", f"{where} {how}. {what}".rstrip()))
        elif overrides:
            standing_in.append(overrides[0])
            copies.append((f"{name} (their own copy of {overrides[0]})",
                           f"{where} their own copy of {overrides[0]}. {what}".rstrip()))
        elif enhances:
            adds.append((f"{name} (adds to {enhances})", f"{where} adds to {enhances}. {what}".rstrip()))
        else:
            rest.append((name, f"{where} {what}".rstrip()))
    return copies + adds + rest, standing_in, bool(adds)


def plugins_page(name: str) -> Path:
    """The page of one of Centered's skills in the plugin, in whichever of its two places it is."""
    page, again = SKILLS / name / "SKILL.md", AGAIN / f"{name}.md"
    return again if again.is_file() and not page.is_file() else page


def fitted(lines: list[tuple[str, str]], left: int) -> tuple[list[str], list[str], int]:
    """The lines that fit in what is left, the names of those that do not, and
    what is left after them."""
    kept, over = [], []
    for name, line in lines:
        if len(line) + 1 <= left:
            kept.append(line)
            left -= len(line) + 1
        else:
            over.append(name)
    return kept, over, left


def more(over: list[str], where: str, page: str) -> str:
    """The names of those that did not fit, as many as fit."""
    if not over:
        return ""
    shown, length = [], 0
    for name in over:
        if length + len(name) + 2 > UNNAMED:
            break
        shown.append(name)
        length += len(name) + 2
    rest = f", and {len(over) - len(shown)} others" if len(shown) < len(over) else ""
    return (f"\n\nAnd {len(over)} more, {where}, whose descriptions are at the top of each one's {page}: "
            f"{', '.join(shown)}{rest}.")


def in_use(folder: Path, found: dict) -> str:
    """The skills in use that the app does not list: the person's own, then the
    plugin's on the person's list that no copy of theirs stands in for."""
    mine, standing_in, adding = own(folder, found)
    plugin = found["plugin"].get("name") if isinstance(found.get("plugin"), dict) else None
    plugin = plugin if isinstance(plugin, str) and plugin else "centered"
    theirs = sorted(entry["name"] for entry in found.get("skills", [])
                    if isinstance(entry, dict) and entry.get("type") in WHEN_WANTED and isinstance(entry.get("name"), str)
                    and entry["name"] not in standing_in and plugins_page(entry["name"]).is_file())
    kept, over, left = fitted(mine, NAMED)
    parts = []
    if mine:
        how = []
        if standing_in:
            how.append("A copy of theirs is used in place of the skill it copies wherever that one is called for, "
                       f"even when your app offers that one itself, as {plugin}:{standing_in[0]}, and the copy's "
                       "name goes on the Skill: line.")
        if adding:
            how.append("A skill of theirs that adds to another is read in full each time that one is used, or a "
                       "copy in its place, whatever its description says.")
        parts.append(" ".join(["These skills are the person's own, in this folder, and your app does not list them.",
                               *how, "Know when each applies, and read the whole of one when it does:"])
                     + "\n\n" + "\n".join(kept) + more(over, "in this folder", "SKILL.md"))
    if theirs:
        lines = [(name, f"- {name}, in {plugins_page(name)}: {top_of(plugins_page(name)).get('description', '')}")
                 for name in theirs]
        kept, over, _ = fitted(lines, left)
        parts.append("These of Centered's skills are in use here too, though your app does not list them. The page of "
                     "each is in the plugin, as given here. Know when each applies, and read the whole of one when it "
                     f"does. The other files that a page names are in that skill's own folder in {SKILLS}.\n\n"
                     + "\n".join(kept)
                     + more(over, "in the plugin", f"page, {SKILLS}/NAME/SKILL.md or {AGAIN}/NAME.md"))
    return "\n\n".join(parts)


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
    if not (folder / ".git").exists():
        folder = side_by_side(folder) or folder
    listed, page = signs(folder)
    found = manifest(folder)
    if (folder / "AGENTS.md").is_file():
        return holds_its_own(folder, found if listed and page else None)
    if page and not listed:
        return (
            f"This folder ({folder}) is a person's own copy of Centered, and its list of skills, manifest.json, is "
            "lost or damaged. Run centered-setup's restore before anything else, as \"A copy that was set up "
            f"before\" says in {SKILLS / 'centered-setup' / 'SKILL.md'}."
        )
    if found is not None:
        if not page or not isinstance(found.get("plugin"), dict):
            return None
        pulled = pull(folder)
        found = manifest(folder) or found  # the pull may have brought a newer list
        return "\n\n".join(part for part in (beside(folder, False), pulled, in_use(folder, found)) if part)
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
