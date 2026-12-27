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
"""Keep a personal Centered instance's list of skills, and the person's own skills, in step with the plugin.

Run by its path, from anywhere inside a set-up personal instance.

    skill_sync.py list             the skills on the list, and published ones that are not
    skill_sync.py check            what would change; changes nothing
    skill_sync.py update [NAME..]  note what the plugin carries now, and keep the
                                   person's own copies of published skills in step
    skill_sync.py add NAME         put a published skill on the list
    skill_sync.py remove NAME      take an interest or shared skill off the list
    skill_sync.py copy NAME        make NAME-user, a copy of a published skill that
                                   the person can change
    skill_sync.py drop NAME        remove such a copy; the published skill is used again.
                                   Also puts away any other skill of the person's own,
                                   a preference (NAME-user-pref) included, and a folder
                                   manifest.json does not list, such as one under a
                                   published skill's name
    skill_sync.py own              list the person's own skills against Centered, for
                                   the checkup: what each is to which published skill,
                                   its offer and whether Centered has moved on since
    skill_sync.py moved NAME VERSION
                                   the one-time move that version of a skill asks for
                                   is made: it is no longer waiting, and never
                                   asked for again
    skill_sync.py moved OFFER|NAME the same for the move of an offer that was taken in
    skill_sync.py reminded         the person was told what "remind" was printed for:
                                   it is not printed again for a good while
    skill_sync.py offer NAME [--why TEXT]
                                   write what such a copy changes to reports/drafts/
    skill_sync.py commands         write the commands that call each skill by its
                                   name again, from the list in manifest.json
    skill_sync.py update --clone   Centered is a clone of its repository here, in
                                   the plugin's place: note that once, so that the
                                   core and method skills have commands too. Also
                                   with "commands". --no-clone takes it back

A plugin carries Centered's skills, manifest.json names it, and the instance
holds only the person's own skills. The plugin's own catalog, in the skills
folder this script is in, is Centered's list of skills, and the app that
installed the plugin brings its updates: this script fetches no published
skill and writes none into the instance, and leaves the plugin exactly as it is.
"update" notes in manifest.json what the plugin carries now: each published
skill's version and fingerprint, a core or method skill it has newly published
("added"; an interest or shared skill joins the list only by "add", when it is
wanted, or when it is published under the name a skill of the person's own was
offered as, so that theirs is put away or kept in step with it), one it no
longer carries ("withdrawn", taken off the list), and the plugin's version
when it gives one ("plugin_updated"). Nothing is fetched for that. Where only
a skill's tests have changed, its version is the same and it is not listed: its
fingerprint is written down with the next change to the list. "remove" and
"add" change only the list. A skill the person had removed stays off it: "remove" notes its name
under "removed" in manifest.json, and it stays away until "add" brings it
back. A published skill whose name a folder under skills/ in the instance already
has, most often a skill of the person's own, is not put on the list: that
folder is left exactly as it is, and the skill is listed under "refused".
Some apps leave the SKILL.md of an interest or shared skill out of the plugin
they install; the plugin carries the same page in when-wanted/ for them, and
"add" says under "read" which of the two is there. Where neither is, it
refuses, and says so in one line.

An instance may be used from several apps, each with a plugin of its own, and one
of them may be behind. Where the list has a later version of some skill than the
plugin here carries, and an earlier version of none, the plugin here is the one
behind: "update" then changes nothing at all, and lists those skills under
"older_here". Otherwise each app would undo what the other had noted.
An app may also never bring an update. "update" notes in manifest.json the day
on which what the plugin carries last changed. When that is REMIND_AFTER days
ago, or the plugin here is behind, "update" prints "remind", so that the person
can be told, unless "reminded" was run in the last REMIND_AGAIN days.

A manifest.json that names no plugin is from an instance that held Centered's
skills itself, which is no longer kept current: every action refuses it, and
changes nothing.

A person who wants a published skill itself to work differently gets a copy
of it that is theirs. "copy tasks" makes skills/tasks-user: the same files,
named NAME-user, marked as a user skill that is used in place of the
original, and writable. manifest.json notes what it is a copy of, and the
version and fingerprint of the published skill it was last in step with. Its
version is never raised by hand: it says which published version the copy is
in step with. Five core skills keep an instance private and in step, and are only
ever used as published; "copy" refuses them.

A skill of the person's own that was written apart from the published skill
it is used in place of, or that had the same name before one was published,
is not a copy. manifest.json notes "apart_from", and "update" leaves it
exactly as it is.

"update" keeps every such copy in step, after the published skills:

  - If the copy and the published skill now say the same thing, the copy is
    removed and listed under "copies_dropped": the change it held has been
    published, or it never held one.
  - If the published skill has moved on, what changed in it is folded into
    the copy, which is listed under "copies_in_step". Where the person and
    Centered changed the same lines, the person's lines are kept, and the
    copy is listed under "copies_clashed" with the files concerned.
  - If the published skill as it was when the copy was last in step cannot
    be found, the copy is left as it is and listed under "copies_left". It
    is looked for in the instance's history, then in the plugin's, then in
    the history of four-corner-circle/centered, which is fetched for it. A "sources" line
    in settings.md names another place in its stead, and is there for
    testing: "owner/name" on GitHub, or a path to a local checkout (a
    relative path starts at the top of the instance).

"offer" writes every difference between the published skill and the copy,
put back under the published name, to reports/drafts/skill-change-NAME.md.
For a skill of the person's own that is not a copy of a published one, it
writes the whole skill, under its name without "-user" and with the kind
given by --type (interest unless said), to reports/drafts/new-skill-NAME.md.
It is written in the shape a newly published skill has: at version 0.1.0,
with the license line every published skill carries and the license notice
at the top of each script, added where they are missing.
Several skills of the person's own are offered together by naming them all:
one draft, reports/drafts/new-skills-FIRST.md, holds every file of each,
the one the others add to first. In what is written, each name in the set
loses its "-user", in every file and in centered-enhances, and a copy of a
published skill is named as the published skill. A copy of a published
skill may be in the set too, beside at least one new skill: it is written as
what it changes, against the version it was made from. A skill that names another
of the person's own not offered with it is refused. Each skill has its own
offer id, so Centered can take in one and not another.
A preference (NAME-user-pref) is the person's own way and is never offered.
Only what Centered has not addressed is offered. Before writing, "offer"
looks at the plugin's catalog and refuses a
skill whose offer Centered has taken in, one offered before and unchanged
since (unless --again), a copy kept in step with an older version than
Centered now has (run update first). A skill of the person's own that is
not a copy, under the name of one Centered publishes, is offered as a
change to Centered's as it is now.
When "update" puts away a skill of the person's own because Centered took
its offer in, the records it made may need a one-time move into the shape
Centered published, and the person's other skills may name it. If the
published skill holds references/moves/ID.md (ID is the first 12 characters
of the offer id), or the skill was published under another name, the move
is noted under "moves" in manifest.json, with the commit that made the offer.
A version of a published skill may ask for a one-time move as well, in every
instance already in use: the skill then holds references/moves/VERSION.md.
When "update" notes a newer version of a skill, it notes the move of each
version after the one the instance had, so that an instance that comes back
after many updates misses none in between. So does "add" for a skill that was
on the list before: the history of manifest.json has the version it had then.
"check", "update", "own" and "add" print each move until "moved" is run for
it, in the order to make them: those for an offer first, then the others from
the one published first, by the day its page gives. One that was made is noted
under "moved" in manifest.json, and never asked for again. A move is kept and not
printed while its skill is off the list, and while the plugin here is older
than the one that brought it. The script does not make a move.
Each file is what Centered's repository turns into a pull request once
the outbox skill has posted it. One too long to post (LONGEST characters)
is refused. Nothing is sent by this script.

A person, or the assistant, can call a skill by its name. Each action that
changes the list in manifest.json then writes the commands for that again,
and "commands" does only that. In Claude Code,
.claude/commands/centered/NAME.md is the command /centered:NAME; most other
apps read .agents/skills/NAME/SKILL.md as a skill called NAME. Each says only
which skill to read and follow, and says at its top that Centered wrote it.
The app offers the plugin's own core and method skills by name, so
only the interest and shared skills on the list have one, and the person's
own skills. No app does that for a clone of Centered's repository, and
nothing on disk tells a clone from a plugin: with --clone the script is told,
and manifest.json notes it as "clone" under "plugin". From then on every
published skill on the list has a command, wherever the instance is used from,
so that two places never undo what the other wrote. Where an app offers a
skill by the same name, both lead to the same skill. A skill of the person's own used in a published skill's place
answers to that skill's name, where that one has a command. A preference has
none, and nor has a skill of the person's own meant for the place of one of
the five that are only ever used as published. A file at one of those paths
that Centered did not write is never changed or removed. Nor is the command
of a skill whose page cannot be found, as where the plugin as it is
installed has it in neither place: it stays as it was last written,
and one is written only where there is none. What was written
and removed, and any such file in the way ("left"), is listed under
"commands"; "check" lists under "commands_out_of_step" what "update" would
change.

Two pages go with the commands, at the top of the repository, beside the
instance's folder. Both are written from centered-setup's assets. AGENTS.md
leads an assistant that was handed nothing as the conversation began to
Centered, whatever app it is in. It says in its last line that Centered
wrote it, and is written again when Centered carries another. An AGENTS.md
there that does not say so is the person's own: it is left as it is, and
listed under "left". README.md is the page the person sees first, and says
how to use what is here. It is written once, where the repository has never
had a page of that name, and is theirs from then on: never written again,
whether they change it or remove it. Where only a part of the repository's
history is here, as in a clone made without all of it, that cannot be told,
and it is not written.

The script changes only manifest.json, the person's own skills under
skills/, reports/drafts/, the commands and those two pages. It never touches records/, and the
only user skills it changes or removes are the copies described above. It
makes no commits. "check" changes nothing at all.

One JSON object is printed to standard output. Messages go to standard error.

Exit codes:
  0  done
  1  this is not a set-up personal instance: there is no .centered folder
     with a manifest.json, here or above, or the manifest.json names no
     plugin
  2  bad usage
  3  the plugin's catalog could not be read
  5  add, remove, copy, drop, offer: the skill was refused (see "refused" in
     the output); nothing was changed
  6  add: the plugin carries no skill with this name
"""

from __future__ import annotations

