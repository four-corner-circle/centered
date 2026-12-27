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
"""Check a skill a person has made in their own instance of Centered, and list it.

Run from anywhere inside the instance.

    new_skill.py check NAME
        Read skills/NAME and report anything that would stop it working as
        a skill. Changes nothing.

    new_skill.py register NAME
        Run the same check, then add the skill to manifest.json as a user
        skill, or bring its entry up to date if it is already there, and
        write again the commands that call each skill by its name, as
        skill-updates keeps them. Makes no commit.

A skill of the person's own has a name that ends in "-user". There are three
kinds, and the name says which:

    NAME-user        where NAME is a published skill: the person's changed
                     copy of it, used in its place. It is made by
                     "skill_sync.py copy NAME" in the skill-updates skill,
                     never by hand, and its version stays the version of the
                     published skill it is in step with.
    NAME-user-pref   their preferences for the skill NAME, which it names
                     in centered-enhances: NAME when it is published,
                     NAME-user when it is the person's own.
    anything-user    a skill for something no published skill covers.
                     It may add to another of the person's own in
                     centered-enhances, as published skills add to each
                     other, but not to a copy (name the published skill,
                     which takes in its copy) and not round in a loop.

Both print one JSON object: "name", "version", "problems" (empty when all is
well), and for "register" whether the manifest entry is "new", and under
"commands" the files of the commands it wrote ("written") or took away
("removed").

The frontmatter at the top of SKILL.md is read in its simple form only: one
"key: value" per line, and under "metadata:" one indented "key: value" per
line. A value may be wrapped in double quotes. That is the form the
skill-maker skill writes.

Exit codes:
  0  done
  1  no manifest.json was found: this instance has not been set up
  2  bad usage
  3  problems were found; nothing was changed
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
PLAIN_TEXT = {".md", ".json", ".jsonl", ".py"}
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VERSION = re.compile(r"^\d+\.\d+\.\d+$")
RELATED = ("centered-overrides", "centered-enhances")
# The core skills that keep an instance private and in step: only ever used as published.
KEPT_AS_PUBLISHED = ("centered-setup", "outbox", "plain-text-records", "privacy-guard", "skill-updates")


def write_commands(copy: Path, manifest: dict) -> dict[str, list[str]]:
    """The commands that call each skill by its name, written again by the
    skill-updates script beside this skill's own folder. Where it cannot be
    read, nothing is written: the checkup finds them out of step, and puts
    them right."""
    try:
        spec = importlib.util.spec_from_file_location(
            "centered_skill_sync", Path(__file__).resolve().parents[2] / "skill-updates" / "scripts" / "skill_sync.py")
        sync = importlib.util.module_from_spec(spec)
        sys.modules["centered_skill_sync"] = sync
        spec.loader.exec_module(sync)
        return sync.what_changed(sync.write_commands(copy, manifest))
    except Exception:
        sys.modules.pop("centered_skill_sync", None)
        return {}


HIDDEN = ".centered"  # the one folder, at the top of a person's repository, that holds their instance


def find_copy(start: Path) -> Path | None:
    """The instance a folder is in or holds: looked for from inside the instance's
    own folder, and from the folders above it."""
    for folder in [start, *start.parents]:
        copy = folder if folder.name == HIDDEN else folder / HIDDEN
        if (copy / "manifest.json").is_file():
            return copy
    return None


def unquote(value: str) -> tuple[str, bool]:
    value = value.strip()
    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        try:
            return json.loads(value), True
        except json.JSONDecodeError:
            return value[1:-1], True
    return value, False


def frontmatter(text: str) -> tuple[dict, dict, list[str]]:
    """Return (fields, metadata, problems) from the top of a SKILL.md."""
    problems: list[str] = []
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, {}, ["SKILL.md does not start with a line of three dashes"]
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        return {}, {}, ["the frontmatter at the top of SKILL.md is never closed with three dashes"]
    fields: dict = {}
    metadata: dict = {}
    inside = None
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indented = line[0] in " \t"
        key, colon, value = line.strip().partition(":")
        if not colon:
            problems.append(f"this frontmatter line is not 'key: value': {line.strip()!r}")
            continue
        key = key.strip()
        if indented:
            if inside != "metadata":
                problems.append(f"only 'metadata' may hold indented lines, found: {line.strip()!r}")
                continue
            text_value, quoted = unquote(value)
            if key == "version" and not quoted:
                problems.append('the version needs double quotes around it, like "0.1.0"')
            metadata[key] = text_value
        else:
            inside = key if not value.strip() else None
            text_value, quoted = unquote(value)
            if not quoted and (": " in text_value or " #" in text_value):
                problems.append(f"the {key} holds ': ' or ' #', which YAML cannot read unquoted: "
                                "put the whole of it in double quotes, or reword it")
            fields[key] = text_value
    return fields, metadata, problems


def taken_names(copy: Path, manifest: dict) -> dict[str, str]:
    """Names in use by skills that are not the person's own, with where from."""
    taken: dict[str, str] = {}
    lists = [(path, path.stem) for path in sorted((copy / "catalogs").glob("*.json"))]
    plugin = manifest.get("plugin")
    if isinstance(plugin, dict):
        # Where a plugin carries the published skills, its catalog is in the
        # skills folder this script is in, and the instance keeps none of its own.
        lists.append((Path(__file__).resolve().parents[2] / "catalog.json", str(plugin.get("name") or "plugin")))
    for path, where in lists:
        try:
            for entry in json.loads(path.read_text(encoding="utf-8")).get("skills", []):
                taken.setdefault(entry["name"], where)
        except (json.JSONDecodeError, KeyError, TypeError, OSError):
            continue
    for entry in manifest.get("skills", []):
        if entry.get("type") != "user":
            taken[entry["name"]] = "installed"
    return taken


