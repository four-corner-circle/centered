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
# dependencies = ["pyyaml==6.0.3"]
# ///
"""Build the skills catalog and index from each skill's own SKILL.md.

Every skill describes itself in the frontmatter of its SKILL.md. This script
gathers those descriptions into skills/catalog.json and into the table in
skills/README.md, and checks each skill against the Centered conventions in
docs/skills.md on the way.

The catalog also lists the pages at the top of the repository that an
assistant reads first (AGENTS.md and CLAUDE.md, where a repository has
them), each with a fingerprint of its contents. Changing one of those
pages therefore changes the catalog.
Every file under skills/ that AGENTS.md names, and every file either page
links to, must exist, since an assistant is sent there before anything
else.

A major version of a skill changes what it keeps, so it has a page in
references/moves/ that says what an instance already in use does about it,
and every page there belongs to a version of the skill or to an offer that
was taken in.

It also keeps the kinds of skill in step. A skill overrides only skills of
a kind below its own, and enhances only those or skills of its own kind,
in the order docs/skills.md gives. Every script that lists the kinds an
instance takes in lists the same ones as this script, so that a kind added
here is taken in, kept read-only and labelled like the others.

It writes the list of skills that the plugin's entry in
.claude-plugin/marketplace.json names: every published skill but those
of the kinds that join a person's list only when one is wanted, so that
an app loads the core and method skills as soon as the plugin is
installed, and the rest only when a person comes to use one. Every
script that names those kinds, as WHEN_WANTED, names the same ones.

Run it from anywhere inside the repository:

    uv run scripts/build_catalog.py            build both files
    uv run scripts/build_catalog.py --check    change nothing, report only

Results are printed to standard output as JSON. Problems are printed to
standard error, one per line.

Exit codes:
    0  everything is valid and up to date (or was just written)
    1  one or more skills break the conventions; nothing was written
    2  --check only: the catalog, the index or the plugin's list is out of date
    3  the repository layout could not be read
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

CATALOG_VERSION = "1"
# Today's date or time by the machine's own clock, and the mark on the one
# line where a script may fall back to it.
MACHINE_CLOCK = re.compile(r"\b(?:date|datetime)\.(?:today|now)\(\s*\)|\btime\.localtime\(\s*\)")
NO_TIME_ZONE = "# no time zone kept"
# A path that reaches a skill through the instance's skills folder by name.
THROUGH_COPY = re.compile(r'/\s*"skills"\s*/\s*"([a-z0-9-]+)"')
# A path to a skill's scripts, as a script finds another skill's beside it.
SKILL_SCRIPTS = re.compile(r'"([a-z0-9-]+)"\s*/\s*"scripts"')
# A skill's script named from the instance's top folder, and a script named as a
# skill names it: from its own folder, or another skill's from beside it.
FROM_THE_TOP = re.compile(r"(?<![\w./-])skills/([a-z0-9-]+)/scripts/")
NAMED_SCRIPT = re.compile(r"(?<![\w./-])((?:\.\./[a-z0-9-]+/)?scripts/[A-Za-z0-9_.-]+\.py)")
# A Skill: line in an example, as an assistant copies it into a commit.
EXAMPLE_SKILL_LINE = re.compile(r"^\s*Skill: ([a-z0-9-]+) (\S+)\s*$")
# A key a script reads or writes at the top of manifest.json, and the page
# that describes every one of them.
MANIFEST_KEY = (
    re.compile(r'\bmanifest(?:\[|\.(?:get|setdefault|pop)\()\s*"([a-z_]+)"'),
    re.compile(r'"manifest\.json"\)\)?\.read_(?:text|bytes)\([^()]*\)\)\.get\(\s*"([a-z_]+)"'),
)
MANIFEST_PAGE = "docs/catalog-and-manifest.md"
ALLOWED_FRONTMATTER = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
SKILL_TYPES = {"core", "method", "interest", "shared", "user"}
# The kinds, lowest first, as in "Kinds of skill and their order" in
# docs/skills.md. A skill higher in the order is used when more than one fits.
KIND_ORDER = ("core", "method", "interest", "shared", "user")
ALLOWED_SUFFIXES = {".md", ".json", ".jsonl", ".py"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Semantic Versioning 2.0.0, without build metadata.
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(-[0-9A-Za-z-]+(\.[0-9A-Za-z-]+)*)?$"
)
# The page of the one-time move a version of a skill asks of an instance already in use is named by that version, and
# begins with the day it is published. A major version always has one, but for those published before that was so.
MOVE_VERSION = re.compile(r"\d+\.\d+\.\d+")
MOVE_DAY = re.compile(r"\A---\npublished: (\d{4}-\d{2}-\d{2})\n---\n")
WITHOUT_A_PAGE = {("people", 1), ("plain-text-records", 1), ("plain-text-records", 2)}
# Pages at the top of the repository that a personal instance receives by update.
PAGES = ("AGENTS.md", "CLAUDE.md")
# The published kinds that join a person's list beside the plugin only when
# one is wanted. The plugin's entry in its marketplace names the skills of
# every other published kind, which an app loads as soon as it is installed.
WHEN_WANTED = ("interest", "shared")
MARKETPLACE = ".claude-plugin/marketplace.json"
# Where that entry has an app take the plugin from, as in scripts/check_plugin.py.
RELEASED = {"source": "url", "url": "https://github.com/four-corner-circle/centered.git", "ref": "release"}
# Some apps leave the SKILL.md of a skill that the plugin does not list out of the plugin they install, and keep
# every other file. So the page of each such skill is in this folder as well, word for word.
AGAIN = "when-wanted"
AGAIN_PAGE = """# The skills that join when they are wanted