import argparse
import datetime
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_SOURCES = ["four-corner-circle/centered"]
REMIND_AFTER = 70  # days without any change in what the plugin carries
REMIND_AGAIN = 84  # days before the person is told once more that updates do not come
PUBLISHED_TYPES = {"core", "method", "interest", "shared"}
# The kinds of the plugin's skills that the app does not list, and that join
# the person's list only when they are wanted ("add").
WHEN_WANTED = {"interest", "shared"}
# The core skills that keep an instance private and in step. They are only ever used
# as published: no copy of the person's own stands in for one.
KEPT_AS_PUBLISHED = ("centered-setup", "outbox", "plain-text-records", "privacy-guard", "skill-updates")
# What is added to a published skill's name to name the person's copy of it.
COPY_ENDING = "-user"
# A skill's name, as docs/skills.md gives it: never a path.
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
# A version, as the page of the one-time move it asks for is named; and the day at the top of that page.
VERSION = re.compile(r"\d+\.\d+\.\d+")
PUBLISHED = re.compile(r"\A---\npublished: (\d{4}-\d{2}-\d{2})\n")
# The folder this skill sits in, beside every other published skill: the
# plugin's. The instance holds none of them.
SKILLS = Path(__file__).resolve().parents[2]
# The pages of the interest and shared skills once more, beside the plugin's skills folder: some apps leave the
# SKILL.md of a skill the plugin does not list out of the plugin they install, and keep every other file.
AGAIN = "when-wanted"


def say(message: str) -> None:
    print(message, file=sys.stderr)


HIDDEN = ".centered"  # the one folder, at the top of a person's repository, that holds their instance


def find_copy(start: Path) -> Path | None:
    """The instance a folder is in or holds: looked for from inside the instance's
    own folder, and from the folders above it."""
    for folder in [start, *start.parents]:
        copy = folder if folder.name == HIDDEN else folder / HIDDEN
        if (copy / "manifest.json").is_file():
            return copy
    return None


def read_json(path: Path, default):
    if not path.is_file():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def skill_files(skill_dir: Path) -> list[Path]:
    """A skill's files: tracked by git, or new and not ignored."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "-co", "--exclude-standard", "-z", "."],
            cwd=skill_dir,
            check=True,
            capture_output=True,
        ).stdout.decode("utf-8")
        files = [skill_dir / p for p in out.split("\0") if p]
    except (OSError, subprocess.CalledProcessError):
        files = [
            p
            for p in skill_dir.rglob("*")
            if "__pycache__" not in p.parts and p.suffix != ".pyc"
        ]
    return sorted(p for p in files if p.is_file())


def contents(skill_dir: Path) -> dict[str, bytes]:
    """A skill's files, by path inside the skill."""
    return {p.relative_to(skill_dir).as_posix(): p.read_bytes() for p in skill_files(skill_dir)}


def without_tests(files: dict[str, bytes]) -> dict[str, bytes]:
    """A skill's files without its tests and their sample data, which are
    written where a skill is published and never sent from an instance."""
    return {path: data for path, data in files.items() if not path.startswith("evals/")}


def fingerprint(files: dict[str, bytes]) -> str:
    """Fingerprint a skill's files, as defined in docs/catalog-and-manifest.md."""
    lines = [f"{hashlib.sha256(files[path]).hexdigest()}  {path}\n" for path in sorted(files)]
    return "sha256:" + hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


def digest(skill_dir: Path) -> str:
    return fingerprint(contents(skill_dir))


def published_before(copy: Path, name: str, wanted: str) -> dict[str, bytes] | None:
    """The files of a skill as they were published, found in the instance's own history,
    or in that of any other folder git keeps one for, such as a plugin's."""

    def git(*args: str) -> bytes | None:
        done = subprocess.run(["git", *args], cwd=copy, capture_output=True)
        return done.stdout if done.returncode == 0 else None

    folder = f"skills/{name}"
    commits = git("log", "--format=%H", "-n", "200", "--", folder)
    for commit in (commits or b"").decode().split():
        listed = git("ls-tree", "-r", "-z", "--name-only", commit, "--", folder)
        files: dict[str, bytes] = {}
        for path in (listed or b"").decode("utf-8").split("\0"):
            blob = git("show", f"{commit}:./{path}") if path else None  # as listed: from this folder
            if blob is not None:
                files[path[len(folder) + 1 :]] = blob
        if files and fingerprint(files) == wanted:
            return files
    return None


def differences(published: dict[str, bytes], changed: dict[str, bytes]) -> list[str]:
    """What differs between two sets of files, as Markdown with a diff for each file."""
    parts = []
    for path in sorted(set(published) | set(changed)):
        before, after = published.get(path), changed.get(path)
        if before == after:
            continue
        if before is None:
            parts.append(f"## `{path}` was added\n")
        elif after is None:
            parts.append(f"## `{path}` was removed\n")
        else:
            parts.append(f"## `{path}` was changed\n")
        try:
            old = (before or b"").decode("utf-8").splitlines()
            new = (after or b"").decode("utf-8").splitlines()
        except UnicodeDecodeError:
            parts.append("This file is not text, so the change cannot be shown here.\n")
            continue
        lines = list(difflib.unified_diff(old, new, f"published/{path}", f"changed/{path}", lineterm=""))
        longest = max((len(run) for line in lines for run in re.findall("`+", line)), default=0)
        fence = "`" * max(4, longest + 1)
        parts.append("\n".join([fence + "diff", *lines, fence]) + "\n")
    return parts


def copy_frontmatter(text: str, name: str, kind: str | None) -> str:
    """The top of a SKILL.md, renamed for the person's copy (kind is None) or put
    back as published with its kind."""
    own = name + COPY_ENDING
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return text
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        return text
    top: list[str] = []
    for line in lines[1:end]:
        key = line.strip().partition(":")[0]
        value = line.strip().partition(":")[2].strip()
        indent = line[: len(line) - len(line.lstrip())]
        if kind is None:
            if not indent and key == "name" and value == name:
                line = f"name: {own}"
            elif indent and key == "centered-type":
                top.append(f"{indent}centered-type: user")
                line = f"{indent}centered-overrides: {name}"
        else:
            if not indent and key == "name" and value == own:
                line = f"name: {name}"
            elif indent and key == "centered-type":
                line = f"{indent}centered-type: {kind}"
            elif indent and key == "centered-overrides" and value == name:
                continue
        if not indent and value and value[0] not in "\"'" and (": " in value or " #" in value):
            line = f"{key}: {json.dumps(value, ensure_ascii=False)}"  # plain YAML cannot hold these
        top.append(line)
    return "\n".join([lines[0], *top, *lines[end:]])


def renamed(files: dict[str, bytes], name: str, kind: str | None) -> dict[str, bytes]:
    """A skill's files under the other of its two names: as the person's copy
    (kind is None), or as published with its kind. One undoes the other."""
    own = name + COPY_ENDING
    old, new = (name, own) if kind is None else (own, name)
    result: dict[str, bytes] = {}
    for path, data in files.items():
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            result[path] = data
            continue
        text = text.replace(f"skills/{old}/", f"skills/{new}/")
        text = re.sub(rf"\bSkill: {re.escape(old)}(?= \d)", f"Skill: {new}", text)
        if path == "SKILL.md":
            text = copy_frontmatter(text, name, kind)
        result[path] = text.encode("utf-8")
    return result


def as_copy(files: dict[str, bytes], name: str) -> dict[str, bytes]:
    return renamed(files, name, None)


def with_version(files: dict[str, bytes], version: str) -> dict[str, bytes]:
    """These files with the version at the top of SKILL.md set to this one. A
    copy's version says which published version it is in step with, so one
    raised by hand is put back before the copy is compared."""
    try:
        text = files["SKILL.md"].decode("utf-8")
    except (KeyError, UnicodeDecodeError):
        return files
    fresh = re.sub(r'(?m)^([ \t]+version:[ \t]*).*$', lambda found: f'{found.group(1)}"{version}"', text, count=1)
    return {**files, "SKILL.md": fresh.encode("utf-8")}


LICENSE_LINE = ("license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. "
                "See LICENSE.md in four-corner-circle/centered.")
SCRIPT_NOTICE = """# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""
FIRST_VERSION = "0.1.0"


def as_first_published(files: dict[str, bytes], name: str) -> dict[str, bytes]:
    """A person's own skill in the shape a newly published one has: the first
    version, the license line every published skill carries, and the license
    notice at the top of each script. Offering a skill is agreeing to those
    licenses, so the lines say nothing new."""
    result: dict[str, bytes] = {}
    for path, data in files.items():
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            result[path] = data
            continue
        if path.endswith(".md"):
            text = re.sub(rf"\bSkill: {re.escape(name)} \d+\.\d+\.\d+", f"Skill: {name} {FIRST_VERSION}", text)
        if path == "SKILL.md":
            head, mark, rest = text.partition("\n---\n")
            if text.startswith("---\n") and mark:
                head = re.sub(r'(?m)^([ \t]+version:[ \t]*).*$', rf'\g<1>"{FIRST_VERSION}"', head, count=1)
                if not re.search(r"(?m)^license:", head):
                    head = re.sub(r"(?m)^(description:.*)$", lambda found: found.group(1) + "\n" + LICENSE_LINE,
                                  head, count=1)
                text = head + mark + rest
        elif path.endswith(".py") and "Mozilla Public" not in text and "SPDX-License-Identifier" not in text:
            first, _, rest = text.partition("\n")
            text = first + "\n" + SCRIPT_NOTICE + rest if first.startswith("#!") else SCRIPT_NOTICE + text
        result[path] = text.encode("utf-8")
    return result


def merge_text(own: bytes, base: bytes, published: bytes) -> tuple[bytes, bool]:
    """One file changed in both places. Returns it joined, and whether the same
    lines were changed in both, in which case the copy's own lines are kept."""
    with tempfile.TemporaryDirectory(prefix="centered-fold-") as folder:
        paths = []
        for label, data in (("copy", own), ("before", base), ("published", published)):
            (Path(folder) / label).write_bytes(data)
            paths.append(str(Path(folder) / label))
        joined = subprocess.run(["git", "merge-file", "-p", *paths], capture_output=True)
        if joined.returncode == 0:
            return joined.stdout, False
        kept = subprocess.run(["git", "merge-file", "-p", "--ours", *paths], capture_output=True)
        return (kept.stdout if kept.returncode == 0 else own), True


def fold(own: dict[str, bytes], base: dict[str, bytes],
         published: dict[str, bytes]) -> tuple[dict[str, bytes], list[str]]:
    """What a copy holds once the changes published since `base` are folded into
    it, and the files in which both changed the same thing."""
    result: dict[str, bytes] = {}
    clashed: list[str] = []
    for path in sorted(set(own) | set(base) | set(published)):
        mine, before, theirs = own.get(path), base.get(path), published.get(path)
        if mine == theirs or theirs == before:
            keep = mine  # nothing new was published here, or it says the same
        elif mine == before:
            keep = theirs  # only the published file changed
        elif mine is None or before is None or theirs is None:
            keep = mine  # one removed or added what the other changed
            clashed.append(path)
        else:
            keep, clash = merge_text(mine, before, theirs)
            if clash:
                clashed.append(path)
        if keep is not None:
            result[path] = keep
    return result, clashed