def read_page(page: Path) -> str:
    """A page or a log of the person's as text. A line that is not in UTF-8 was
    saved by an older program, most often on Windows, and is read as those
    write one."""
    def text_of(line: bytes) -> str:
        try:
            return line.decode("utf-8")
        except UnicodeDecodeError:
            return line.decode("cp1252", errors="replace")

    return "\n".join(map(text_of, page.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n").split(b"\n")))


def enhances_of(copy: Path, name: str) -> list[str]:
    """The skills that one skill says it adds to."""
    try:
        text = read_page(copy / "skills" / name / "SKILL.md")
    except OSError:
        return []
    return frontmatter(text)[1].get("centered-enhances", "").split()


def adds_to(copy: Path, start: str, target: str) -> bool:
    """Whether a skill adds to another, directly or through skills it adds to."""
    seen, waiting = set(), [start]
    while waiting:
        name = waiting.pop()
        if name == target:
            return True
        if name not in seen:
            seen.add(name)
            waiting += enhances_of(copy, name)
    return False


def check(copy: Path, manifest: dict, name: str) -> tuple[str, list[str]]:
    folder = copy / "skills" / name
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return "", [f"skills/{name}/SKILL.md does not exist"]
    text = read_page(skill_md)
    fields, metadata, problems = frontmatter(text)
    try:
        skill_md.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        problems.append("SKILL.md is not saved as UTF-8: read its letters such as \u00e9 the way they were written, and save it again")

    for key in sorted(set(fields) - FIELDS):
        problems.append(f"'{key}' is not one of the fields a skill may have")
    if fields.get("name") != name:
        problems.append(f"the name in SKILL.md is {fields.get('name')!r}, and the folder is {name!r}: they must match")
    if not NAME.match(name) or len(name) > 64:
        problems.append("a name is lowercase letters, numbers and single hyphens, at most 64 characters")
    description = fields.get("description") or ""
    if not description:
        problems.append("there is no description, so nothing says when this skill should be used")
    if len(description) > 1024:
        problems.append(f"the description is {len(description)} characters; the most is 1024")
    if "<" in description or ">" in description:
        problems.append("the description must not contain angle brackets")

    version = metadata.get("version", "")
    if not VERSION.match(version):
        problems.append('metadata needs a version of three numbers, like "0.1.0"')
    if metadata.get("centered-type") != "user":
        problems.append("metadata needs 'centered-type: user': a skill made in an instance is the person's own")

    installed = {entry["name"]: entry for entry in manifest.get("skills", [])}
    taken = taken_names(copy, manifest)
    if name in taken:
        problems.append(
            f"the name {name!r} belongs to a skill published for Centered ({taken[name]}); "
            f"preferences for it go in {name}-user-pref"
        )
    copied = installed.get(name, {}).get("copy_of")
    copied = copied if isinstance(copied, dict) else None
    overrides = metadata.get("centered-overrides", "").split()
    enhances = metadata.get("centered-enhances", "").split()
    if copied is not None:
        if overrides != [copied.get("name")]:
            problems.append(f"this is a copy of {copied.get('name')!r}, so centered-overrides names that skill and no other")
        if VERSION.match(version) and version != copied.get("version"):
            problems.append(
                f"a copy's version says which published version it is in step with: put it back to \"{copied.get('version')}\""
            )
    else:
        if overrides and name not in installed:
            problems.append(
                "centered-overrides is only for a changed copy of a published skill, which is made with "
                "'skill_sync.py copy' in the skill-updates skill; a preference uses centered-enhances"
            )
        if name not in installed:  # a new skill; one listed earlier keeps its name
            if name.endswith("-user-pref"):
                base = name[: -len("-user-pref")]
                if base not in enhances and f"{base}-user" not in enhances:
                    problems.append(
                        f"{name!r} holds preferences for {base!r}, so centered-enhances must name that skill, "
                        f"or {base}-user when the skill is the person's own"
                    )
            elif not name.endswith("-user"):
                problems.append(f"a skill of the person's own has a name ending in -user: call this one {name}-user")
            elif name[: -len("-user")] in taken:
                other = name[: -len("-user")]
                problems.append(
                    f"{name!r} is the name kept for a changed copy of {other!r}, made with 'skill_sync.py copy {other}' "
                    f"in the skill-updates skill; preferences for it go in {other}-user-pref"
                )
    for other in overrides:
        if other in KEPT_AS_PUBLISHED:
            problems.append(f"{other!r} keeps this instance private and in step, and is only ever used as published")
    for key in RELATED:
        for other in metadata.get(key, "").split():
            if other == name:
                problems.append(f"{key} names the skill itself")
            elif other not in installed and other.endswith("-user") and (other[:-5] in installed or other[:-5] in taken):
                continue  # their own copy has gone; the name means the published skill now
            elif other not in installed and other not in taken:
                problems.append(f"{key} names {other!r}, which is not a skill here or one that is available")
            elif installed.get(other, {}).get("type") == "user" and not (
                key == "centered-enhances" and name == f"{other}-pref"
            ):
                mine = installed[other]
                if key == "centered-overrides":
                    problems.append(f"{key} names {other!r}, which is also the person's own; change that skill instead")
                elif isinstance(mine.get("copy_of"), dict):
                    published = mine["copy_of"].get("name")
                    problems.append(f"{other!r} is a copy of {published!r}: name {published!r}, which takes in its copy")
                elif adds_to(copy, other, name):
                    problems.append(f"{other!r} already adds to {name!r}, so neither would come first")

    if len(text.splitlines()) > 500:
        problems.append("SKILL.md is over 500 lines; move detail into a file under references/")
    for path in sorted(folder.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix not in PLAIN_TEXT:
            problems.append(f"{path.relative_to(folder).as_posix()} is not a plain-text file (.md, .json, .jsonl or .py)")
    return version, problems


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check a skill a person has made in their own instance of Centered, and list it in manifest.json.",
        epilog="Exit codes: 0 done; 1 the instance has not been set up; 2 bad usage; 3 problems were found.",
    )
    parser.add_argument("action", choices=["check", "register"])
    parser.add_argument("name", help="the skill's name, which is also its folder under skills/")
    args = parser.parse_args()

    copy = find_copy(Path.cwd().resolve())
    if copy is None:
        print(f"No {HIDDEN} folder with a manifest.json here or above: this instance has not been set up.", file=sys.stderr)
        return 1
    manifest_path = copy / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    version, problems = check(copy, manifest, args.name)
    result: dict = {"name": args.name, "version": version, "problems": problems}
    if problems:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 3

    if args.action == "register":
        entries = {entry["name"]: entry for entry in manifest.get("skills", [])}
        result["new"] = args.name not in entries
        entries[args.name] = {
            **entries.get(args.name, {}), "name": args.name, "type": "user", "version": version, "source": "local",
        }
        manifest["skills"] = sorted(entries.values(), key=lambda entry: entry["name"])
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        commands = write_commands(copy, manifest)
        if commands:
            result["commands"] = commands
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