Each page here is the `SKILL.md` of an interest or a shared skill once more,
word for word. The plugin lists only 4C² Centered's core and method skills, so
that an app's own list of skills stays short. Some apps then leave the
`SKILL.md` of every other skill out of the plugin they install. They keep the
rest of its folder, and they keep this one.

Do not change a page here. Change the skill in `skills/`, and run
`python3 scripts/build_catalog.py`, which writes them.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
"""
INDEX_START = "<!-- skills-index:start -->"
INDEX_END = "<!-- skills-index:end -->"
MAX_SKILL_LINES = 500


def repo_root(start: Path) -> Path:
    """Return the top of the repository that holds this script."""
    for folder in [start, *start.parents]:
        if (folder / "skills").is_dir() and (folder / "docs").is_dir():
            return folder
    raise FileNotFoundError(
        "Could not find the repository top: no folder above "
        f"{start} holds both skills/ and docs/."
    )


def skill_files(skill_dir: Path) -> list[Path]:
    """List a skill's files: tracked by git, or new and not ignored."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "-co", "--exclude-standard", "-z", "."],
            cwd=skill_dir,
            check=True,
            capture_output=True,
        ).stdout.decode("utf-8")
        files = [skill_dir / p for p in out.split("\0") if p]
    except (OSError, subprocess.CalledProcessError):
        files = [p for p in skill_dir.rglob("*") if p.is_file()]
    return sorted(p for p in files if p.is_file())


def digest(skill_dir: Path, files: list[Path]) -> str:
    """Fingerprint a skill's files, as defined in docs/catalog-and-manifest.md."""
    lines = []
    for path in sorted(files, key=lambda p: p.relative_to(skill_dir).as_posix()):
        file_hash = hashlib.sha256(path.read_bytes()).hexdigest()
        lines.append(f"{file_hash}  {path.relative_to(skill_dir).as_posix()}\n")
    return "sha256:" + hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


def read_frontmatter(skill_md: Path) -> tuple[dict, int]:
    """Return a SKILL.md's frontmatter and its total number of lines."""
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md does not start with YAML frontmatter")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("frontmatter is not a set of fields")
    return data, len(text.splitlines())