def write_files(folder: Path, files: dict[str, bytes]) -> None:
    """Replace a folder with these files, left writable."""
    staged = folder.with_name(folder.name + ".incoming")
    clear(staged)
    for path, data in files.items():
        destination = staged / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
    clear(folder)
    staged.rename(folder)


LONGEST = 60000  # an issue's text may be 65,536 characters


def offer_id(parts: list[str]) -> str:
    """A name for one offer, made from what it holds and nothing else. Centered
    lists the ids of the offers it has taken in; an instance that finds its own
    there knows its change is part of the published skill, reworded or not."""
    return "sha256:" + hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()


def enhances_in(files: dict[str, bytes]) -> list[str]:
    """The skills a skill's SKILL.md says it adds to."""
    head = files.get("SKILL.md", b"").decode("utf-8", "replace").partition("\n---\n")[0]
    return " ".join(re.findall(r"(?m)^[ \t]+centered-enhances:[ \t]*(.*)$", head)).replace('"', "").split()


def offer_set(copy: Path, installed: dict, owns: list[str], kind: str, why: str,
              changes: dict[str, tuple[str, str, dict[str, bytes]]] | None = None,
              ) -> tuple[tuple[Path, list[tuple[str, str, str]]] | None, dict | None]:
    """Write one or more skills of the person's own as they would first be
    published, to one draft. Each takes the name without -user, and so does
    every mention of it in the others. A copy of a published skill that is
    mentioned is named as the published skill. Returns the draft and, for each
    skill, its own name, the name it is offered under and the id of its offer;
    or why it cannot be written.

    changes holds the person's copies of published skills offered in the same
    package: for each, the published skill's name, the version it was made
    against and its files then. A copy is written as what it changes."""
    changes = changes or {}
    plain = {own: (changes[own][0] if own in changes else own[: -len(COPY_ENDING)]) for own in owns}
    for own, name in plain.items():
        if name in installed and own not in changes:
            return None, {own: f"there is already a published skill called {name}"}
    swap = dict(plain)
    for other, entry in installed.items():
        if isinstance(entry.get("copy_of"), dict) and other not in swap:
            swap[other] = str(entry["copy_of"].get("name"))
    others = [n for n, e in installed.items() if e.get("type") == "user" and n not in swap]

    def whole_word(word: str) -> re.Pattern:
        return re.compile(r"(?<![\w-])" + re.escape(word) + r"(?![\w-])")

    files: dict[str, dict[str, bytes]] = {}
    for own, name in plain.items():
        mine = renamed(without_tests(contents(copy / "skills" / own)), name,
                       installed.get(name, {}).get("type", kind) if own in changes else kind)
        for path, data in list(mine.items()):
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                continue
            for other in others:
                if whole_word(other).search(text):
                    return None, {own: f"it names {other}, a skill of the person's own that is not offered with it: "
                                       "offer them together, or take the name out"}
            for old in sorted(swap, key=len, reverse=True):
                text = whole_word(old).sub(swap[old], text)
            mine[path] = text.encode("utf-8")
        files[own] = mine if own in changes else as_first_published(mine, name)

    # The one that others add to comes before them.
    order: list[str] = []
    visiting: set[str] = set()

    def place(own: str) -> bool:
        if own in order:
            return True
        if own in visiting:
            return False
        visiting.add(own)
        for name in enhances_in(files[own]):
            first = next((o for o, n in plain.items() if n == name), None)
            if first and not place(first):
                return False
        visiting.discard(own)
        order.append(own)
        return True

    for own in owns:
        if not place(own):
            return None, {own: "the skills add to each other in a loop, so none would come first"}

    members, parts = [], []
    for own in order:
        before = without_tests(changes[own][2]) if own in changes else {}
        if len(order) == 1:
            mine = differences(before, files[own])
        else:
            mine = differences({f"{plain[own]}/{path}": data for path, data in before.items()},
                               {f"{plain[own]}/{path}": data for path, data in files[own].items()})
        if not mine:
            return None, {own: "it holds no change to offer"}
        members.append((own, plain[own], offer_id(mine)))
        parts += mine
    first = plain[order[0]]
    if len(order) == 1:
        text = offered_skill(first, kind, why, parts)
        target = copy / "reports" / "drafts" / f"new-skill-{first}.md"
    else:
        against = {plain[own]: changes[own][1] for own in order if own in changes}
        text = offered_set([(n, offer) for _, n, offer in members], kind, why, parts, against)
        target = copy / "reports" / "drafts" / f"new-skills-{first}.md"
    if len(text) > LONGEST:
        return None, {order[0]: f"it is too long to send this way yet ({len(text)} characters; {LONGEST} is the most)"}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return (target, members), None


def not_yet_addressed(copy: Path, installed: dict, available: dict, names: list[str], again: bool = False) -> dict:
    """Before an offer is written: refuse what Centered has already addressed, or may
    have. Returns {"refused": {name: reason}}; or {"as_change": {own: entry}} for a
    skill of the person's own, not a copy, under the name of one Centered
    publishes, which is offered as a change to Centered's as it is now; or {}."""
    refused: dict[str, str] = {}
    as_change: dict[str, dict] = {}
    for given in names:
        own = given if given.endswith(COPY_ENDING) else given + COPY_ENDING
        mine = installed.get(own)
        if mine is None:
            continue
        base = mine.get("copy_of") if isinstance(mine.get("copy_of"), dict) else None
        plain = base["name"] if base else own[: -len(COPY_ENDING)]
        latest = available.get(plain)
        mark = mine.get("offered") if isinstance(mine.get("offered"), dict) else None
        if mark and latest and mark.get("id") in latest.get("taken_in", []):
            refused[own] = (f"Centered has taken in what was offered from {own}; "
                            "run update, which puts it away if nothing has changed since")
        elif mark and not again and mark.get("digest") == digest(copy / "skills" / own):
            refused[own] = ("it was offered as it is now, and Centered has not taken it in; the draft under "
                            "reports/drafts/ or what outbox sent still stands. To write it again, add --again")
        elif base and latest and version_key(latest["version"]) > version_key(base.get("version", "0")):
            refused[own] = (f"Centered has {plain} {latest['version']} now, and {own} is kept in step with "
                            f"{base.get('version')}; run update first, so only what Centered has not addressed is offered")
        elif not base and latest and len(names) > 1:
            refused[own] = (f"Centered already has a skill called {plain}, so {own} is offered as a change "
                            "to it: offer it on its own")
        elif not base and latest:
            as_change[own] = latest
    return {"refused": refused} if refused else {"as_change": as_change} if as_change else {}


def move_page(name: str, offer: str) -> str:
    """Where a published skill keeps the one-time move for an offer it took in."""
    return f"skills/{name}/references/moves/{offer.split(':')[-1][:12]}.md"


def offered_at(copy: Path, offer: str) -> str | None:
    """The commit in which the instance offered it: the first to write the offer id into
    manifest.json. The skill as offered is the skill's folder in that commit."""
    done = subprocess.run(["git", "log", "--reverse", "--format=%H", "-S", offer, "--", "manifest.json"],
                          cwd=copy, capture_output=True, text=True)
    found = done.stdout.split() if done.returncode == 0 else []
    return found[0] if found else None


def note_move(copy: Path, manifest: dict, own: str, name: str, offer: str, top: Path | None = None) -> None:
    """An offer was taken in and the person's own skill is put away: note the one-time
    move their records and their other skills may need, if there is one. `top` is
    where the published skills' folder is: the instance, or the plugin that carries them."""
    page = move_page(name, offer)
    has_page = ((top or copy) / page).is_file()
    if not has_page and own.removesuffix(COPY_ENDING) == name:
        return  # same name and nothing to move: AGENTS.md already reads NAME-user as NAME
    moves = [m for m in manifest.get("moves", []) if isinstance(m, dict) and m.get("offer") != offer]
    moves.append({"offer": offer, "skill": name, "from": own, "read": page if has_page else None,
                  "offered_at": offered_at(copy, offer)})
    manifest["moves"] = moves


def version_page(name: str, version: str) -> Path:
    """Where a published skill keeps the one-time move that one of its versions asks for."""
    return SKILLS / name / "references" / "moves" / f"{version}.md"


def asked_since(name: str, since: str | None, now: str) -> list[dict]:
    """The one-time moves a published skill asks for: one for each version that has a
    page for it, after `since` (from the first, where that is not known) up to `now`."""
    return [{"skill": name, "version": page.stem, "read": page.relative_to(SKILLS.parent).as_posix()}
            for page in version_page(name, now).parent.glob("*.md")
            if VERSION.fullmatch(page.stem) and version_key(page.stem) <= version_key(now)
            and (since is None or version_key(page.stem) > version_key(since))]


def to_make(manifest: dict, installed: dict) -> list[dict]:
    """The one-time moves that can be made here, in the order to make them: those for an
    offer that was taken in, then those that versions ask for, from the one published first."""
    offers, asked = [], []
    for move in manifest.get("moves", []):
        if not isinstance(move, dict):
            continue
        if not move.get("version"):
            offers.append(move)
        elif move["skill"] in installed and version_page(move["skill"], move["version"]).is_file():
            day = PUBLISHED.match(version_page(move["skill"], move["version"]).read_text(encoding="utf-8"))
            asked.append((day.group(1) if day else "", move["skill"], version_key(move["version"]), move))
    return offers + [move for *_, move in sorted(asked, key=lambda found: found[:3])]


def listed_before(copy: Path, name: str) -> str | None:
    """The version of a published skill that is off the list now, as manifest.json last
    gave it in the instance's own history."""
    def git(*args: str) -> str:
        done = subprocess.run(["git", *args], cwd=copy, capture_output=True, text=True)
        return done.stdout if done.returncode == 0 else ""
    for commit in git("log", "--format=%H", "-S", f'"name": "{name}"', "--", "manifest.json").split():
        for at in (commit, f"{commit}^"):  # it is gone in the commit that took it off, and still there before
            try:
                for entry in json.loads(git("show", f"{at}:./manifest.json"))["skills"]:
                    if entry["name"] == name and entry["type"] in PUBLISHED_TYPES:
                        return entry["version"]
            except (ValueError, KeyError, TypeError):
                continue  # there was no list at that point, or it cannot be read
    return None


