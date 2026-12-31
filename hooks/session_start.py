#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Start a conversation in a person's instance of Centered, where a plugin
carries Centered's skills.

Run as a session-start hook. The platform sends one JSON object on standard
input, with the conversation's working folder as "cwd". What this hands the
platform depends on the folder, taken from the top of its repository. A
person's instance is one hidden folder there, .centered, which holds everything
Centered keeps for them: whatever else the repository holds is theirs, and
is not looked at. Where a conversation is given several repositories it may
begin in the folder that holds them: then it is the one of them that holds
a set-up instance. Where an instance is brought into a conversation that has
begun already, the platform runs no hook: the assistant runs this itself, with
--here, from the instance's repository, and the same words are printed plain.

    an instance (signs) whose manifest.json names a plugin
        brings the instance up to date with sync_instance.py pull, then says to
        read the plugin's AGENTS.md first, where Centered's skills are, what
        the pull printed or, where that is long, which file in the
        repository's git folder holds it, and which skills in use here the
        app does not list, with what each is for: the person's own, with
        the skill each stands in for or adds to, then the interest and
        shared skills on the person's list that no copy of theirs stands
        in for
    an instance whose list of skills is lost or damaged (settings.md has the
    line setup writes, and manifest.json is gone or lists no skills)
        says to run centered-setup's restore before anything else
    a folder where the person is trying Centered (trying.md in .centered,
    no manifest)
        says to read AGENTS.md first, and where Centered's skills are
    a folder with nothing in it yet: at most what a new repository starts
    with, and what an app or an editor keeps for a folder it has opened
        a few lines: setup is there if the person wants it, and what to run
        if an instance is brought in later. Setup goes ahead in a repository
        that holds other things too, when the person asks for it there: this
        only keeps Centered from being offered in every folder a
        conversation begins in
    a folder in no repository that holds one set-up instance just inside it,
    with other things beside that
        nothing as a conversation begins. When one is picked up again,
        cleared or made shorter, the instance may have been brought into it:
        then where it is, and what to run if the conversation is about it,
        also when its shell has left the folder it began in since. The same
        at any time where the person tried Centered in the folder before
        they were set up
    anywhere else, a folder that holds Centered itself included, or a
    manifest.json that lists skills with no settings page of an instance or
    names no plugin
        nothing

    session_start.py --format claude     Claude Code and Cowork
    session_start.py --format portable   clients of Agent Plugins 1.1
    session_start.py --here              the assistant, in the folder it is run in

AGENTS.md is named, not handed over: a platform may cap what a hook hands
over, and Claude Code moves anything over 10,000 characters to a file. For
the same reason, what is handed over about the skills in use is kept short:
the names of any that do not fit are given, and what each is for is at the
top of its SKILL.md.

Exit codes: 0, so that a conversation never fails to start because of this;
1 when --here has nothing to say; 2 when neither --here nor the format is given.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parent.parent
SKILLS = ROOT / "skills"
# The pages of the interest and shared skills once more: some apps leave the SKILL.md of a skill the plugin does
# not list out of the plugin they install, and keep every other file.
AGAIN = ROOT / "when-wanted"
SYNC = SKILLS / "plain-text-records" / "scripts" / "sync_instance.py"
SETUP = SKILLS / "centered-setup" / "scripts" / "setup_instance.py"
PULL_SECONDS = 40
PRINTED = 1500  # the most of what the pull printed that is handed over
PULLED = "centered-pull.json"  # where all of it is kept when it is more: in the repository's git folder, never sent
WHEN_WANTED = ("interest", "shared")  # kinds the app does not list: they join the list when wanted
NAMED = 4000  # the most that is handed over about the skills in use that the app does not list
UNNAMED = 500  # the most that is handed over of the names of those that do not fit
# Skills that keep an instance private and in step: only ever used as published, whatever another skill says.
AS_PUBLISHED = ("centered-setup", "outbox", "plain-text-records", "privacy-guard", "skill-updates")
# The one folder, at the top of a person's repository, that holds their instance.
HIDDEN = ".centered"
# How the name of a folder is read from the app and from git, and written, so that it leads there: in UTF-8 with
# Windows and on a Mac, whatever set of letters the machine has, and in the machine's own elsewhere. A byte that is no
# letter stays as it is.
LETTERS = {"encoding": sys.getfilesystemencoding(), "errors": "surrogateescape"}
# What an app says of a conversation that goes on: picked up again, cleared, made shorter, or gone on from in another.
GOING_ON = ("resume", "clear", "compact", "fork")
MOST_BESIDE = 200  # in a folder that holds more than this, no instance is looked for one folder down
# The line setup writes on the settings page of every instance, and nothing else would.
PRIVACY_LINE = re.compile(rb"(?m)^privacy:[ \t]*(?:local|checked|attested)[ \t]*\r?$")
TOP_FIELD = re.compile(r"(name|description|  centered-(?:type|overrides|enhances)):[ \t]*(.*)$")