def kind_lists(root: Path) -> list[tuple[str, str, set]]:
    """Every list of kinds a script assigns at its top level, as (path, name, kinds).

    A list of kinds is a set, list or tuple of two or more kind names,
    "core" among them. Each must name every published kind, with "user"
    or without it, so that a kind added later is never left out of one.
    """
    found = []
    for path in sorted(root.glob("skills/*/scripts/*.py")) + sorted(root.glob("scripts/*.py")):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            continue
        for node in tree.body:
            if not isinstance(node, ast.Assign):
                continue
            try:
                value = ast.literal_eval(node.value)
                words = set(value) if isinstance(value, (set, frozenset, list, tuple)) else set()
            except (ValueError, TypeError, SyntaxError, MemoryError, RecursionError):
                continue
            if len(words) < 2 or "core" not in words or not words <= SKILL_TYPES:
                continue
            for target in node.targets:
                if isinstance(target, ast.Name):
                    found.append((path.relative_to(root).as_posix(), target.id, words))
    return found


def when_wanted_lists(root: Path) -> list[tuple[str, object]]:
    """Every WHEN_WANTED a script or hook assigns at its top level, as (path, value)."""
    found = []
    for path in [*sorted(root.glob("skills/*/scripts/*.py")), *sorted(root.glob("scripts/*.py")),
                 *sorted(root.glob("hooks/*.py"))]:
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            continue
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == "WHEN_WANTED"
                                                    for target in node.targets):
                try:
                    value = ast.literal_eval(node.value)
                except (ValueError, TypeError, SyntaxError, MemoryError, RecursionError):
                    value = None
                found.append((path.relative_to(root).as_posix(), value))
    return found