def news(copy: Path, settings: dict) -> str:
    """How much to say about updates: "open" once the person has offered a change
    or a skill to Centered, "quiet" before that. update_news in settings.md wins."""
    said = settings.get("update_news", "").strip()
    if said in {"open", "quiet"}:
        return said
    done = subprocess.run(["git", "log", "-1", "--format=%H", "--", "reports/drafts"], cwd=copy,
                          capture_output=True, text=True)
    return "open" if done.returncode == 0 and done.stdout.strip() else "quiet"


def today_there(settings: dict) -> datetime.date:
    """Today where the person is, by the time zone on their settings page."""
    try:
        import zoneinfo
        return datetime.datetime.now(zoneinfo.ZoneInfo(settings["time_zone"])).date()
    except (ImportError, KeyError, ValueError, OSError):
        return datetime.date.today()  # no time zone kept


def days_since(day: object, today: datetime.date) -> int | None:
    """How many days ago a day kept in manifest.json was, or None where there is none."""
    try:
        return (today - datetime.date.fromisoformat(str(day))).days
    except ValueError:
        return None


def noted_after(copy: Path, folder: str, name: str, now: str | None) -> bool:
    """Beside a plugin: whether manifest.json noted another version of the
    published skill `name` after the last commit that changed `folder`."""
    def git(*args: str) -> str:
        done = subprocess.run(["git", *args], cwd=copy, capture_output=True, text=True)
        return done.stdout if done.returncode == 0 else ""
    last = git("log", "-1", "--format=%H", "--", folder).strip()
    try:
        then = {e.get("name"): e.get("version") for e in json.loads(git("show", f"{last}:./manifest.json")).get("skills", [])
                if isinstance(e, dict)} if last else {}
    except (ValueError, AttributeError):
        return False
    return bool(then.get(name)) and then.get(name) != now


def own_skills(copy: Path, installed: dict, available: dict) -> list[dict]:
    """Each of the person's own skills against Centered, for the checkup to look over."""
    found = []
    for name, entry in sorted(installed.items()):
        if entry.get("type") != "user" or not (copy / "skills" / name).is_dir():
            continue
        files = contents(copy / "skills" / name)
        if isinstance(entry.get("copy_of"), dict):
            kind, targets = "copy", [entry["copy_of"].get("name", "")]
        elif entry.get("apart_from"):
            kind, targets = "apart", [entry["apart_from"]]
        elif name.endswith(COPY_ENDING + "-pref"):
            kind, targets = "preference", enhances_in(files)
        else:
            kind, targets = "own", enhances_in(files)
        item: dict = {"name": name, "kind": kind}
        if targets:
            item["of" if kind in {"copy", "apart"} else "adds_to"] = targets
        moved = [t for t in targets if t in installed and installed[t].get("type") != "user"
                 and noted_after(copy, f"skills/{name}", t, installed[t].get("version"))]
        if moved:
            item["changed_since_theirs"] = moved
        mark = entry.get("offered") if isinstance(entry.get("offered"), dict) else None
        if mark:
            plain = mark.get("as") or (targets[0] if kind == "copy" and targets else name.removesuffix(COPY_ENDING))
            item["offered"] = {
                "id": mark.get("id"),
                "state": "taken_in" if mark.get("id") in available.get(plain, {}).get("taken_in", []) else "waiting",
                "changed_since": mark.get("digest") != fingerprint(files),
            }
        found.append(item)
    return found


SIGNED = "Nothing from my records is in this."  # the line Centered labels an arrival from an instance by


def offered_set(members: list[tuple[str, str]], kind: str, why: str, parts: list[str],
                against: dict[str, str] | None = None) -> str:
    """The plain-text note that holds several skills a person offers together:
    new skills, and changes to published ones (against names each of those
    with the version the change was made against)."""
    against = against or {}
    reason = ["## Why", "", " ".join(why.split()), ""] if why.strip() else []
    names = ", ".join(f"`{name}`" for name, _ in members)
    changed = [f"Changes `{name}` as published at {version}." for name, version in against.items()]
    about = ([f"Every difference in each skill already published, and every file of each new skill, offered as "
              f"skills of the kind `{kind}`. The first comes first, and each of the others adds to one before "
              "it. A line starting `-` is in the published skill; a line starting `+` is what the offer has in "
              "its place, or a line of a new file."] if against else
             [f"Every file of each skill, offered as skills of the kind `{kind}`. The",
              "first comes first, and each of the others adds to one before it. Each",
              "line starting `+` is a line of the file named above it."])
    return "\n".join([
        "---",
        f'name: "{members[0][0]}: a set of skills to offer"',
        f"kind: {'new-skill' if len(against) < len(members) else 'skill-change'}",
        f"skills: [{', '.join(name for name, _ in members)}]",
        "state: draft",
        "---",
        "",
        f"# A set of skills offered: {names}",
        "",
        *[f"Offer for `{name}`: `{offer}`" for name, offer in members],
        "",
        *([*changed, ""] if changed else []),
        *reason,
        "## The skills",
        "",
        *about,
        "",
        *parts,
        "",
        SIGNED,
    ])


def offered_skill(name: str, kind: str, why: str, parts: list[str]) -> str:
    """The plain-text note that holds a whole skill a person offers to Centered."""
    reason = ["## Why", "", " ".join(why.split()), ""] if why.strip() else []
    return "\n".join([
        "---",
        f'name: "{name}: a new skill to offer"',
        "kind: new-skill",
        f"skill: {name}",
        "state: draft",
        "---",
        "",
        f"# A new skill offered: `{name}`",
        "",
        f"Offer: `{offer_id(parts)}`",
        "",
        *reason,
        "## The skill",
        "",
        f"Every file of `{name}`, offered as a skill of the kind `{kind}`. Each line",
        "starting `+` is a line of the file named above it.",
        "",
        *parts,
        "",
        SIGNED,
    ])


def offered_change(name: str, version: str, why: str, parts: list[str]) -> str:
    """The plain-text note that holds a change a person offers to a published skill."""
    reason = ["## Why", "", " ".join(why.split()), ""] if why.strip() else []
    return "\n".join([
        "---",
        f'name: "{name}: a change to offer"',
        "kind: skill-change",
        f"skill: {name}",
        f'version: "{version}"',
        "state: draft",
        "---",
        "",
        f"# A change offered to `{name}`",
        "",
        f"Offer: `{offer_id(parts)}`",
        "",
        *reason,
        "## What changes",
        "",
        f"Every difference between `{name}` {version} as published and the changed",
        "copy. A line starting `-` is in the published skill; a line starting `+` is",
        "what the change has in its place.",
        "",
        *parts,
        "",
        SIGNED,
    ])


def version_key(version: str) -> tuple:
    parts = version.split("-")[0].split("+")[0].split(".")
    return tuple(int(p) if p.isdigit() else 0 for p in (parts + ["0", "0", "0"])[:3])


def short_name(source: str) -> str:
    return source.rstrip("/").split("/")[-1]