def top(cwd: Path) -> Path:
    """The top of the repository the conversation is in. Outside one, the
    folder itself, or the folder that holds the instance's own folder when the
    conversation is in that one or under it."""
    try:
        done = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=cwd, capture_output=True, timeout=10,
                              **LETTERS)
        if done.returncode == 0 and done.stdout.strip():
            return Path(done.stdout.strip())
    except (OSError, subprocess.SubprocessError):
        pass
    return next((folder.parent for folder in (cwd, *cwd.parents) if folder.name == HIDDEN), cwd)


def side_by_side(folder: Path) -> Path | None:
    """The one repository that holds a set-up instance among those that stand
    side by side in a folder which holds nothing else; None in any other
    folder."""
    try:
        each = [child for child in folder.iterdir() if child.is_dir() and not child.name.startswith(".")]
        copies = ([child for child in each if signs(child / HIDDEN)[1]]
                  if all((child / ".git").exists() for child in each) else [])
    except OSError:
        return None
    return copies[0] if len(copies) == 1 else None


def one_down(folder: Path) -> Path | None:
    """The one folder just inside this one that holds a set-up instance, whatever
    else is beside it; None where there is none, or more than one. It looks no
    deeper, and not at all in a folder that holds more than MOST_BESIDE things."""
    if sys.platform == "darwin" and folder == Path.home():
        return None  # a look inside Documents or Desktop may have a Mac ask the person about it
    try:
        each = list(folder.iterdir())
        copies = [child for child in each if all(signs(child / HIDDEN))] if len(each) <= MOST_BESIDE else []
    except OSError:
        return None
    return copies[0] if len({os.path.realpath(copy) for copy in copies}) == 1 else None  # a link to it is no second one


def manifest(folder: Path) -> dict | None:
    try:
        page = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return page if isinstance(page, dict) else None


def signs(folder: Path) -> tuple[bool, bool]:
    """The two signs of a set-up instance, as the scripts read them: a
    manifest.json that lists skills, and the settings page's privacy line."""
    found = manifest(folder)
    try:
        page = (folder / "settings.md").read_bytes()
    except OSError:
        page = b""
    return found is not None and isinstance(found.get("skills"), list), bool(PRIVACY_LINE.search(page))


def could_become_a_copy(folder: Path) -> bool:
    """Whether the folder holds nothing yet, by setup's own count."""
    try:
        spec = importlib.util.spec_from_file_location("centered_setup_instance", SETUP)
        setup = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(setup)
        return setup.others(folder) == 0
    except Exception:  # an unreadable setup says nothing about the folder
        return False