def manifest_keys(root: Path) -> tuple[set[str], dict[str, str]]:
    """The fields of manifest.json its page describes, and where scripts use each top-level one.

    The page's table of fields is under "## The manifest". A script uses a key
    when it reads or writes it on a value named manifest, or straight from
    the file as it reads it.
    """
    described: set[str] = set()
    page = root / MANIFEST_PAGE
    text = page.read_text(encoding="utf-8") if page.is_file() else ""
    section = text.partition("\n## The manifest\n")[2].split("\n## ")[0]
    for line in section.splitlines():
        if line.startswith("| `"):
            described |= set(re.findall(r"`([a-z_]+)`", line.split("|")[1]))
    used: dict[str, str] = {}
    for path in sorted(root.glob("skills/*/scripts/*.py")) + sorted(root.glob("scripts/*.py")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for pattern in MANIFEST_KEY:
                for key in pattern.findall(line):
                    used.setdefault(key, f"{path.relative_to(root).as_posix()}, line {number}")
    return described, used


def article(word: str) -> str:
    """The article for a kind of skill: "an interest skill", "a core skill"."""
    return "an" if word[:1] in "aeiou" else "a"


def kind_problems(entries: list[dict]) -> list[str]:
    """Where a skill overrides or enhances a skill its kind may not."""
    kinds = {entry["name"]: entry["type"] for entry in entries}
    problems = []
    for entry in entries:
        rank = KIND_ORDER.index(entry["type"])
        for key in ("overrides", "enhances"):
            for other in entry.get(key, []):
                if other not in kinds:
                    continue
                theirs = KIND_ORDER.index(kinds[other])
                if theirs > rank or (theirs == rank and key == "overrides"):
                    problems.append(
                        f"{entry['name']}: it {key} {other}, {article(kinds[other])} {kinds[other]} skill. "
                        "A skill overrides only skills of a kind below its own, and enhances only those or "
                        "skills of its own kind (docs/skills.md, Kinds of skill and their order)"
                    )
    return problems


def move_problems(root: Path, entries: list[dict]) -> list[str]:
    """Where a major version has no page for the instances already in use, and
    each page of a one-time move that would never be followed, or in the
    wrong order."""
    def number(version: str) -> tuple[int, ...]:
        return tuple(int(part) for part in version.split("-")[0].split("."))

    problems = []
    for entry in entries:
        name, folder = entry["name"], root / entry["path"] / "references" / "moves"
        pages = {page.stem: page for page in sorted(folder.glob("*"))}
        for major in range(1, number(entry["version"])[0] + 1):
            if f"{major}.0.0" not in pages and (name, major) not in WITHOUT_A_PAGE:
                problems.append(f"{name}: version {major}.0.0 has no references/moves/{major}.0.0.md, which says what "
                                "an instance already in use does about it, as docs/skills.md says under Versions")
        before = ""
        for version in sorted(filter(MOVE_VERSION.fullmatch, pages), key=number):
            day = MOVE_DAY.match(pages[version].read_text(encoding="utf-8"))
            if number(version) > number(entry["version"]):
                problems.append(f"{name}: references/moves/{version}.md is for a version after the skill's own, "
                                f"{entry['version']}")
            if not day:
                problems.append(f"{name}: references/moves/{version}.md does not begin with the day it is published, "
                                "as docs/skills.md shows under Versions")
            elif day.group(1) < before:
                problems.append(f"{name}: references/moves/{version}.md was published before the page of the version "
                                "before it, by the days the two give")
            before = max(before, day.group(1) if day else "")
        ids = [offer.partition(":")[2][:12] for offer in entry.get("taken_in", [])]
        problems += [f"{name}: references/moves/{page.name} is named by no version, and by no offer taken in"
                     for stem, page in pages.items() if not MOVE_VERSION.fullmatch(stem) and stem not in ids]
    return problems


def names_field(metadata: dict, key: str, problems: list[str]) -> list[str]:
    """Read a space-separated list of skill names from the metadata."""
    value = metadata.get(key)
    if value is None:
        return []
    names = str(value).split()
    for name in names:
        if not NAME_RE.match(name):
            problems.append(f"metadata {key}: '{name}' is not a valid skill name")
    return names


def read_skill(skill_dir: Path, root: Path) -> tuple[dict | None, list[str]]:
    """Check one skill. Return its catalog entry and any problems found."""
    problems: list[str] = []
    try:
        front, line_count = read_frontmatter(skill_dir / "SKILL.md")
    except (OSError, ValueError, yaml.YAMLError) as error:
        return None, [str(error)]

    extra = set(front) - ALLOWED_FRONTMATTER
    if extra:
        problems.append(
            "frontmatter has fields the Agent Skills specification does not "
            f"allow: {', '.join(sorted(extra))}"
        )

    name = front.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > 64:
        problems.append(
            "name must be 1-64 lowercase letters, numbers and single hyphens"
        )
    elif name != skill_dir.name:
        problems.append(f"name '{name}' does not match folder '{skill_dir.name}'")
    elif name.endswith(("-user", "-user-pref")):
        problems.append("a name ending in -user or -user-pref is kept for a person's own skills")

    description = front.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append("description is missing")
    else:
        if len(description) > 1024:
            problems.append(f"description is {len(description)} characters; the limit is 1024")
        if "<" in description or ">" in description:
            problems.append("description must not contain angle brackets")

    if not isinstance(front.get("license"), str) or not front["license"].strip():
        problems.append("license is missing")

    metadata = front.get("metadata")
    if not isinstance(metadata, dict):
        problems.append("metadata is missing")
        metadata = {}
    for key, value in metadata.items():
        if not isinstance(value, str):
            problems.append(f"metadata {key}: the value must be a string (add quotes)")

    version = metadata.get("version")
    if not isinstance(version, str) or not SEMVER_RE.match(version):
        problems.append("metadata version must be a Semantic Version such as \"0.1.0\"")

    skill_type = metadata.get("centered-type")
    if skill_type not in SKILL_TYPES:
        problems.append(
            f"metadata centered-type must be one of: {', '.join(sorted(SKILL_TYPES))}"
        )

    overrides = names_field(metadata, "centered-overrides", problems)
    enhances = names_field(metadata, "centered-enhances", problems)

    if line_count > MAX_SKILL_LINES:
        problems.append(f"SKILL.md is {line_count} lines; keep it under {MAX_SKILL_LINES}")

    files = skill_files(skill_dir)
    for path in files:
        if path.suffix not in ALLOWED_SUFFIXES:
            problems.append(
                f"{path.relative_to(skill_dir).as_posix()}: only "
                f"{', '.join(sorted(ALLOWED_SUFFIXES))} files are allowed"
            )

    # A script takes today's date where the person is, by the time zone on
    # their settings page. The machine's clock may be set to another zone,
    # so it is only the fallback for an instance with none kept, and says so.
    for path in files:
        shown = path.relative_to(skill_dir).as_posix()
        if not (shown.startswith("scripts/") and path.suffix == ".py"):
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if MACHINE_CLOCK.search(line) and not line.rstrip().endswith(NO_TIME_ZONE):
                problems.append(
                    f"{shown}, line {number}: today's date comes from the machine's clock; "
                    f"go by time_zone on the settings page, as docs/skills.md says under Scripts"
                )
            # Centered's skills sit side by side, and a published one is not
            # always kept in the instance, so a script finds another from its own folder.
            found = THROUGH_COPY.search(line)
            if found:
                problems.append(
                    f"{shown}, line {number}: it reaches {found.group(1)} through the instance's skills folder; "
                    f"find it from this script's own folder, as docs/skills.md says under Scripts"
                )

    # A skill names its files from its own folder, as the Agent Skills
    # standard does: a skill is not always kept in the person's instance.
    for path in files:
        shown = path.relative_to(skill_dir).as_posix()
        if shown.startswith("evals/") or path.suffix not in (".md", ".py"):
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            found = FROM_THE_TOP.search(line)
            if found:
                problems.append(
                    f"{shown}, line {number}: it names a script of {found.group(1)} from the instance's top folder; "
                    f"name it from this skill's own folder, as docs/skills.md says under Writing the instructions"
                )
            if path.suffix == ".md":
                for named in NAMED_SCRIPT.findall(line):
                    if not (skill_dir / named).resolve().is_file():
                        problems.append(f"{shown}, line {number}: it names {named}, which is not there")

    if problems:
        return None, problems

    entry: dict = {
        "name": name,
        "type": skill_type,
        "version": version,
        "description": " ".join(description.split()),
    }
    if overrides:
        entry["overrides"] = overrides
    if enhances:
        entry["enhances"] = enhances
    entry["path"] = skill_dir.relative_to(root).as_posix()
    entry["digest"] = digest(skill_dir, files)
    return entry, []


def page_entries(root: Path) -> list[dict]:
    """List the top-level pages an assistant reads first, with fingerprints."""
    return [
        {"path": name, "digest": "sha256:" + hashlib.sha256((root / name).read_bytes()).hexdigest()}
        for name in PAGES
        if (root / name).is_file()
    ]


def first_sentence(text: str) -> str:
    """Return the opening sentence of a description, for the index table."""
    match = re.match(r"(.+?[.!?])(\s|$)", text)
    sentence = match.group(1) if match else text
    return sentence.replace("|", "\\|")


def index_table(entries: list[dict]) -> str:
    """Build the Markdown table shown in skills/README.md."""
    rows = ["| Skill | Kind | Version | What it is for |", "|---|---|---|---|"]
    if not entries:
        rows.append("| *No skills yet.* | | | |")
    for entry in entries:
        rows.append(
            f"| [`{entry['name']}`]({entry['name']}/SKILL.md) | {entry['type']} | {entry['version']} "
            f"| {first_sentence(entry['description'])} |"
        )
    return "\n".join(rows)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Build skills/catalog.json and the index in skills/README.md "
            "from each skill's SKILL.md, checking every skill against the "
            "Centered conventions."
        ),
        epilog=(
            "Exit codes: 0 valid and up to date; 1 a skill breaks the "
            "conventions; 2 (--check) files are out of date; 3 the "
            "repository layout could not be read."
        ),
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="change nothing; report whether the files are valid and up to date",
    )
    parser.add_argument(
        "--repository",
        help=(
            "owner/name of this repository; defaults to the value already "
            "in skills/catalog.json"
        ),
    )
    args = parser.parse_args()

    try:
        root = repo_root(Path(__file__).resolve().parent)
    except FileNotFoundError as error:
        print(error, file=sys.stderr)
        return 3
    skills_dir = root / "skills"
    catalog_path = skills_dir / "catalog.json"
    index_path = skills_dir / "README.md"

    repository = args.repository
    if not repository and catalog_path.exists():
        try:
            repository = json.loads(catalog_path.read_text(encoding="utf-8")).get("repository")
        except json.JSONDecodeError:
            repository = None
    if not repository:
        print(
            "Could not tell which repository this is. Pass --repository owner/name.",
            file=sys.stderr,
        )
        return 3

    entries: list[dict] = []
    failed = False
    for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
        entry, problems = read_skill(skill_md.parent, root)
        for problem in problems:
            print(f"{skill_md.parent.name}: {problem}", file=sys.stderr)
        if entry is None:
            failed = True
        else:
            entries.append(entry)
    if failed:
        return 1

    # Every file AGENTS.md or CLAUDE.md sends an assistant to must be here:
    # they are read first in every conversation, and a page they name or
    # link to cannot go missing.
    faults = []
    for page in PAGES:
        if not (root / page).is_file():
            continue
        text = (root / page).read_text(encoding="utf-8")
        named = set(re.findall(r"`(skills/[^`\s*<>]+)`", text)) if page == "AGENTS.md" else set()
        named |= {link for link in re.findall(r"\]\(([^)\s#]+)(?:#[^)\s]*)?\)", text)
                  if not re.match(r"[a-z][a-z0-9+.-]*:", link)}
        faults += [f"{page}: it names {path}, which is not in the repository"
                   for path in sorted(named) if not (root / path).exists()]
    # A commit-message example names the version its skill is now, on every
    # page of every skill, indented or not: an assistant copies it.
    versions = {entry["name"]: entry["version"] for entry in entries}
    for entry in entries:
        skill_dir = root / entry["path"]
        for page in skill_files(skill_dir):
            shown = page.relative_to(skill_dir).as_posix()
            if page.suffix != ".md" or shown.startswith("evals/"):
                continue
            for number, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
                found = EXAMPLE_SKILL_LINE.match(line)
                if found and versions.get(found.group(1), found.group(2)) != found.group(2):
                    faults.append(f"{entry['name']}: {shown}, line {number}: an example says 'Skill: "
                                  f"{found.group(1)} {found.group(2)}'; the version is {versions[found.group(1)]}")
    # A skill stands in for, or adds to, only what its kind may.
    faults += kind_problems(entries)
    # Every list of kinds in a script names every published kind.
    published = SKILL_TYPES - {"user"}
    for path, name, kinds in kind_lists(root):
        if kinds not in (published, SKILL_TYPES):
            faults.append(f"{path}: {name} lists {', '.join(sorted(kinds))}; a list of kinds names every "
                          f"published kind, {', '.join(sorted(published))}, with 'user' or without it")
    # The kinds that join a person's list only when one is wanted are the
    # same in every script and hook that names them.
    for path, value in when_wanted_lists(root):
        if not isinstance(value, (set, frozenset, list, tuple)) or set(value) != set(WHEN_WANTED):
            faults.append(f"{path}: WHEN_WANTED names other kinds than {', '.join(WHEN_WANTED)}, the ones "
                          f"scripts/build_catalog.py leaves out of the plugin's list")
    # A skill beside a script is not always one the person has, so a script
    # that runs one that is not core looks in manifest.json first.
    types = {entry["name"]: entry["type"] for entry in entries}
    for script in sorted(root.glob("skills/*/scripts/*.py")):
        text = script.read_text(encoding="utf-8")
        for name in sorted(set(SKILL_SCRIPTS.findall(text))):
            if name != script.parents[1].name and types.get(name, "core") != "core" and "manifest.json" not in text:
                faults.append(f"{script.relative_to(root).as_posix()}: it runs a script of {name} without "
                              f"looking in manifest.json for whether the person has {name}, as docs/skills.md "
                              f"says under Scripts")
    # Every field of manifest.json that a script uses is described on its
    # page, and every field described there is one a script uses.
    described, used = manifest_keys(root)
    faults += [f"{place}: it uses '{key}' in manifest.json, which {MANIFEST_PAGE} does not describe"
               for key, place in sorted(used.items()) if key not in described]
    scripts = "\n".join(path.read_text(encoding="utf-8")
                        for path in [*root.glob("skills/*/scripts/*.py"), *root.glob("scripts/*.py")])
    faults += [f"{MANIFEST_PAGE}: it describes '{key}' in manifest.json, which no script uses"
               for key in sorted(described) if f'"{key}"' not in scripts]
    for fault in faults:
        print(fault, file=sys.stderr)
    if faults:
        return 1

    # Offers from people's instances that have become part of a skill. An instance
    # that finds its own offer here puts its own version of the skill away.
    taken_path = skills_dir / "taken-in.json"
    if taken_path.is_file():
        try:
            taken = json.loads(taken_path.read_text(encoding="utf-8"))
            good = isinstance(taken, dict) and all(
                isinstance(ids, list) and all(isinstance(i, str) and re.fullmatch(r"sha256:[0-9a-f]{64}", i) for i in ids)
                for ids in taken.values())
        except ValueError:
            good = False
        names = {entry["name"] for entry in entries}
        if not good or set(taken) - names:
            print("skills/taken-in.json: must map the names of skills here to lists of sha256: ids", file=sys.stderr)
            return 1
        for entry in entries:
            if taken.get(entry["name"]):
                entry["taken_in"] = sorted(set(taken[entry["name"]]))
    faults = move_problems(root, entries)
    for fault in faults:
        print(fault, file=sys.stderr)
    if faults:
        return 1

    catalog = {"catalog_version": CATALOG_VERSION, "repository": repository, "skills": entries}
    pages = page_entries(root)
    if pages:
        catalog["pages"] = pages
    catalog_text = json.dumps(catalog, indent=2, ensure_ascii=False) + "\n"

    index_text = index_path.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(INDEX_START) + r".*?" + re.escape(INDEX_END), re.DOTALL
    )
    if not pattern.search(index_text):
        print(
            f"skills/README.md has no {INDEX_START} ... {INDEX_END} section "
            "for the index table.",
            file=sys.stderr,
        )
        return 3
    new_index_text = pattern.sub(
        lambda _: f"{INDEX_START}\n{index_table(entries)}\n{INDEX_END}", index_text
    )

    # The skills an app loads as soon as the plugin is installed: the
    # marketplace entry of the plugin this repository carries names them.
    market_path = root / MARKETPLACE
    market_text = new_market_text = ""
    if market_path.is_file():
        market_text = market_path.read_text(encoding="utf-8")
        try:
            market = json.loads(market_text)
            carried = [plugin for plugin in market["plugins"]
                       if isinstance(plugin, dict) and plugin.get("source") == RELEASED]
        except (ValueError, KeyError, TypeError):
            carried = []
        if len(carried) != 1:
            print(f"{MARKETPLACE}: it must list one plugin whose source is the branch release of this "
                  f"repository, the one it carries", file=sys.stderr)
            return 1
        listed = SKILL_TYPES - {"user"} - set(WHEN_WANTED)
        carried[0]["skills"] = [f"./skills/{entry['name']}" for entry in entries if entry["type"] in listed]
        new_market_text = json.dumps(market, indent=2, ensure_ascii=False) + "\n"

    changed = []
    current_catalog = catalog_path.read_text(encoding="utf-8") if catalog_path.exists() else ""
    if catalog_text != current_catalog:
        changed.append("skills/catalog.json")
    if new_index_text != index_text:
        changed.append("skills/README.md")
    if new_market_text and new_market_text != market_text:
        changed.append(MARKETPLACE)
    again = {f"{AGAIN}/README.md": AGAIN_PAGE.encode("utf-8")}
    again.update({f"{AGAIN}/{entry['name']}.md": (root / entry["path"] / "SKILL.md").read_bytes()
                  for entry in entries if entry["type"] in WHEN_WANTED})
    there = {path.relative_to(root).as_posix(): path.read_bytes() for path in (root / AGAIN).rglob("*") if path.is_file()}
    out_of_step = sorted(name for name in again.keys() | there.keys() if again.get(name) != there.get(name))
    changed += out_of_step

    if not args.check:
        if "skills/catalog.json" in changed:
            catalog_path.write_text(catalog_text, encoding="utf-8")
        if "skills/README.md" in changed:
            index_path.write_text(new_index_text, encoding="utf-8")
        if MARKETPLACE in changed:
            market_path.write_text(new_market_text, encoding="utf-8")
        for name in out_of_step:
            if name in again:
                (root / name).parent.mkdir(exist_ok=True)
                (root / name).write_bytes(again[name])
            else:
                (root / name).unlink()

    print(
        json.dumps(
            {
                "skills": [f"{e['name']} {e['version']}" for e in entries],
                "out_of_date" if args.check else "written": changed,
            }
        )
    )
    return 2 if (args.check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