class Plugin:
    """The plugin that carries the published skills. Its catalog, in the skills
    folder this script is in, is Centered's list of them: nothing is fetched or
    saved for it. The published skills' history is looked for only to keep a
    copy of the person's own in step."""

    def __init__(self, copy: Path, settings: dict, source: str):
        self.copy = copy
        self.source = source
        self.history_names = settings.get("sources") or DEFAULT_SOURCES  # "sources" in settings.md is for testing
        self.temp = Path(tempfile.mkdtemp(prefix="centered-sources-"))
        self.unreachable: list[str] = []
        self.histories: list[Path] | None = None

    def folder(self) -> Path | None:
        """The plugin's top: the paths in its catalog start there."""
        return SKILLS.parent if (SKILLS / "catalog.json").is_file() else None

    def catalog(self) -> dict | None:
        try:
            found = json.loads((SKILLS / "catalog.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            found = None
        if not isinstance(found, dict):
            if "plugin" not in self.unreachable:
                self.unreachable.append("plugin")
            return None
        return found

    def available(self) -> dict[str, dict]:
        """Every skill the plugin carries, by name."""
        catalog = self.catalog() or {}
        return {entry["name"]: {**entry, "source": self.source} for entry in catalog.get("skills", [])
                if isinstance(entry, dict) and isinstance(entry.get("name"), str)}

    def find(self, name: str) -> dict | None:
        return self.available().get(name)

    def published(self, name: str, wanted: str) -> dict[str, bytes] | None:
        """A published skill as it was, by its fingerprint: from the plugin's own
        history when git keeps one, then from its source's, which is cloned."""
        if self.histories is None:
            self.histories = [SKILLS.parent]
            for source in self.history_names:
                local = Path(source).expanduser()
                local = local if local.is_absolute() else self.copy / local
                if local.is_dir():
                    self.histories.append(local)
                else:
                    target = self.temp / (short_name(source) + "-history")
                    done = subprocess.run(
                        ["git", "clone", "--quiet", "--bare", f"https://github.com/{source}.git", str(target)],
                        capture_output=True, stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
                    if done.returncode == 0:
                        self.histories.append(target)
                    elif source not in self.unreachable:
                        self.unreachable.append(source)
        for where in self.histories:
            found = published_before(where, name, wanted)
            if found is not None:
                return found
        return None

    def close(self) -> None:
        shutil.rmtree(self.temp, ignore_errors=True)


def plugin_given() -> dict:
    """The name and version the plugin's own manifest gives, where it gives them."""
    for page in (SKILLS.parent / ".claude-plugin" / "plugin.json", SKILLS.parent / "plugin.json"):
        try:
            given = json.loads(page.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(given, dict):
            return {key: given[key] for key in ("name", "version") if isinstance(given.get(key), str) and given[key]}
    return {}


def clear(folder: Path) -> None:
    """Remove a folder, read-only files included."""

    def retry(function, path, _error):
        os.chmod(path, 0o700)
        function(path)

    if folder.exists():
        handler = {"onexc": retry} if sys.version_info >= (3, 12) else {"onerror": retry}
        shutil.rmtree(folder, **handler)


def manifest_entry(entry: dict) -> dict:
    return {key: entry[key] for key in ("name", "type", "version", "source", "digest")}


SETTING_LISTS = ("sources", "checkup_on", "nudges_without")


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


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md."""
    page = copy / "settings.md"
    if not page.is_file():
        return {}
    found = {}
    for line in read_page(page).splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if not match or not match.group(2).strip():
            continue
        key, value = match.group(1), match.group(2).strip()
        found[key] = [part.strip() for part in value.split(",") if part.strip()] if key in SETTING_LISTS else value
    return found


# The commands an instance holds, so that a person or an assistant can call a skill
# by its name. Claude Code reads commands from .claude/commands/, and those in
# Centered's folder there are /centered:NAME, as the plugin's own skills are.
# Most other apps read skills from .agents/skills/, where each is /NAME, $NAME
# or @NAME, as the app has it. Both are written from manifest.json, and each
# file says at its top that Centered wrote it, and which skill it leads to.
COMMANDS = ".claude/commands/centered"
POINTERS = ".agents/skills"
COMMAND_MARK = "centered-command"
COMMAND_FOLDERS = (COMMANDS, ".claude/commands", ".claude", POINTERS, ".agents")
# The two pages at the top of a person's repository, written with the
# commands, beside the instance's folder, from the pages setup keeps for them.
# One leads an assistant to Centered, whatever app it is in, and says in a
# line of its own that Centered wrote it. The other is the page the person
# sees first, written once and theirs from then on.
TOP_PAGE = "AGENTS.md"
TOP_PAGE_FROM = SKILLS / "centered-setup" / "assets" / "top-AGENTS.md"
PAGE_MARK = "<!-- Centered writes this page"
WELCOME = "README.md"
WELCOME_FROM = SKILLS / "centered-setup" / "assets" / "top-README.md"
PREFERENCE_ENDING = "-user-pref"
LONGEST_DESCRIPTION = 1024  # what the Agent Skills standard allows
TOP_LINE = re.compile(r"^(name|description|[ \t]+centered-(?:type|overrides|enhances)):[ \t]*(.*)$")


def unquoted(value: str) -> str:
    """A value at the top of a SKILL.md, as text."""
    if len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            return str(json.loads(value))
        except ValueError:
            return value[1:-1]
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def said_at_top(page: Path) -> dict[str, str]:
    """What a SKILL.md says about itself at its top: its name and description,
    and its kind and the skills it stands in for or adds to."""
    try:
        text = read_page(page)
    except OSError:
        return {}
    if not text.startswith("---"):
        return {}
    raw: dict[str, str] = {}
    key = None
    for line in text[3:].split("\n---", 1)[0].splitlines():
        found = TOP_LINE.match(line)
        if found:
            key, value = found.group(1).strip(), found.group(2).strip()
            raw[key] = "" if value in (">", ">-", "|", "|-") else value
        elif key == "description" and line[:1] in (" ", "\t") and line.strip():
            raw[key] = f"{raw[key]} {line.strip()}".strip()
        else:
            key = None
    return {key: " ".join(unquoted(value).split()) for key, value in raw.items()}


def first_sentence(text: str) -> str:
    """What a skill does, without when to use it."""
    return re.split(r"(?<=[.!?])\s+(?=[A-Z])", text.strip(), maxsplit=1)[0]


def plugins_page(name: str) -> Path:
    """The page of one of Centered's skills in the plugin: its SKILL.md, or
    the same page as the plugin carries it a second time, where the app that
    installed the plugin left that one out."""
    page, again = SKILLS / name / "SKILL.md", SKILLS.parent / AGAIN / f"{name}.md"
    return again if again.is_file() and not page.is_file() else page


def with_a_clone(manifest: dict) -> bool:
    """Whether the instance is used with a clone of Centered's repository, from
    any place: "clone" under "plugin" in manifest.json, as --clone noted it."""
    plugin = manifest.get("plugin")
    return isinstance(plugin, dict) and plugin.get("clone") is True


def commands_wanted(copy: Path, manifest: dict) -> dict[str, dict]:
    """The skills that can be called by name in this instance: for each name, the
    skill whose SKILL.md is followed, whether it is one of the person's own,
    and what it is for.

    The app lists the plugin's core and method skills already, so only the
    interest and shared skills on the list have a command, and the person's
    own skills. Where the instance is used with a clone of Centered, which no
    app lists skills from, every published skill on the list has one. A skill of theirs used in place of a published
    one is called by that one's name, when that one has a command here. A
    preference has none, and nor has a skill meant to stand in for one of the
    skills that are only ever used as published, which is never used. "found"
    says whether the skill's page is there to read: where the plugin, as it
    is installed, has an interest skill's page in neither place, it is
    not."""
    entries = {entry["name"]: entry for entry in manifest.get("skills", [])
               if isinstance(entry, dict) and isinstance(entry.get("name"), str) and NAME.match(entry["name"])}
    own, standing_in, never_used = {}, {}, set()
    for name, entry in sorted(entries.items()):
        page = copy / "skills" / name / "SKILL.md"
        if entry.get("type") != "user" or name.endswith(PREFERENCE_ENDING) or not page.is_file():
            continue
        own[name] = said_at_top(page)
        over = re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", own[name].get("centered-overrides", ""))[:1]
        if over and over[0] in KEPT_AS_PUBLISHED:
            never_used.add(name)
        elif over and (over[0] not in standing_in or name == over[0] + COPY_ENDING):
            standing_in[over[0]] = name
    wanted, clone = {}, with_a_clone(manifest)
    for name, entry in sorted(entries.items()):
        if entry.get("type") in WHEN_WANTED or clone and entry.get("type") in PUBLISHED_TYPES:
            wanted[name] = standing_in.get(name, name)
    for name in sorted(own):
        if name not in never_used and name not in wanted.values():
            wanted.setdefault(name, name)
    commands = {}
    for name, skill in wanted.items():
        page = copy / "skills" / skill / "SKILL.md" if skill in own else plugins_page(skill)
        said = own[skill] if skill in own else said_at_top(page)
        about = said.get("description") or f"Centered's {name} skill."
        if len(about) > LONGEST_DESCRIPTION:
            about = about[: LONGEST_DESCRIPTION - 3].rsplit(" ", 1)[0] + "..."
        commands[name] = {"skill": skill, "own": skill in own, "about": about, "found": skill in own or page.is_file(),
                          "clone": clone, "again": entries.get(skill, {}).get("type") in WHEN_WANTED}
    return commands


def leads_to(name: str, command: dict) -> str:
    """What a command asks for: the skill it leads to, read and followed."""
    skill = command["skill"]
    if not command["own"] and command["clone"]:
        return (f"Use Centered's `{name}` skill now. Read `skills/{skill}/SKILL.md` in Centered's folder, and follow "
                "it. Where Centered is a clone, `git config --get centered.home` says where that folder is; "
                "otherwise it is the plugin your app installed")
    if not command["own"]:
        return (f"Use Centered's `{name}` skill now. Read `skills/{skill}/SKILL.md` in Centered's plugin, which "
                "carries Centered's skills, and follow it")
    if skill != name:
        return (f"Use Centered's `{name}` skill now: the person's own `{skill}` is used in its place. "
                f"Read `{HIDDEN}/skills/{skill}/SKILL.md` from the top of this repository, and follow it")
    return (f"Use `{name}`, a skill of the person's own, now. Read `{HIDDEN}/skills/{name}/SKILL.md` from the "
            "top of this repository, and follow it")


def or_else(command: dict) -> str:
    """Where the same page is when the app has left it out of the plugin. Said
    in every command of such a skill, whether or not this app has: an instance can
    be used from two apps, and its commands are the same in both."""
    if command["own"] or not command["again"]:
        return ""
    skill = command["skill"]
    return (f" Where your app has left that page out, it is `{AGAIN}/{skill}.md` in the plugin, and the skill's "
            f"other files are in `skills/{skill}`.")


def command_files(copy: Path, manifest: dict) -> dict[str, str]:
    """Each file of the commands this instance should have, by its path from the
    top of the repository the instance is in, where an app looks for them: a
    command for Claude Code, with the first sentence of what the skill is
    for, and a skill for the apps that read .agents/skills, with the whole
    of it, since they decide from it when a skill applies. With them goes
    the page at the top of the repository that leads an assistant to
    Centered."""
    files = {}
    for name, command in commands_wanted(copy, manifest).items():
        mark = f"metadata:\n  {COMMAND_MARK}: {json.dumps(command['skill'])}\n"
        files[f"{COMMANDS}/{name}.md"] = (
            f"---\ndescription: {json.dumps(first_sentence(command['about']), ensure_ascii=False)}\n{mark}---\n\n"
            f"{leads_to(name, command)}, with whatever the person gave with this command."
            f"{or_else(command)}\n")
        files[f"{POINTERS}/{name}/SKILL.md"] = (
            f"---\nname: {name}\ndescription: {json.dumps(command['about'], ensure_ascii=False)}\n{mark}---\n\n"
            f"{leads_to(name, command)}.{or_else(command)}\n")
    try:
        files[TOP_PAGE] = TOP_PAGE_FROM.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        pass  # not in Centered's folder as it is here: the page at the top stays as it is
    return files


def within(top: Path, path: Path) -> bool:
    """Whether a path is in the repository, wherever a link on the way leads."""
    inside, folder = top.resolve(), path.parent.resolve()
    return folder == inside or inside in folder.parents


def written_by_centered(path: Path) -> bool:
    """Whether a file is one Centered writes beside an instance. A command says
    so at its top, and the page that leads an assistant to Centered in a
    line of its own."""
    if path.is_symlink() or not path.is_file():
        return False
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    if path.name == TOP_PAGE:
        return bool(re.search(rf"(?m)^{re.escape(PAGE_MARK)}", text))
    return bool(re.search(rf"(?m)^[ \t]+{COMMAND_MARK}:", text.partition("\n---")[0]))


def other_spelling(top: Path, shown: str) -> bool:
    """Whether the top of the repository holds a page of this name written
    another way: in other letters, large or small, or, for the page a
    person sees first, with another ending or none. It is the person's
    own, and a second one beside it would be one file too many on a
    machine that takes both names for the same."""
    name = Path(shown)
    try:
        return any(other.name != shown and (other.name.casefold() == shown.casefold() or (
            shown == WELCOME and other.stem.casefold() == name.stem.casefold())) for other in top.iterdir())
    except OSError:
        return True


def never_had(top: Path, shown: str) -> bool:
    """Whether the repository has never held a file at its top, in whatever
    letters its name was written, as far as git can say: only where the
    whole of its history is here."""
    try:
        whole = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=top, capture_output=True, text=True)
        if whole.returncode != 0 or whole.stdout.strip() != "false":
            return False
        seen = subprocess.run(["git", "rev-list", "-n", "1", "--all", "--", f":(icase,literal){shown}"], cwd=top,
                              capture_output=True, text=True)
        return seen.returncode == 0 and not seen.stdout.strip()
    except OSError:
        return False


def welcome(top: Path) -> str | None:
    """The page the person sees first, where it is to be written now: the
    top of the repository has none, in any spelling, and never had."""
    page = top / WELCOME
    if page.is_symlink() or page.exists() or other_spelling(top, WELCOME) or not never_had(top, WELCOME):
        return None
    try:
        return WELCOME_FROM.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def write_commands(copy: Path, manifest: dict, change: bool = True) -> dict[str, list[str]]:
    """Make the commands what manifest.json says, and the two pages that
    go with them what Centered's folder carries: write those that are
    missing or out of date, and take away those Centered wrote that are
    not wanted now. They are kept where an app looks for them, at the top
    of the repository the instance is in, beside the instance's own folder, and
    each is listed by its path from the top of the instance, like every other
    file: so each begins with "../". A file by the same name that Centered
    did not write is left as it is, and listed under "left". The command of
    a skill whose page cannot be found is left as it is too, and listed
    nowhere: what it would be written from is not there to read. One is
    written for it only where there is none. With change False, only say
    what would change."""
    top = copy.parent
    wanted = command_files(copy, manifest)
    unread = {shown for name, command in commands_wanted(copy, manifest).items() if not command["found"]
              for shown in (f"{COMMANDS}/{name}.md", f"{POINTERS}/{name}/SKILL.md")}
    done: dict[str, list[str]] = {"written": [], "removed": [], "left": []}
    found = sorted((top / COMMANDS).glob("*.md")) + sorted((top / POINTERS).glob("*/SKILL.md"))
    for path in found:
        shown = path.relative_to(top).as_posix()
        if shown in wanted or not within(top, path) or not written_by_centered(path):
            continue
        done["removed"].append(f"../{shown}")
        if change:
            path.unlink()
            if path.parent.parent == top / POINTERS:
                try:
                    path.parent.rmdir()
                except OSError:
                    pass  # something else is in it, and stays
    for shown, text in sorted(wanted.items()):
        path = top / shown
        if path.is_symlink() or (path.exists() and not written_by_centered(path)) or not within(top, path) or (
                shown == TOP_PAGE and other_spelling(top, shown)):
            done["left"].append(f"../{shown}")
            continue
        if path.is_file() and (shown in unread or path.read_text(encoding="utf-8") == text):
            continue
        done["written"].append(f"../{shown}")
        if change:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    first = welcome(top)
    if first is not None:
        done["written"].append(f"../{WELCOME}")
        if change:
            (top / WELCOME).write_text(first, encoding="utf-8")
    if change:
        for folder in COMMAND_FOLDERS:
            where = top / folder
            if where.is_dir() and not where.is_symlink() and not any(where.iterdir()):
                where.rmdir()
    return done


def what_changed(done: dict[str, list[str]]) -> dict[str, list[str]]:
    return {key: paths for key, paths in done.items() if paths}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keep a personal Centered instance's list of skills in step with the plugin.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["list", "check", "update", "add", "remove", "copy", "drop", "offer", "own", "moved",
                                           "reminded", "commands"])
    parser.add_argument("names", nargs="*", help="skill names, where the action takes them")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    parser.add_argument("--again", action="store_true",
                        help="offer: write it again, though it was offered as it is now")
    parser.add_argument("--why", default="", help="offer: a sentence or two on what the change is for")
    parser.add_argument("--type", default="interest", choices=["core", "interest", "shared"],
                        help="offer, for a skill of the person's own: the kind it is offered as")
    parser.add_argument("--clone", action=argparse.BooleanOptionalAction, default=None,
                        help="update and commands: Centered is a clone of its repository here, in the plugin's place")
    args = parser.parse_args()
    if args.clone is not None and args.action not in ("update", "commands"):
        say("--clone and --no-clone go with update or commands.")
        return 2
    if args.action in {"add", "remove", "copy", "drop"} and len(args.names) != 1:
        say(f"{args.action} takes exactly one skill name.")
        return 2
    if args.action == "offer" and not args.names:
        say("offer takes a skill name, or several skills of the person's own to offer together.")
        return 2
    if args.action == "moved" and not args.names:
        say("moved takes the skill and the version, or the offer id, whose one-time move was made.")
        return 2
    if args.action == "commands" and args.names:
        say("commands takes no skill names: it writes the commands for every skill on the list.")
        return 2
    if args.action == "reminded" and args.names:
        say("reminded takes no skill names.")
        return 2

    copy = find_copy(args.copy.resolve())
    if copy is None:
        say(f"No {HIDDEN} folder with a manifest.json found: this is not a set-up personal instance.")
        return 1
    manifest = read_json(copy / "manifest.json", {})
    if not isinstance(manifest.get("plugin"), dict):
        say("manifest.json here names no plugin: it is from an instance that held Centered's skills itself, which is "
            "no longer kept current. Nothing was changed.")
        return 1
    settings = read_settings(copy)

    def note_clone() -> None:
        """Note in the list whether Centered is a clone, where that was said and is news."""
        if args.clone is not None and args.clone != with_a_clone(manifest):
            manifest["plugin"].pop("clone", None)
            if args.clone:
                manifest["plugin"]["clone"] = True
            write_json(copy / "manifest.json", manifest)

    if args.action == "commands":
        note_clone()
        print(json.dumps({"commands": what_changed(write_commands(copy, manifest))}, indent=2, ensure_ascii=False))
        return 0
    today = today_there(settings)
    if args.action == "reminded":  # only the day is noted, so an app that is behind changes nothing else
        manifest["plugin"]["reminded"] = today.isoformat()
        write_json(copy / "manifest.json", manifest)
        print(json.dumps({"reminded": today.isoformat()}, indent=2))
        return 0
    installed = {entry["name"]: entry for entry in manifest.get("skills", [])}
    # Published skills the person asked to have removed. An update does not bring one back.
    removed = {name for name in manifest.get("removed", []) if isinstance(name, str)}
    # The plugin carries the published skills: the instance holds none of them.
    sources = Plugin(copy, settings, str(manifest["plugin"].get("source") or DEFAULT_SOURCES[0]))
    result: dict = {}
    code = 0
    older_here, tests_changed = [], False
    if (SKILLS / "catalog.json").is_file():
        carried_now = {name: carried for name, carried in sources.available().items()
                       if name in installed and installed[name]["type"] in PUBLISHED_TYPES}
        earlier, later = ([name for name, carried in sorted(carried_now.items())
                           if version_key(low[name]["version"]) < version_key(high[name]["version"])]
                          for low, high in ((carried_now, installed), (installed, carried_now)))
        if earlier and not later:  # another app this instance is used from has a later Centered
            older_here = earlier
        else:
            for name, carried in carried_now.items():
                if (carried["version"] == installed[name]["version"]
                        and carried.get("digest") != installed[name].get("digest")):
                    # Only its tests changed: noted here, and written down with the next change to the list.
                    installed[name]["digest"] = carried.get("digest")
                    tests_changed = True
    commands: dict[str, list[str]] = {}

    def keep_commands() -> None:
        """Write the commands again from the list, noting what changed."""
        for key, paths in write_commands(copy, manifest).items():
            commands.setdefault(key, [])
            commands[key] += [path for path in paths if path not in commands[key]]

    def copy_entry(name: str) -> tuple[str, str, dict | None]:
        """A published skill's name, its copy's name, and the copy's entry if there is one."""
        if name.endswith(COPY_ENDING) and isinstance(installed.get(name, {}).get("copy_of"), dict):
            return installed[name]["copy_of"]["name"], name, installed[name]
        entry = installed.get(name + COPY_ENDING)
        if entry is not None and not (isinstance(entry.get("copy_of"), dict) and entry["copy_of"].get("name") == name):
            entry = None
        return name, name + COPY_ENDING, entry

    def published_dir(name: str) -> Path:
        """Where a published skill's files are: in the plugin."""
        return SKILLS / name

    def published_at(name: str, wanted: str) -> dict[str, bytes] | None:
        """A published skill as it was, by its fingerprint."""
        found = published_before(copy, name, wanted)
        if found is None:
            found = sources.published(name, wanted)
        return found

    def note(asked: list[dict]) -> None:
        """Note one-time moves that versions ask for, beside those that wait already.
        One that was made here once is never asked for again."""
        waiting, made_before = manifest.get("moves", []), manifest.get("moved", [])
        if new := [move for move in asked if move not in waiting
                   and {"skill": move["skill"], "version": move["version"]} not in made_before]:
            manifest["moves"] = waiting + new

    def save_manifest() -> None:
        manifest["skills"] = sorted(installed.values(), key=lambda e: e["name"])
        if removed:
            manifest["removed"] = sorted(removed)
        else:
            manifest.pop("removed", None)
        write_json(copy / "manifest.json", manifest)
        keep_commands()

    try:
        if args.action == "list":
            available = sources.available()
            result["installed"] = [
                {
                    "name": e["name"], "type": e["type"], "version": e["version"],
                    **({"copy_of": e["copy_of"]["name"]} if isinstance(e.get("copy_of"), dict) else {}),
                }
                for e in sorted(installed.values(), key=lambda e: e["name"])
            ]
            result["available"] = [
                {
                    **{k: first_sentence(e[k]) if k == "description" else e[k]
                       for k in ("name", "type", "source", "description", "enhances") if k in e},
                    **({"removed": True} if name in removed else {}),
                }
                for name, e in sorted(available.items())
                if name not in installed
            ]

        elif args.action == "remove":
            name = args.names[0]
            entry = installed.get(name)
            if entry is None:
                result["refused"] = {name: "it is not installed"}
                code = 5
            elif entry["type"] not in {"interest", "shared"}:
                result["refused"] = {name: f"it is a {entry['type']} skill; only interest and shared skills are removed this way"}
                code = 5
            elif copy_entry(name)[2] is not None:
                result["refused"] = {name: f"{name}{COPY_ENDING}, the person's own copy of it, is used in its place; drop that first"}
                code = 5
            else:  # only the list changes: a folder by this name in the instance is not Centered's
                del installed[name]
                removed.add(name)
                save_manifest()
                result["removed"] = [name]

        elif args.action == "copy":
            name = args.names[0]
            name, own, existing = copy_entry(name)
            entry = installed.get(name)
            here = published_dir(name)
            reason = None
            if existing is not None:
                result["already_copied"] = [own]
            elif entry is None or entry["type"] not in PUBLISHED_TYPES:
                reason = "it is not a published skill in this instance"
            elif name in KEPT_AS_PUBLISHED:
                reason = ("it keeps this instance private and in step, so it is only ever used as published; "
                          "a change to it can be described and offered, never run from a copy")
            elif own in installed or (copy / "skills" / own).exists():
                reason = f"a skill named {own} is already here, and it is not a copy of {name}"
            elif name in older_here:
                reason = ("Centered as this app has it is older than what this instance was last used with; "
                          "bring it up to date in the app first")
            elif not here.is_dir() or digest(here) != entry.get("digest"):
                reason = "the plugin carries another version than manifest.json notes; run update first"
            else:
                write_files(copy / "skills" / own, as_copy(contents(here), name))
                installed[own] = {
                    "name": own, "type": "user", "version": entry["version"], "source": "local",
                    "copy_of": {"name": name, "version": entry["version"], "digest": entry["digest"]},
                }
                save_manifest()
                result["copied"] = [{"name": own, "of": name, "version": entry["version"]}]
            if reason:
                result["refused"] = {name: reason}
                code = 5

        elif args.action == "drop":
            name, own, existing = copy_entry(args.names[0])
            if existing is None:
                # A skill of their own that is used in a published one's place,
                # written apart from it, is let go the same way.
                given = args.names[0]
                apart = given if given.endswith(COPY_ENDING) else given + COPY_ENDING
                if installed.get(apart, {}).get("apart_from"):
                    name, own, existing = installed[apart]["apart_from"], apart, installed[apart]
            if existing is None:
                # Any other skill of their own, a preference included, is put away
                # the same way once Centered covers what it does.
                given = args.names[0]
                mine = installed.get(given, {})
                if mine.get("type") == "user" and (copy / "skills" / given).is_dir():
                    name, own, existing = given, given, mine
                # So is a folder that manifest.json does not list: it is not from
                # Centered, and while it is here an update leaves its name alone.
                elif given not in installed and NAME.match(given) and (copy / "skills" / given).is_dir():
                    name, own, existing = given, given, {"name": given}
            if existing is None:
                result["refused"] = {args.names[0]: "there is no copy of the person's own for this skill"}
                code = 5
            else:
                clear(copy / "skills" / own)
                installed.pop(own, None)
                save_manifest()
                result["dropped"] = [{"name": own, "of": name}]

        elif args.action == "offer":
            name, own, existing = copy_entry(args.names[0])
            entry = installed.get(name)

            def own_copy(given: str) -> bool:
                mine = installed.get(given, {})
                return (mine.get("type") == "user" and isinstance(mine.get("copy_of"), dict)
                        and (copy / "skills" / given).is_dir())

            def base_of(given: str) -> tuple[str, str, dict[str, bytes]] | None:
                """The published skill a copy was made from, as it was then."""
                made = installed[given]["copy_of"]
                plain, now = str(made.get("name")), installed.get(str(made.get("name")))
                here = published_dir(plain)
                if now is not None and now.get("digest") == made.get("digest") and here.is_dir():
                    files = contents(here)
                    if fingerprint(files) == made.get("digest"):
                        return plain, str(made.get("version", "")), files
                files = published_at(plain, made.get("digest", ""))
                return (plain, str(made.get("version", "")), files) if files is not None else None

            def own_whole(given: str) -> bool:
                mine = installed.get(given, {})
                return (mine.get("type") == "user" and given.endswith(COPY_ENDING)
                        and not isinstance(mine.get("copy_of"), dict) and (copy / "skills" / given).is_dir())

            whole = existing is None and own_whole(args.names[0])
            pref = next((given for given in args.names if given.endswith(COPY_ENDING + "-pref")), None)
            # Only what Centered has not yet addressed is offered: look at Centered as it is now.
            available = {} if pref else sources.available()
            not_yet = {} if pref else not_yet_addressed(copy, installed, available, args.names, args.again)
            if pref:
                result["refused"] = {pref: "a preference is the person's own way and is never offered"}
                code = 5
            elif not_yet.get("refused"):
                result["refused"] = not_yet["refused"]
                code = 5
            elif len(args.names) > 1 and not all(own_whole(given) or own_copy(given) for given in args.names):
                given = next(given for given in args.names if not (own_whole(given) or own_copy(given)))
                result["refused"] = {given: "only skills of the person's own, and their copies of published skills, "
                                            "can be offered together"}
                code = 5
            elif len(args.names) > 1 and all(own_copy(given) for given in args.names):
                result["refused"] = {args.names[0]: "changes to published skills are offered one at a time; a "
                                                    "package holds at least one new skill"}
                code = 5
            elif whole and not_yet.get("as_change"):
                own, latest = next(iter(not_yet["as_change"].items()))
                name = latest["name"]
                folder = sources.folder()
                here = folder / latest["path"] if folder is not None else published_dir(name)
                if not here.is_dir() or (folder is None and installed.get(name, {}).get("version") != latest["version"]):
                    result["refused"] = {own: f"{name} as Centered has it now could not be read here, to compare it with"}
                    code = 5
                else:
                    parts = differences(without_tests(contents(here)),
                                        renamed(without_tests(contents(copy / "skills" / own)), name, latest["type"]))
                    text = offered_change(name, latest["version"], args.why, parts) if parts else ""
                    if not parts:
                        result["nothing_to_offer"] = [own]
                    elif len(text) > LONGEST:
                        result["refused"] = {own: f"it is too long to send this way yet ({len(text)} characters; {LONGEST} is the most)"}
                        code = 5
                    else:
                        target = copy / "reports" / "drafts" / f"skill-change-{name}.md"
                        target.parent.mkdir(parents=True, exist_ok=True)
                        target.write_text(text, encoding="utf-8")
                        installed[own]["offered"] = {"id": offer_id(parts), "digest": digest(copy / "skills" / own)}
                        save_manifest()
                        result["offer"] = {"name": own, "of": name, "version": latest["version"],
                                           "written": target.relative_to(copy).as_posix()}
            elif whole or len(args.names) > 1:
                changes = {given: base_of(given) for given in args.names if own_copy(given)}
                missing = next((given for given, base in changes.items() if base is None), None)
                written, why_not = (None, {missing: "the published skill it was copied from could not be found here"}
                                    ) if missing else offer_set(copy, installed, list(dict.fromkeys(args.names)),
                                                                args.type, args.why, changes)
                if why_not:
                    result["refused"] = why_not
                    code = 5
                else:
                    target, members = written
                    for own, plain, offer in members:
                        mark = {"id": offer, "digest": digest(copy / "skills" / own)}
                        installed[own]["offered"] = mark if own in changes else {**mark, "as": plain}
                    save_manifest()
                    if len(members) == 1:
                        result["offer"] = {"name": members[0][0], "as": members[0][1], "kind": args.type,
                                           "written": target.relative_to(copy).as_posix()}
                    else:
                        result["offer"] = {"names": [m[0] for m in members], "as": [m[1] for m in members],
                                           "kind": args.type, "written": target.relative_to(copy).as_posix()}
            elif existing is None or not (copy / "skills" / own).is_dir():
                result["refused"] = {args.names[0]: "there is no copy of the person's own for this skill"}
                code = 5
            else:
                base = existing["copy_of"]
                here = published_dir(name)
                published = None
                if entry is not None and entry.get("digest") == base.get("digest") and here.is_dir():
                    published = contents(here)
                    if fingerprint(published) != base.get("digest"):
                        published = None
                if published is None:
                    published = published_at(name, base.get("digest", ""))
                kind = entry["type"] if entry is not None else "interest"
                if published is None:
                    result["refused"] = {own: f"{name} as it was published at {base.get('version')} could not be found here"}
                    code = 5
                else:
                    parts = differences(without_tests(published), renamed(without_tests(contents(copy / "skills" / own)), name, kind))
                    if not parts:
                        result["nothing_to_offer"] = [own]
                    else:
                        text = offered_change(name, base.get("version", ""), args.why, parts)
                        if len(text) > LONGEST:
                            result["refused"] = {own: f"it is too long to send this way yet ({len(text)} characters; {LONGEST} is the most)"}
                            code = 5
                        else:
                            target = copy / "reports" / "drafts" / f"skill-change-{name}.md"
                            target.parent.mkdir(parents=True, exist_ok=True)
                            target.write_text(text, encoding="utf-8")
                            existing["offered"] = {"id": offer_id(parts), "digest": digest(copy / "skills" / own)}
                            save_manifest()
                            result["offer"] = {"name": own, "of": name, "version": base.get("version"),
                                               "written": target.relative_to(copy).as_posix()}

        elif args.action == "own":
            result["own"] = own_skills(copy, installed, sources.available())

        elif args.action == "moved":
            moves = [m for m in manifest.get("moves", []) if isinstance(m, dict)]
            given = set(args.names)
            versions = {name for name in given if VERSION.fullmatch(name)}
            asked = [m["version"] for m in moves if m.get("version") and m["skill"] in given]

            def made(move: dict) -> bool:
                if move.get("version"):
                    return move["version"] in versions and move["skill"] in given
                # By the skill's name alone only where no version of it waits: a move is never marked made by mistake.
                return move.get("offer") in given or (not versions and not asked
                                                      and bool({move.get("skill"), move.get("from")} & given))

            left_over = [m for m in moves if not made(m)]
            if len(left_over) == len(moves):
                result["refused"] = {args.names[0]: "no one-time move is waiting for it" if versions or not asked
                                     else f"say the version whose move was made as well: {', '.join(asked)}"}
                code = 5
            else:
                result["moved"] = [m for m in moves if m not in left_over]
                once = [{"skill": m["skill"], "version": m["version"]} for m in result["moved"] if m.get("version")]
                if once:
                    before = [m for m in manifest.get("moved", []) if m not in once]
                    manifest["moved"] = sorted(before + once, key=lambda m: (m["skill"], version_key(m["version"])))
                if left_over:
                    manifest["moves"] = left_over
                else:
                    manifest.pop("moves", None)
                save_manifest()

        elif args.action == "add":
            name = args.names[0]
            if name in installed:
                result["already_installed"] = [name]
            else:
                entry = sources.find(name)
                if entry is None:
                    result["refused"] = {name: "the plugin carries no skill with this name"}
                    code = 3 if sources.unreachable else 6
                elif entry["type"] not in PUBLISHED_TYPES:
                    result["refused"] = {name: "it is not a published skill"}
                    code = 5
                else:
                    # The plugin carries it: it goes back on the list.
                    reason = ("a folder with this name is already here, and it is not from Centered"
                              if (copy / "skills" / name).exists() else None)
                    if reason is None and not plugins_page(name).is_file():
                        reason = "the plugin as installed here does not carry its instructions"
                        say(f"The plugin as installed here does not carry the instructions for {name}, so "
                            f"{name} cannot be added in this instance yet. Nothing was changed.")
                    if reason:
                        result["refused"] = {name: reason}
                        code = 5
                    else:
                        installed[name] = manifest_entry(entry)
                        before = listed_before(copy, name)
                        if before or name in removed:  # used here before: its records may be in an older shape
                            note(asked_since(name, before, entry["version"]))
                        removed.discard(name)
                        save_manifest()
                        result["added"] = [
                            {**{k: entry[k] for k in ("name", "type", "version", "source")},
                             "read": str(plugins_page(name))}
                        ]

        elif sources.catalog() is None:  # check, update
            say("The plugin's catalog could not be read. Nothing was changed.")
            code = 3

        elif older_here:  # check, update: the plugin here is behind, so the list and their copies stay
            result["updated" if args.action == "update" else "newer_available"] = []
            result["withdrawn"] = []
            result["older_here"] = older_here

        else:  # check, update
            apply = args.action == "update"
            available = sources.available()
            wanted = set(args.names) or set(installed)
            newer, withdrawn, updated, refused = [], [], [], {}
            added, new, settled = [], [], False
            # The plugin's own version, when it gives one.
            given, plugin_change = plugin_given(), None
            if given.get("version") and given["version"] != manifest["plugin"].get("version") and not args.names:
                plugin_change = {"from": manifest["plugin"].get("version"), "to": given["version"]}
                if apply:
                    manifest["plugin"]["version"] = given["version"]
                    settled = True

            # A skill listed both as installed and as removed, which can happen when an
            # instance is used from two places: it stays on the list where the plugin carries it.
            for name in sorted(removed & set(installed)):
                if not apply:
                    continue
                if (copy / "skills" / name).is_dir() or name in available:
                    removed.discard(name)
                else:
                    del installed[name]
                    wanted.discard(name)
                settled = True
            for name in sorted(wanted):
                entry = installed.get(name)
                if entry is None or entry["type"] not in PUBLISHED_TYPES:
                    continue
                # The app updates the plugin: note what it carries now.
                offered = available.get(name)
                if offered is None:
                    withdrawn.append(name)
                    if apply:  # the plugin no longer carries it; the records it kept stay
                        del installed[name]
                        settled = True
                elif offered.get("digest") != entry.get("digest"):
                    change = {"name": name, "from": entry["version"], "to": offered["version"],
                              "major": version_key(offered["version"])[0] > version_key(entry["version"])[0]}
                    newer.append(change)
                    if apply:
                        installed[name] = manifest_entry(offered)
                        updated.append(change)
                        note(asked_since(name, entry["version"], offered["version"]))
            dropped = [e.pop("held") for e in installed.values() if "held" in e]

            # Skills published since this instance last looked, when no particular skill
            # was asked for. One the person had removed stays away.
            if not args.names:
                for name, offered in sorted(available.items()):
                    if name in installed or name in removed or offered["type"] not in PUBLISHED_TYPES:
                        continue
                    if offered["type"] in WHEN_WANTED:  # it joins the list when wanted
                        continue
                    arrival = {k: offered[k] for k in ("name", "type", "version")}
                    new.append(arrival)
                    if not apply:
                        continue
                    if (copy / "skills" / name).exists():
                        refused[name] = "a folder with this name is already here, and it is not from Centered"
                        continue
                    installed[name] = manifest_entry(offered)  # the plugin's is there already
                    added.append(arrival)
                    if before := listed_before(copy, name):
                        note(asked_since(name, before, offered["version"]))

            # The person's own copies of published skills, kept in step with them.
            behind, in_step, clashed, let_go, left = [], [], [], [], []
            for own in sorted(installed):
                mine = installed[own]
                mark = mine.get("offered") if isinstance(mine.get("offered"), dict) else None
                # A whole skill of their own that was offered, and is published now.
                if (apply and mark and mark.get("as") and mine.get("type") == "user"
                        and not isinstance(mine.get("copy_of"), dict)):
                    name, entry = str(mark["as"]), installed.get(str(mark["as"]))
                    folder = copy / "skills" / own
                    carried = available.get(name)
                    if (entry is None and carried is not None and carried["type"] in WHEN_WANTED
                            and name not in removed and not (copy / "skills" / name).exists() and folder.is_dir()
                            and (not args.names or {name, own} & set(args.names))):
                        # The plugin carries a skill under the name theirs was offered as. It joins the
                        # list now, as "add" puts one there.
                        entry = installed[name] = manifest_entry(carried)
                        added.append({k: carried[k] for k in ("name", "type", "version")})
                    if (entry is not None and entry["type"] in PUBLISHED_TYPES and folder.is_dir()
                            and (not args.names or {name, own} & set(args.names))):
                        if (mark.get("id") in available.get(name, {}).get("taken_in", [])
                                and entry.get("digest") == available[name].get("digest")
                                and digest(folder) == mark.get("digest")):
                            note_move(copy, manifest, own, name, str(mark["id"]), published_dir(name).parent.parent)
                            note(asked_since(name, None, entry["version"]))  # the skill may have moved on since
                            clear(folder)
                            del installed[own]
                            let_go.append({"name": own, "of": name, "version": entry["version"], "change_is_in": True})
                        else:  # changed since, or published by someone else: theirs is a copy of it from now on
                            mine["copy_of"] = {"name": name, "version": entry["version"], "digest": entry["digest"]}
                            mine.pop("offered", None)
                        settled = True
                    continue
                base = mine.get("copy_of")
                if mine.get("type") != "user" or not isinstance(base, dict):
                    continue
                name = str(base.get("name"))
                if args.names and not {name, own} & set(args.names):
                    continue
                folder = copy / "skills" / own
                if not folder.is_dir():
                    if apply:  # removed in another place the instance is used from
                        del installed[own]
                        settled = True
                    continue
                entry = installed.get(name)
                here = published_dir(name)
                if entry is None or entry["type"] not in PUBLISHED_TYPES or not here.is_dir():
                    continue
                published = contents(here)
                # Before "update" has noted it, the plugin may carry a newer version.
                expected = available.get(name, entry) if not apply else entry
                if fingerprint(published) != expected.get("digest"):
                    continue  # the plugin's files are not what its catalog says
                moved_on = entry.get("digest") != base.get("digest")
                as_offered = bool(mark) and digest(folder) == mark.get("digest")
                if mark and not as_offered and apply:
                    del mine["offered"]  # they have changed it since; what they have now was never offered
                    mark, settled = None, True
                if (apply and as_offered and mark.get("id") in available.get(name, {}).get("taken_in", [])
                        and entry.get("digest") == available[name].get("digest")):
                    # Centered took their offer in, in its own words or theirs.
                    note_move(copy, manifest, own, name, str(mark["id"]), published_dir(name).parent.parent)
                    clear(folder)
                    del installed[own]
                    settled = True
                    let_go.append({"name": own, "of": name, "version": entry["version"], "change_is_in": True})
                    continue
                latest = entry if apply else available.get(name, entry)
                if latest.get("digest") != base.get("digest"):
                    behind.append({"name": own, "of": name, "from": base.get("version"), "to": latest["version"]})
                if not apply:
                    continue
                theirs, target = with_version(contents(folder), str(base.get("version"))), as_copy(published, name)
                before = published if not moved_on else published_at(name, base.get("digest", ""))
                started = as_copy(before, name) if before is not None else None
                files = []
                if moved_on and started is not None and theirs != target:
                    theirs_now, files = fold(theirs, started, target)
                else:
                    theirs_now = with_version(theirs, entry["version"]) if started is None else theirs
                if theirs_now == target:
                    clear(folder)
                    del installed[own]
                    settled = True
                    let_go.append({"name": own, "of": name, "version": entry["version"],
                                   "change_is_in": started is not None and theirs != started})
                elif not moved_on:
                    continue
                elif started is None:
                    left.append({"name": own, "of": name, "from": base.get("version"), "to": entry["version"]})
                else:
                    write_files(folder, theirs_now)
                    change = {"name": own, "of": name, "from": base.get("version"), "to": entry["version"]}
                    mine["version"] = entry["version"]
                    mine["copy_of"] = {"name": name, "version": entry["version"], "digest": entry["digest"]}
                    if mark:
                        mark["digest"] = digest(folder)  # still what they offered, with Centered's changes folded in
                    settled = True
                    if files:
                        clashed.append({**change, "files": files})
                    else:
                        in_step.append(change)

            if apply and (updated or added or withdrawn or plugin_change):
                manifest["plugin"]["since"] = today.isoformat()
            if updated or dropped or added or settled:
                save_manifest()
            if apply:
                result["updated"] = updated
            else:
                result["newer_available"] = newer
            if not args.names:
                result["added" if apply else "new_available"] = added if apply else new
            if plugin_change:
                result["plugin_updated" if apply else "plugin_newer"] = plugin_change
            result["withdrawn"] = withdrawn
            if apply:
                for key, found in (("copies_dropped", let_go), ("copies_in_step", in_step),
                                   ("copies_clashed", clashed), ("copies_left", left)):
                    if found:
                        result[key] = found
            elif behind:
                result["copies_behind"] = behind
            if apply and refused:
                result["refused"] = refused
        if older_here:
            pass  # the commands stay as the later one wrote them
        elif args.action == "update" and code in (0, 3):
            note_clone()
            keep_commands()  # also where nothing else changed: an instance made before commands were written
        elif args.action == "check" and code in (0, 3):
            out_of_step = what_changed(write_commands(copy, manifest, change=False))
            if out_of_step.get("written") or out_of_step.get("removed"):
                result["commands_out_of_step"] = out_of_step
        if sources.unreachable:
            result["unreachable"] = sources.unreachable
    finally:
        sources.close()
    if what_changed(commands):
        result["commands"] = what_changed(commands)

    setter = Path(__file__).resolve().parents[2] / "centered-setup" / "scripts" / "setup_instance.py"
    if (args.action in {"check", "update"} and not manifest.get("accepted") and setter.is_file()
            and "ACCEPTED_PAGE" in setter.read_text(encoding="utf-8")):
        # Set up before acceptance was asked for; centered-setup says what to do.
        result["not_accepted"] = True
    if args.action in {"check", "update", "own", "add"}:
        if moves := to_make(manifest, installed):
            result["moves"] = moves  # one-time moves still to make; skill-updates says how
    if args.action in {"check", "update", "own"}:
        result["news"] = news(copy, settings)
    if args.action == "update" and code == 0 and not args.names:
        told = days_since(manifest["plugin"].get("reminded"), today)
        since = manifest["plugin"].get("since") or (manifest.get("accepted") or {}).get("on")
        if told is None or told >= REMIND_AGAIN:
            if older_here:
                result["remind"] = {"why": "older_here"}
            elif not tests_changed and (days_since(since, today) or 0) >= REMIND_AFTER:
                result["remind"] = {"why": "unchanged", "since": since}
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
