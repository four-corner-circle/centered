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
"""Look over a Centered instance for faults a program can see. Changes nothing.

    checkup.py [--copy PATH]

Run from anywhere inside the instance. Prints one JSON object:

    last_checkup   the newest commit whose message starts "checkup:", or null
    since          how many commits have touched records/ since then
    no_skill_line  how many commits since then, in the instance's own history,
                   carry no "Skill:" line. They are not faults to mend.
    wrong_skill_line  commits since then whose "Skill:" line names a version
                   the instance did not have at that commit: each with commit,
                   skill, wrote and was. They are not faults to mend.
    faults         a list, each with check, path, line (when known) and problem

The checks:

    uncommitted     a file under the instance was changed or added and never committed.
                    Where the instance is a folder inside a larger repository,
                    only files under the instance's own folder are listed.
                    "minutes" says how long ago the file was last changed, when
                    that can be told: a run with no person present leaves alone
                    what may still be being written.
    unreadable      manifest.json, settings.md, a .json or .jsonl file, or a
                    record's frontmatter does not parse, or one of them is
                    not text in UTF-8
    no-name         a record has no name, or an empty one
    bad-state       a record's state is not one of the six set words, or a
                    line of a table says a word means a state that is not one
    bad-mark        a record's urgent or important is not true or false, or
                    its next_step is not true
    two-next-steps  two tasks still to do in one project, with the same
                    owner, are both marked as the next step
    broken-link     a link to a record or a kept export that is not there
    same-name       two records in one table have the same name
    not-plain-text  a file under records/ that is not .md, .json or .jsonl
    ignored-records a rule leaves records out of git, or what Centered keeps in
                    catalogs/, outbox/, reports/ or set-aside/, so it is never
                    committed or sent, and git says nothing of it. "path" and
                    "line" say where the rule is, named from the top of the
                    instance like every other path: a file beside the
                    instance begins with "../", and one for the whole computer
                    is given by its full path. "files" lists every file it
                    keeps out. It is empty where only a new one would be.
    own-repository  a folder in the instance is a git repository of its own, so
                    git holds at most a link to it, and nothing that is in it
    off-main        commits here are where the instance is kept, on a branch of
                    their own, and its main branch does not have them: it
                    would not take them from the place that saved them.
                    "main" names the main branch, and "commits" says how
                    many. Goes by what this place last saw of the remote,
                    and asks it nothing. Not looked for where the instance is
                    a folder inside a larger repository, whose branches
                    are not the instance's.
    own-page        AGENTS-user.md, a page of standing instructions from before
                    they were kept beside the skills they are about
    frontmatter     a line at the top of one of the person's own skills holds
                    ': ' or ' #' without quotes, which YAML cannot read, so a
                    platform may not load the skill
    missing-skill   one of the person's own skills, or AGENTS-user.md, names a
                    skill that is not installed: in centered-enhances or
                    centered-overrides, or as a name in backticks ending
                    -user or -user-pref. A name ending -user is not a fault
                    while the skill named without it is installed, since
                    that one is followed in its place.
    read-only-own   files of one of the person's own skills cannot be
                    changed, and they are the person's to change.
    commands        the commands that call each skill by its name, in
                    .claude/commands/centered/ and .agents/skills/, are not
                    as manifest.json says: one is missing or out of date,
                    or one Centered wrote is left from a skill that went.
                    "files" lists them. The skill-updates script beside this
                    skill's own folder works out what they should be; where
                    it cannot be read, this is not looked at.

Whether a record says what the person actually said is not something a
program can check. The skill describes that part.

Exit codes:
  0  no faults
  1  this is not a set-up Centered instance (no .centered folder, here or
     above, with a manifest.json that lists skills beside the settings
     page of one)
  3  faults were found
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import stat
import subprocess
import sys
import time
from pathlib import Path

STATES = {"open", "started", "waiting", "paused", "done", "retired"}
PLAIN = {".md", ".json", ".jsonl"}
LINK = re.compile(r"(?<![\w/.-])(?:personhood|interests)/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)+")
# A link to a kept export holds its whole name, as it came: with its ending, and with any spaces or dots.
KEPT = re.compile(r"(?:personhood|interests)/.+\.jsonl?")
SAVED = ("records", "catalogs", "outbox", "reports", "set-aside")  # the folders only Centered writes in
NEW_PAGES = [f"{folder}/a-new-page.md" for folder in SAVED]  # not there: each stands for the next one
FIELD = re.compile(r"^([A-Za-z_][\w-]*):(.*)$")
MARKS = {"urgent": {"true", "false"}, "important": {"true", "false"}, "next_step": {"true"}}
MARK = re.compile(r"^(urgent|important|next_step):(.*)$")
# "cancelled" is the word "retired" had before: a record that still holds it has ended all the same.
ENDED = {"done", "retired", "cancelled"}


def beside(skill: str, script: str):
    """Another skill's script, from the folder of that skill beside this one."""
    name = f"centered_{script}"
    spec = importlib.util.spec_from_file_location(
        name, Path(__file__).resolve().parents[2] / skill / "scripts" / f"{script}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return module


def commands_out_of_step(copy: Path, manifest: dict) -> list[str]:
    """The files of the commands that are not as manifest.json says, as the
    skill-updates script works them out, or nothing where it cannot be read."""
    try:
        out = beside("skill-updates", "skill_sync").write_commands(copy, manifest, change=False)
    except Exception:
        return []
    return sorted(out["written"] + out["removed"])


def kept_at(copy: Path) -> str | None:
    """The remote the instance is kept at, as the script that keeps it in step
    knows it, or, where that cannot be read, origin, or the first by name."""
    try:
        return beside("plain-text-records", "sync_instance").kept_at(copy)[0]
    except Exception:
        remotes = git(copy, "remote").split()
        return "origin" if "origin" in remotes else next(iter(remotes), None)


def their_own(copy: Path) -> tuple[str, dict[Path, bool]]:
    """The name on the settings page, and each record that says it is the
    person's own, with whether it has that name: as the setup script tells
    them, which is what puts them right. Nothing where it cannot be read."""
    try:
        setup = beside("centered-setup", "setup_instance")
        page, whole = setup.their_name(copy), setup.read_settings(copy).get("full_name")
        # Where the page has only what they are called, the record may have more of their name than that.
        theirs = {path: setup.has_name(top, page) or not whole and f" {page} " in f" {setup.name_on(top)[0]} "
                  for path, top in setup.own_records(copy)}
        # A page that is not readable as text is put right first.
        return page if setup.keeping().is_text((copy / "settings.md").read_bytes()) else "", theirs
    except Exception:
        return "", {}


# The line setup writes on the settings page of every instance, and nothing else would.
PRIVACY_LINE = re.compile(rb"(?m)^privacy:[ \t]*(?:local|checked|attested)[ \t]*\r?$")


def lists_skills(held: str | bytes) -> bool:
    """Whether what a manifest.json holds is an instance's list of skills. Other
    things go by that name, a browser extension's among them, and nothing
    in a file of that name can prove whose it is. So only one that reads as
    a list of skills is taken for an instance's, and only beside the settings
    page of one: see signs."""
    try:
        found = json.loads(held)
    except ValueError:
        return False
    return isinstance(found, dict) and isinstance(found.get("skills"), list)


def signs(folder: Path) -> tuple[bool, bool]:
    """The two signs of a set-up instance at the top of a folder: a manifest.json
    that reads as a list of skills, and the privacy line that setup writes
    in settings.md. An instance has both. The list alone is something else's.
    The line alone is an instance whose manifest.json is lost or damaged."""
    def held(name: str) -> bytes:
        try:
            return (folder / name).read_bytes()
        except OSError:
            return b""
    return lists_skills(held("manifest.json")), bool(PRIVACY_LINE.search(held("settings.md")))


HIDDEN = ".centered"  # the one folder, at the top of a person's repository, that holds their instance


def places(start: Path) -> list[Path]:
    """Where an instance may be, looking from a folder: the hidden folder each
    folder on the way up holds, or that folder itself where it is one."""
    return [folder if folder.name == HIDDEN else folder / HIDDEN for folder in [start, *start.parents]]


def find_copy(start: Path) -> Path | None:
    return next((copy for copy in places(start) if all(signs(copy))), None)


def git(copy: Path, *args: str, given: str | None = None) -> str:
    done = subprocess.run(["git", *args], cwd=copy, input=given, capture_output=True, encoding="utf-8",
                          errors="replace")
    return done.stdout if done.returncode == 0 else ""


def left_out(copy: Path) -> list[dict]:
    """What is in the folder and not in git, though git does not say so, as faults: the records a rule leaves out,
    and what else Centered keeps, one fault for each rule, and each folder that is a git repository of its own, which
    git never looks into."""
    faults: list[dict] = []
    # A name that begins with a dot is an app's or this computer's, and so is a file of any other kind.
    kept_out = [name for name in git(copy, "ls-files", "--others", "--ignored", "--exclude-standard", "-z", "--",
                                     *SAVED).split("\0")
                if Path(name).suffix in PLAIN and not re.search(r"(?:^|/)\.", name)]
    said = iter(git(copy, "check-ignore", "--verbose", "--no-index", "-z", "--stdin",
                    given="\0".join([*NEW_PAGES, *kept_out])).split("\0"))
    rules: dict[tuple[str, str, str], list[str]] = {}
    for where, line, rule, name in zip(said, said, said, said):
        if not rule.startswith("!"):  # a rule that begins with "!" lets the path through
            rules.setdefault((where, line, rule), []).append(name)
    # Git names a file in the repository from its top. Here it is named from the top of the instance.
    inside, up = (git(copy, "rev-parse", word).strip() for word in ("--show-prefix", "--show-cdup"))
    for (where, line, rule), names in rules.items():
        if not os.path.isabs(where):
            where = where[len(inside):] if where.startswith(inside) else up + where
        folders = sorted({f"{name.partition('/')[0]}/" for name in names})
        faults.append({"check": "ignored-records", "path": where, "line": int(line),
                       "problem": f"this rule leaves out of git what is kept in {', '.join(folders)} ({rule}), so it "
                                  "is never committed or sent",
                       "files": sorted(set(names) & set(kept_out))})
    for name in sorted(set(git(copy, "ls-files", "--cached", "--others", "--exclude-standard", "-z").split("\0"))):
        if name and (copy / name).is_dir() and not (copy / name).is_symlink():
            faults.append({"check": "own-repository", "path": name.rstrip("/"),
                           "problem": "this folder is a git repository of its own, so nothing in it is saved or sent "
                                      "with the instance"})
    return faults


def plain(value: str) -> str:
    return value.strip().strip("\"'").strip()


def read_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    """A record's top-level fields and the raw frontmatter, or None if it does not parse."""
    if not text.startswith("---\n"):
        return None, ""
    head, found, _ = text[4:].partition("\n---")
    if not found:
        return None, ""
    fields: dict[str, str] = {}
    for line in head.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] in " \t-":
            if not fields:
                return None, head
            continue
        match = FIELD.match(line)
        if not match:
            return None, head
        fields[match.group(1)] = match.group(2).strip()
    return fields, head