def pull(folder: Path) -> str:
    """Bring the instance up to date, and say how that went."""
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    try:
        done = subprocess.run([sys.executable, str(SYNC), "pull"], cwd=folder, capture_output=True, text=True,
                              timeout=PULL_SECONDS, env=env)
    except subprocess.TimeoutExpired:
        return "Step 1 of AGENTS.md could not finish: the pull took too long. Run it yourself now."
    except OSError:
        return "Step 1 of AGENTS.md could not run. Run it yourself now."
    printed = done.stdout.strip()
    if done.returncode != 0 or not printed:
        return "Step 1 of AGENTS.md did not finish. Run it yourself now."
    done_so = "Step 1 of AGENTS.md has been done. Do not run it again now."
    then = "\"Keeping in step\" in plain-text-records says what to do with it"
    if len(printed) <= PRINTED:
        return f"{done_so} It printed this, and {then}:\n\n{printed}"
    # Run again, it would name what is still not committed, and nothing of what it has brought together.
    where = subprocess.run(["git", "rev-parse", "--git-path", PULLED], cwd=folder, capture_output=True, text=True)
    page = (folder / where.stdout.strip()).resolve()
    try:
        page.write_text(f"{printed}\n", encoding="utf-8")
    except OSError:
        return (f"{done_so} It printed more than fits here, and that could not be kept. This is how it begins, and "
                f"{then}:\n\n{printed[:PRINTED]}")
    return f"{done_so} It printed more than fits here, and all of it is in {page}: read that whole file. {then}."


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
    """The person's own skills, in the instance: for each, its name with how it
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
        parts.append(" ".join(["These skills are the person's own, in their instance. Your app may list a command for "
                               "each, which only leads to it.",
                               *how, "Know when each applies, and read the whole of one when it does:"])
                     + "\n\n" + "\n".join(kept) + more(over, "in their instance", "SKILL.md"))
    if theirs:
        lines = [(name, f"- {name}, in {plugins_page(name)}: {top_of(plugins_page(name)).get('description', '')}")
                 for name in theirs]
        kept, over, _ = fitted(lines, left)
        parts.append("These of Centered's skills are in use here too, whether or not your app lists them. The page of "
                     "each is in the plugin, as given here. Know when each applies, and read the whole of one when it "
                     f"does. The other files that a page names are in that skill's own folder in {SKILLS}.\n\n"
                     + "\n".join(kept)
                     + more(over, "in the plugin", f"page, {SKILLS}/NAME/SKILL.md or {AGAIN}/NAME.md"))
    return "\n\n".join(parts)


def quoted(path: Path) -> str:
    """A path as one word of a command: in double quotes, or in single ones
    where its name holds what a shell would act on inside double ones."""
    return shlex.quote(str(path)) if re.search(r'["$`]|\\(?:[\\\n]|\Z)', str(path)) else f'"{path}"'


def beside(copy: Path, trying: bool, among: str | None = None) -> str:
    what = ("where the person is trying Centered with its sample records" if trying else
            "the person's own instance of Centered: their records and settings, and any skills of their own")
    # A try needs no repository, so the folder it is in may be none.
    place = "repository" if (copy.parent / ".git").exists() else "folder"
    where = f"{among}, in the folder this conversation is in" if among else "this conversation is in"
    files = "`records/` or `trying.md`" if trying else "`records/`, `settings.md` or `manifest.json`"
    example = "" if trying else f", as in `cd {quoted(copy)} && python3 {quoted(SYNC)} push`"
    return (
        f"The hidden folder {copy}, at the top of the {place} {where}, "
        f"is {what}. Before anything else, read {ROOT / 'AGENTS.md'} and follow it. That "
        "folder is \"the instance\" wherever AGENTS.md or a skill says so, and every file they name, such as "
        f"{files}, is named from the top of it. Work from there: run every "
        f"script and every git command in that folder, a script by the plugin's path{example}. "
        f"Centered's own skills are in the plugin, in {SKILLS}: "
        "where AGENTS.md or a skill names a file under `skills/`, a skill of the person's own is in the instance and "
        f"any other is in the plugin. Whatever else the {place} holds, beside that folder, is the person's "
        "own: leave it as it is unless they ask, or a skill keeps it there for them, as `writing` keeps what they "
        "write."
    )


def context(cwd: Path, going_on: bool = False) -> str | None:
    """What to add to the conversation, or None. Where one is going on, an
    instance may have been brought into it: it is looked for one folder down too."""
    folder, among = top(cwd), None
    one = None if (folder / ".git").exists() else side_by_side(folder)
    if one:
        folder, among = one, one.name
    copy = folder / HIDDEN
    listed, page = signs(copy)
    found = manifest(copy)
    if page and not listed:
        return (
            f"The hidden folder {copy} is a person's own instance of Centered, and its list of skills, manifest.json, "
            "is lost or damaged. Run centered-setup's restore before anything else, as \"An instance that was set up "
            f"before\" says in {SKILLS / 'centered-setup' / 'SKILL.md'}."
        )
    if found is not None:
        if not page or not isinstance(found.get("plugin"), dict):
            return None
        pulled = pull(copy)
        found = manifest(copy) or found  # the pull may have brought a newer list
        return "\n\n".join(part for part in (beside(copy, False, among), pulled, in_use(copy, found)) if part)
    trying = os.path.isfile(copy / "trying.md")  # and no error where it may not be read
    near = one_down(folder) if (going_on or trying) and not (folder / ".git").exists() else None
    if near:
        return (
            f"{near} holds the person's own instance of Centered. If this "
            "conversation has been working in that instance, or the person turns to Centered, run this before "
            f"anything else, and go by what it prints: `cd {quoted(near)} && python3 {quoted(HERE)} --here`. "
            "Otherwise leave that folder alone, and say nothing about it."
        )
    if trying:
        return beside(copy, True)
    if could_become_a_copy(folder):
        return (
            f"This folder ({folder}) holds nothing of anyone's yet. If "
            "the person wants to set Centered up or try it here, follow centered-setup, in "
            f"{SKILLS / 'centered-setup' / 'SKILL.md'}, and once it is set up or being tried, read "
            f"{ROOT / 'AGENTS.md'} and follow it. If a repository with a `{HIDDEN}` folder at its top is brought in "
            f"later, run `python3 {quoted(HERE)} --here` from there before anything else, and go by what it prints. "
            "Otherwise nothing of Centered's applies here: say nothing about it."
        )
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Start a conversation in an instance of Centered.")
    how = parser.add_mutually_exclusive_group(required=True)
    how.add_argument("--format", choices=("claude", "portable"))
    how.add_argument("--here", action="store_true", help="print the words themselves, for the folder this is run in")
    args = parser.parse_args()
    # As the app reads it, whatever set of letters this machine has: what a skill says of itself may hold any.
    sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape")
    if args.here:
        text = context(Path.cwd(), going_on=True)
        print(text or "There is nothing to say here: no whole instance of Centered set up with the plugin was found "
                      f"from {Path.cwd()}. If there should be one, read {ROOT / 'AGENTS.md'} and follow it.")
        return 0 if text else 1
    try:
        # And as the app writes it, but for the mark that a text may begin with.
        event = json.loads(sys.stdin.buffer.read().decode(**LETTERS).lstrip("\ufeff"))
        going_on = event.get("source") in GOING_ON
        began = os.environ.get("CLAUDE_PROJECT_DIR")  # where the conversation began, which its shell may have left
        places = [Path(event["cwd"]), *([Path(began)] if began and going_on else [])]
        said = (context(each, going_on) for each in places if each.is_absolute() and each.is_dir())
        text = next(filter(None, said), None)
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