def links_in(value) -> list[str]:
    if isinstance(value, str):
        return [value] if KEPT.fullmatch(value) else LINK.findall(value)
    if isinstance(value, list):
        return [link for item in value for link in links_in(item)]
    if isinstance(value, dict):
        return [link for item in value.values() for link in links_in(item)]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look over a Centered instance for faults a program can see. Changes nothing.",
        epilog="Exit codes: 0 no faults; 1 not a set-up instance; 3 faults were found.",
    )
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        looked = places(args.copy.resolve())
        found = next((each for each in map(signs, looked) if any(each)), None)
        print("This folder has a list of skills in manifest.json but no settings page of a Centered instance, so nothing "
              "was looked over. If this is the person's instance, centered-setup's restore puts the page back."
              if found == (True, False) else
              "This instance's manifest.json is lost or does not read as its list of skills, so nothing was looked "
              "over. Run centered-setup's restore, which puts it back, and then run this again." if found else
              "The manifest.json here does not read as a Centered instance's list of skills, so nothing was looked "
              "over. If this is the person's instance, that file is damaged: put back the one last committed that "
              "lists skills, and run this again."
              if any((folder / "manifest.json").is_file() for folder in looked)
              else f"No {HIDDEN} folder with a manifest.json here or above: this is not a set-up Centered instance.",
              file=sys.stderr)
        return 1

    faults: list[dict] = []

    def fault(check: str, path: Path | str, problem: str, line: int | None = None) -> None:
        entry = {"check": check, "path": str(path)}
        if line is not None:
            entry["line"] = line
        entry["problem"] = problem
        faults.append(entry)

    # Only what is under the instance's own folder is the instance's unsaved work: the
    # repository holds the person's own files beside it, and those are theirs
    # to save. Git says where the instance's folder is, and names every file from
    # the repository's top.
    prefix = git(copy, "rev-parse", "--show-prefix").strip()
    earlier = False
    for entry in git(copy, "status", "--porcelain", "-z", "--untracked-files=all", "--", ".").split("\0"):
        # Asked this way, git gives each name as it is, spaces and accents included, and after a renamed file the
        # name it had before, which is not one more file.
        if earlier or len(entry) <= 3:
            earlier = False
            continue
        earlier = bool(set(entry[:2]) & set("RC"))
        name = entry[3:].removeprefix(prefix)
        if (copy / name).is_dir() and not (copy / name).is_symlink():
            continue  # a git repository of its own, which left_out says
        fault("uncommitted", name, "changed or added, and never committed")
        if (copy / name).is_file():
            faults[-1]["minutes"] = max(0, int((time.time() - (copy / name).stat().st_mtime) // 60))

    faults += left_out(copy)

    # An instance has one line of history, on its main branch. What a place could
    # send only to a branch of its own is safe there, and every place brings
    # it in, but it is not on the main branch until a place that may send
    # there does.
    # That is so where the instance's folder is at the top of its repository. One
    # put deeper in a repository shares that repository's branches, which are
    # not the instance's history, and plain-text-records stands aside there.
    remote = kept_at(copy)
    if remote and prefix == f"{copy.name}/":
        prefix = f"refs/remotes/{remote}/"
        main = "main" if git(copy, "rev-parse", "--verify", "--quiet", prefix + "main").strip() \
            else git(copy, "symbolic-ref", "--quiet", prefix + "HEAD").strip()[len(prefix):]
        if main and git(copy, "rev-parse", "--verify", "--quiet", prefix + main).strip():
            not_sent = set(git(copy, "rev-list", "HEAD", "--not", f"--remotes={remote}").split())
            apart = [commit for commit in git(copy, "rev-list", f"{prefix}{main}..HEAD").split()
                     if commit not in not_sent]
            if apart:
                fault("off-main", ".", "what was saved here is on a branch of its own where the instance is kept, "
                      f"and its main branch, {main}, does not have it")
                faults[-1].update(main=main, commits=len(apart))

    settings = ""
    if not (copy / "settings.md").is_file():
        fault("unreadable", "settings.md", "the file is missing")
    else:
        held = (copy / "settings.md").read_bytes()
        settings = held.decode("utf-8", errors="replace")
        if settings.encode("utf-8") != held:
            fault("unreadable", "settings.md", "not readable as text")
    for name in ("manifest.json",):
        path = copy / name
        if not path.is_file():
            fault("unreadable", name, "the file is missing")
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            fault("unreadable", name, f"not valid JSON: {error}")

    if (copy / "AGENTS-user.md").is_file():
        fault("own-page", "AGENTS-user.md", "standing instructions belong beside the skills they are about")

    if (copy / "records" / "personhood" / "about-me.md").is_file():
        fault("about-me", "records/personhood/about-me.md", "facts about the person belong on their own record in people")

    their_name, theirs = their_own(copy)
    if their_name and not any(theirs.values()):
        fault("no-own-record", "records/personhood/people/", "the person gave a name and has no record of their own"
              + (" by that name" if theirs else "") + (f", but {len(theirs)} others" if len(theirs) > 1 else ""))

    records = copy / "records"
    tables: dict[Path, dict[str, list[Path]]] = {}
    links: list[tuple[Path, int | None, str]] = []
    next_steps: dict[tuple[str, str], list[Path]] = {}
    for path in sorted(records.rglob("*")) if records.is_dir() else []:
        if not path.is_file() or ".git" in path.parts:
            continue
        shown = path.relative_to(copy)
        if path.suffix not in PLAIN:
            fault("not-plain-text", shown, "records are Markdown, JSON or JSON Lines only")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            fault("unreadable", shown, "not readable as text")
            continue

        if path.suffix == ".jsonl":
            for number, line in enumerate(text.removesuffix("\n").split("\n") if text else [], start=1):
                if not line.strip():
                    fault("unreadable", shown, "an empty line in a JSON Lines file", number)
                    continue
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError as error:
                    fault("unreadable", shown, f"not valid JSON: {error.msg}", number)
                    continue
                if not isinstance(entry, dict):
                    fault("unreadable", shown, "a line that is not a JSON object", number)
                    continue
                if "state" in entry and entry["state"] not in STATES:
                    fault("bad-state", shown, f"state is {entry['state']!r}", number)
                means = entry.get("means")
                if isinstance(means, str) and means.startswith("state: ") and means[7:].strip() not in STATES:
                    fault("bad-state", shown, f"means is {means!r}", number)
                links += [(shown, number, link) for link in links_in(entry)]
        elif path.suffix == ".json":
            try:
                links += [(shown, None, link) for link in links_in(json.loads(text))]
            except json.JSONDecodeError as error:
                fault("unreadable", shown, f"not valid JSON: {error.msg}")
        elif path.name != "README.md":
            fields, head = read_frontmatter(text)
            if fields is None:
                fault("unreadable", shown, "the frontmatter does not parse")
                continue
            name = plain(fields.get("name", ""))
            if name:
                tables.setdefault(path.parent, {}).setdefault(name.lower(), []).append(shown)
            elif not (path.name == "about.md" and path.parent.parent == records / "interests") and path not in theirs:
                # The page about an interest needs no name, since its folder has it: most interest skills start
                # that page with nothing on it but which skill keeps the folder. Nor does the person's own record,
                # while the settings page has none for them. Where that page has one, no-own-record says so: the
                # name this record had before may be one they have left behind, and is not to be put back.
                fault("no-name", shown, "the record has no name")
            for number, line in enumerate(head.splitlines(), start=2):
                match = re.match(r"^\s*(?:-\s+)?state:\s*(.*)$", line)
                if match and plain(match.group(1)) not in STATES:
                    fault("bad-state", shown, f"state is {plain(match.group(1))!r}", number)
                mark = MARK.match(line)
                if mark and plain(mark.group(2)) not in MARKS[mark.group(1)]:
                    fault("bad-mark", shown, f"{mark.group(1)} is {plain(mark.group(2))!r}", number)
                links += [(shown, number, link) for link in LINK.findall(line)]
            if (path.parent == records / "interests" / "tasks" / "tasks" and fields.get("project")
                    and plain(fields.get("next_step", "")) == "true"
                    and plain(fields.get("state", "")) not in ENDED):
                owner = plain(fields.get("owner", "")).strip("[]").strip()
                project = plain(fields["project"]).strip("[]").strip()
                next_steps.setdefault((project, owner), []).append(shown)

    for shown, number, link in links:
        target = records / link
        if not (target.exists() or any(target.with_suffix(kind).is_file() for kind in PLAIN)):
            fault("broken-link", shown, f"links to {link}, which is not there", number)

    for names in tables.values():
        for paths in names.values():
            if len(paths) > 1:
                fault("same-name", paths[0], "has the same name as " + ", ".join(str(p) for p in paths[1:]))

    for paths in next_steps.values():
        if len(paths) > 1:
            fault("two-next-steps", paths[0], "is the next step in its project, and so is "
                  + ", ".join(str(p) for p in paths[1:]) + ", for the same owner")

    # Names of skills that the person's own skills and standing instructions use.
    try:
        listed = json.loads((copy / "manifest.json").read_text(encoding="utf-8")).get("skills", [])
    except (OSError, ValueError, AttributeError):
        listed = []
    listed = [e for e in listed if isinstance(e, dict) and isinstance(e.get("name"), str)]
    here = {e["name"] for e in listed} | {p.parent.name for p in (copy / "skills").glob("*/SKILL.md")}

    def there(name: str) -> bool:
        return name in here or (name.endswith("-user") and name[:-5] in here)

    pages = [copy / "skills" / e["name"] / "SKILL.md" for e in listed if e.get("type") == "user"]
    try:
        files = commands_out_of_step(copy, json.loads((copy / "manifest.json").read_text(encoding="utf-8")))
    except (OSError, ValueError):
        files = []
    if files:
        fault("commands", ".claude/commands/centered", "the commands that call each skill by its name are not as "
              "manifest.json says")
        faults[-1]["files"] = files
    for entry in listed:
        folder = copy / "skills" / entry["name"]
        if entry.get("type") == "user" and folder.is_dir() and any(
                path.is_file() and not path.is_symlink() and not path.stat().st_mode & stat.S_IWUSR
                for path in folder.rglob("*")):
            fault("read-only-own", folder.relative_to(copy), "its files cannot be changed, and it is the person's own")
    for page in [*pages, copy / "AGENTS-user.md"]:
        try:
            text = page.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        top = text.partition("\n---\n")[0] if text.startswith("---\n") else ""
        for number, line in enumerate(top.splitlines()[1:], 2):
            key, colon, value = line.partition(":")
            value = value.strip()
            if colon and line[:1] not in " \t" and value[:1] not in ("\"", "'") and (": " in value or " #" in value):
                fault("frontmatter", page.relative_to(copy), f"the {key.strip()} holds ': ' or ' #' unquoted, "
                      "so an assistant that reads the top as YAML cannot read it", number)
        named = set(" ".join(re.findall(r"(?m)^[ \t]+centered-(?:enhances|overrides):[ \t]*(.*)$", top)).split())
        named |= set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)*-user(?:-pref)?)`", text))
        for name in sorted(named):
            if not there(name):
                fault("missing-skill", page.relative_to(copy), f"names the skill {name}, which is not installed")

    last = git(copy, "log", "-1", "--format=%h", "--grep=^checkup:").strip() or None
    span = [f"{last}..HEAD"] if last else []
    since = len(git(copy, "log", "--format=%h", *span, "--", "records").split())

    # The instance's own history starts at the oldest commit that added a manifest.json that lists skills: a
    # repository may have held something else with a file of that name before.
    added = git(copy, "-c", "log.showRoot=true", "log", "--diff-filter=A", "--format=%H", "--", "manifest.json").split()
    while added and not lists_skills(git(copy, "show", f"{added[-1]}:./manifest.json")):
        added.pop()
    own: set[str] = set()
    if added:
        has_parent = len(git(copy, "rev-list", "--parents", "-n", "1", added[-1]).split()) > 1
        own = set(git(copy, "rev-list", f"{added[-1]}^..HEAD" if has_parent else f"{added[-1]}..HEAD").split())
    # Only the commits that changed something in the instance: the repository holds the person's own files
    # too, and a commit of those is theirs, with no skill to name.
    log = git(copy, "log", "--full-history", "--format=%H%x1f%B%x1e", *(span or ["HEAD"]), "--", ".")
    unsigned, wrong, seen = 0, [], {}

    def versions_at(ref: str) -> dict:
        """Each installed skill's version as manifest.json had it at a commit."""
        blob = git(copy, "rev-parse", "--verify", "--quiet", f"{ref}:./manifest.json").strip()
        if blob not in seen:
            try:
                listed = json.loads(git(copy, "cat-file", "-p", blob)).get("skills", []) if blob else []
                seen[blob] = {str(e.get("name")): str(e.get("version")) for e in listed if isinstance(e, dict)}
            except (ValueError, AttributeError):
                seen[blob] = {}
        return seen[blob]

    for entry in log.split("\x1e"):
        commit, _, body = entry.strip("\n").partition("\x1f")
        if commit not in own:
            continue
        named = re.findall(r"^Skill: (\S+) (\S+)[ \t]*$", body, re.MULTILINE)
        if not re.search(r"^Skill: ", body, re.MULTILINE):
            unsigned += 1
        for skill, wrote in named:
            # A commit that updates a skill may name it as it was before or after.
            had = {v.get(skill) for v in (versions_at(commit), versions_at(commit + "^")) if v.get(skill)}
            if had and wrote not in had:
                wrong.append({"commit": commit[:7], "skill": skill, "wrote": wrote,
                              "was": versions_at(commit).get(skill) or sorted(had)[0]})

    print(json.dumps({"copy": str(copy), "last_checkup": last, "since": since, "no_skill_line": unsigned,
                      "wrong_skill_line": wrong, "faults": faults}, indent=2, ensure_ascii=False))
    return 3 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
