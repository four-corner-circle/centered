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
"""Keep the skills in a personal Centered copy in step with where they came from.

Run from anywhere inside a set-up personal copy.

    skill_sync.py list             installed skills, and published ones not installed
    skill_sync.py check            what would change; changes no skill
    skill_sync.py update [NAME..]  take newer versions of installed skills and,
                                   without names, every skill published since
    skill_sync.py add NAME         bring back a published skill that is not installed
    skill_sync.py remove NAME      remove an interest or shared skill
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
    skill_sync.py moved OFFER|NAME the one-time move for a taken-in offer is made
                                   and committed: it is no longer waiting
    skill_sync.py offer NAME [--why TEXT]
                                   write what such a copy changes to reports/drafts/
    skill_sync.py to-plugin [--attested]
                                   run by a plugin's path: the one-time move of a
                                   copy that holds Centered's skills itself to one
                                   beside that plugin
    skill_sync.py commands         write the commands that call each skill by its
                                   name again, from the list in manifest.json

Every published skill comes from one repository, four-corner-circle/centered,
and a copy holds all of them. A "sources" line in settings.md replaces that
repository and is there for testing. An entry is "owner/name" on GitHub, or a
path to a local checkout (a relative path starts at the top of the copy).

A skill published after the copy was made arrives with the next "update" that
is run without names, whatever its kind. A skill the person had removed does
not: "remove" notes its name under "removed" in manifest.json, and it stays
away until "add" brings it back. Nor does one whose name a folder in the copy
already has, most often a skill of the person's own: that folder is left
exactly as it is, and the published skill is listed under "refused". Once
"drop" has put that folder away, the next "update" brings the published
skill in.

Skills used to be published from three repositories. A copy set up then is
brought over by "update": a skill installed from one of the other two is
taken from Centered from then on, and the lists of available skills kept for
those two are removed from catalogs/.

Published skills (core, method, interest and shared) are read-only in a
personal copy: they change only by update. So that a slip cannot change one,
"add" and "update" take write permission away from the files of every such
skill. A user skill is the person's own and is left as it is.

A change can still be forced into one of them by hand. "update" does not
leave it there and does not lose it: it writes what was changed to
set-aside/<skill>-<version>.md, a plain-text file in the copy, puts the skill
back as published (at the newer version, when there is one), and lists it
under "put_back" with the path of that file. The published files come from
the copy's own git history when it holds them, and from the source otherwise.
If neither can supply them, the skill is left alone for now and is listed
only under "changed_here".

A person who wants a published skill itself to work differently gets a copy
of it that is theirs. "copy tasks" makes skills/tasks-user: the same files,
named NAME-user, marked as a user skill that is used in place of the
original, and writable. manifest.json notes what it is a copy of, and the
version and fingerprint of the published skill it was last in step with. Its
version is never raised by hand: it says which published version the copy is
in step with. Five core skills keep a copy private and in step, and are only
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
    be found in the copy's history, the copy is left as it is and listed
    under "copies_left".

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
looks at Centered's catalog (fetched when updates are on) and refuses a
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
is noted under "moves" in manifest.json, with the commit that made the offer, and printed by "check", "update" and
"own" until "moved" is run for it. The script does not make the move.
Each file is what Centered's repository turns into a pull request once
the outbox skill has posted it. One too long to post (LONGEST characters)
is refused. Nothing is sent by this script.

Where a plugin carries Centered's skills, manifest.json names it, and the copy
holds only the person's own skills. The plugin's own catalog, in the skills
folder this script is in, stands in for Centered's, and the app that installed
the plugin brings its updates: this script fetches no published skill and
writes none into the copy, and leaves the plugin exactly as it is. "update"
notes in manifest.json what the plugin carries now: each published skill's
version and fingerprint, a core or method skill it has newly published
("added"; an interest or shared skill joins the list only by "add", when it is
wanted, or when it is published under the name a skill of the person's own was
offered as, so that theirs is put away or kept in step with it), one it no
longer carries ("withdrawn", taken off the list), and the plugin's version
when it gives one ("plugin_updated"). Nothing is fetched for that, so it does
so whatever "updates" says in settings.md. A skill the person had removed
stays off the list. A copy of the person's own is kept in step as below; the
published skill as it was when the copy was last in step is looked for in the
copy's history, then in the plugin's, then, when updates are on, in its
source's. "remove" and "add" change only the list. Some apps leave the SKILL.md
of an interest or shared skill out of the plugin they install; the plugin
carries the same page in when-wanted/ for them, and "add" says under "read"
which of the two is there. Where neither is, it refuses, and says so in one
line. No pages are kept beside a plugin, and no file is made read-only.

A copy that holds Centered's skills itself can move, once, to keep only its
own files beside a plugin that carries them: "to-plugin", run by the path of
the plugin's copy of this script. It goes ahead only where records beside a
plugin are kept, in a private repository. Where whether it is private cannot
be found out now, settings.md saying it was checked or attested before is
enough, and otherwise --attested: the person has said plainly that it is
private and secure. When it moves, or refuses as not private, "github" says
whether the copy is kept on GitHub, the one place Centered is made and tested
for. It goes ahead from a copy with everything committed and the whole of its
history, and only when the plugin carries no skill the copy uses at an older
major version. It takes out every published skill, AGENTS.md and CLAUDE.md,
Centered's lists of skills in catalogs/, and every other file that is as
Centered had it when the copy began or as the plugin has it; a skill or page
changed by hand is written to set-aside/ first. Any other file is left as it
is and listed under "kept". The list in manifest.json then names the plugin
and holds what "start" lists beside one: each core and method skill the plugin
carries, and, of its interest and shared skills, those the copy has used
(named on a Skill: line, keeping records under records/interests/ in a folder
of their name, named by a skill of the person's own, or with a one-time move
waiting). "removed", "moves" and the person's own skills stay as they are.
settings.md then says where updates come from in place of the choice, privacy
is written as setup writes it, and the commit check is written to name the
plugin's setup. records/, outbox/, reports/ and set-aside/ are never touched.
Nothing is committed.

Two pages at the top of the copy are kept the same way: AGENTS.md and
CLAUDE.md. A source's catalog lists them with a fingerprint each, and
manifest.json notes the ones the copy holds. "check" and "update", run without
skill names, look at them too: a page that differs from what its source now
publishes is replaced, a page changed by hand is written to set-aside/ and put
back, and each is left read-only. Pages come only from the first source, which
is Centered itself. No other file at the top of the copy is ever written this
way, whatever a catalog lists, and a page of the person's own is never touched.

A person, or the assistant, can call a skill by its name. Each action that
changes the list in manifest.json, "to-plugin" among them, then writes the
commands for that again, and "commands" does only that. In Claude Code,
.claude/commands/centered/NAME.md is the command /centered:NAME; most other
apps read .agents/skills/NAME/SKILL.md as a skill called NAME. Each says only
which skill to read and follow, and says at its top that Centered wrote it.
Every skill on the list has one, except where a plugin carries Centered's
skills: the app offers the plugin's own core and method skills by name, so
only the interest and shared skills on the list have one, and the person's
own skills. A skill of the person's own used in a published skill's place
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

The script changes only skills/, catalogs/, set-aside/, reports/drafts/, manifest.json,
those two pages and the commands, and beside a plugin only manifest.json, the
person's own skills and the commands; "to-plugin" also takes out Centered's
own files and changes settings.md, as above. It never touches records/, and
the only user skills it changes or removes are the copies described above. It
makes no commits. "check" changes nothing at all. When updates are turned off
in settings.md, nothing is fetched by any action.

One JSON object is printed to standard output. Messages go to standard error.

Exit codes:
  0  done
  1  this is not a set-up personal copy (no manifest.json)
  2  bad usage
  3  a source that was needed could not be reached, or, beside a plugin,
     the plugin's catalog could not be read
  4  updates are turned off in settings.md; nothing was fetched or changed
  5  add, remove, copy, drop, offer: the skill was refused (see "refused" in
     the output); to-plugin: the move was refused ("refused" says why:
     beside_a_plugin, not_the_plugin, not_private, not_committed, not_whole
     or older); nothing was changed
  6  add: no source offers a skill with this name
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_SOURCES = ["four-corner-circle/centered"]
# Where interest and shared skills were published before they moved into Centered.
FORMER_SOURCES = ("centered-interests", "centered-shared")
PUBLISHED_TYPES = {"core", "method", "interest", "shared"}
# Where a plugin carries Centered, the kinds of its skills that the app does not
# list, and that join the person's list only when they are wanted ("add").
WHEN_WANTED = {"interest", "shared"}
# The only files outside skills/ that an update may write, whatever a catalog lists.
PAGES = ("AGENTS.md", "CLAUDE.md")
# The core skills that keep a copy private and in step. They are only ever used
# as published: no copy of the person's own stands in for one.
KEPT_AS_PUBLISHED = ("centered-setup", "outbox", "plain-text-records", "privacy-guard", "skill-updates")
# What is added to a published skill's name to name the person's copy of it.
COPY_ENDING = "-user"
# A skill's name, as docs/skills.md gives it: never a path.
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
# The folder this skill sits in, beside every other published skill. Where a
# plugin carries Centered's skills, it is the plugin's, and the copy holds none.
SKILLS = Path(__file__).resolve().parents[2]
# The pages of the interest and shared skills once more, beside the plugin's skills folder: some apps leave the
# SKILL.md of a skill the plugin does not list out of the plugin they install, and keep every other file.
AGAIN = "when-wanted"


def say(message: str) -> None:
    print(message, file=sys.stderr)


def find_copy(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file():
            return folder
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
    written where a skill is published and never sent from a copy."""
    return {path: data for path, data in files.items() if not path.startswith("evals/")}


def fingerprint(files: dict[str, bytes]) -> str:
    """Fingerprint a skill's files, as defined in docs/catalog-and-manifest.md."""
    lines = [f"{hashlib.sha256(files[path]).hexdigest()}  {path}\n" for path in sorted(files)]
    return "sha256:" + hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


def digest(skill_dir: Path) -> str:
    return fingerprint(contents(skill_dir))


def published_before(copy: Path, name: str, wanted: str) -> dict[str, bytes] | None:
    """The files of a skill as they were published, found in the copy's own history,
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
            blob = git("show", f"{commit}:{path}") if path else None
            if blob is not None:
                files[path[len(folder) + 1 :]] = blob
        if files and fingerprint(files) == wanted:
            return files
    return None


def put_files(folder: Path, files: dict[str, bytes]) -> None:
    """Replace a skill's folder with these files, read-only."""
    staged = folder.with_name(folder.name + ".incoming")
    clear(staged)
    for path, data in files.items():
        destination = staged / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
    clear(folder)
    staged.rename(folder)
    read_only(folder)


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


def keep_aside(copy: Path, stem: str, text: str) -> str:
    """Write one set-aside file without replacing another. Returns its path."""
    folder = copy / "set-aside"
    target, count = folder / f"{stem}.md", 1
    while target.exists():
        count += 1
        target = folder / f"{stem}-{count}.md"
    folder.mkdir(exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target.relative_to(copy).as_posix()


def set_aside(copy: Path, name: str, version: str, against: str,
              published: dict[str, bytes], changed: dict[str, bytes], moving: bool = False) -> str:
    """Write what was changed by hand in a skill to a plain-text file. Returns its path.
    moving: the skill was taken out of the copy, as a plugin carries it now."""
    parts = differences(published, changed)
    what = ([
        f"The `{name}` skill comes from Centered, and skills that come from Centered",
        "change only by update. It was changed by hand in this copy. Centered's skills",
        "come from a plugin now, so it has been taken out of the copy and the plugin's",
        "is used. What was changed is kept below, so nothing is lost.",
    ] if moving else [
        f"The `{name}` skill comes from Centered, and skills that come from Centered",
        "change only by update. It was changed by hand in this copy, so it has been",
        "put back as published. What was changed is kept below, so nothing is lost.",
    ])
    text = "\n".join([
        "---",
        f"name: A change made by hand to {name}",
        f"skill: {name}",
        f'version: "{version}"',
        f"compared_with: {against}",
        "---",
        "",
        f"# A change made by hand to `{name}`",
        "",
        *what,
        "A line starting `-` was in the published skill; a line starting `+` is what",
        "the change had in its place.",
        "",
        *parts,
    ])
    return keep_aside(copy, f"{name}-{version}", text)


def set_page_aside(copy: Path, path: str, published: bytes, changed: bytes, moving: bool = False) -> str:
    """Write what was changed by hand in a page to a plain-text file. Returns its path.
    moving: the page was taken out of the copy, as a plugin carries Centered now."""
    what = ([
        f"`{path}` comes from Centered and changes only by update. It was changed by",
        "hand in this copy. Centered's skills come from a plugin now, and the plugin's",
        "own page is read in its place, so it has been taken out of the copy. What was",
        "changed is kept below, so nothing is lost.",
    ] if moving else [
        f"`{path}` comes from Centered and changes only by update. It was changed by",
        "hand in this copy, so it has been put back as published. What was changed is",
        "kept below, so nothing is lost.",
    ])
    text = "\n".join([
        "---",
        f"name: A change made by hand to {path}",
        f"page: {path}",
        "---",
        "",
        f"# A change made by hand to `{path}`",
        "",
        *what,
        "A line starting `-` was in the published page; a line starting `+` is what",
        "the change had in its place. Standing instructions of the person's own belong",
        "in a preference beside the skill they are about, as centered-setup says.",
        "",
        *differences({path: published}, {path: changed}),
    ])
    return keep_aside(copy, f"page-{Path(path).stem.lower()}", text)


def page_digest(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def page_before(copy: Path, path: str, wanted: str) -> bytes | None:
    """A page as it was published, found in the copy's own history."""
    done = subprocess.run(["git", "log", "--format=%H", "-n", "200", "--", path], cwd=copy, capture_output=True)
    for commit in done.stdout.decode().split() if done.returncode == 0 else []:
        shown = subprocess.run(["git", "show", f"{commit}:{path}"], cwd=copy, capture_output=True)
        if shown.returncode == 0 and page_digest(shown.stdout) == wanted:
            return shown.stdout
    return None


def put_page(copy: Path, path: str, data: bytes) -> None:
    """Replace a page with these contents, read-only."""
    staged = copy / (path + ".incoming")
    staged.write_bytes(data)
    os.replace(staged, copy / path)
    (copy / path).chmod((copy / path).stat().st_mode & ~0o222)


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
    lists the ids of the offers it has taken in; a copy that finds its own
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


def not_yet_addressed(copy: Path, installed: dict, available: dict, names: list[str], updates_on: bool,
                      again: bool = False) -> dict:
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
        elif base and latest and updates_on and version_key(latest["version"]) > version_key(base.get("version", "0")):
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
    """The commit in which the copy offered it: the first to write the offer id into
    manifest.json. The skill as offered is the skill's folder in that commit."""
    done = subprocess.run(["git", "log", "--reverse", "--format=%H", "-S", offer, "--", "manifest.json"],
                          cwd=copy, capture_output=True, text=True)
    found = done.stdout.split() if done.returncode == 0 else []
    return found[0] if found else None


def note_move(copy: Path, manifest: dict, own: str, name: str, offer: str, top: Path | None = None) -> None:
    """An offer was taken in and the person's own skill is put away: note the one-time
    move their records and their other skills may need, if there is one. `top` is
    where the published skills' folder is: the copy, or the plugin that carries them."""
    page = move_page(name, offer)
    has_page = ((top or copy) / page).is_file()
    if not has_page and own.removesuffix(COPY_ENDING) == name:
        return  # same name and nothing to move: AGENTS.md already reads NAME-user as NAME
    moves = [m for m in manifest.get("moves", []) if isinstance(m, dict) and m.get("offer") != offer]
    moves.append({"offer": offer, "skill": name, "from": own, "read": page if has_page else None,
                  "offered_at": offered_at(copy, offer)})
    manifest["moves"] = moves


def changed_after(copy: Path, folder: str, other: str) -> bool:
    """Whether a commit after the last one that changed `folder` changed `other`."""
    def git(*args: str) -> str:
        done = subprocess.run(["git", *args], cwd=copy, capture_output=True, text=True)
        return done.stdout.strip() if done.returncode == 0 else ""
    last = git("log", "-1", "--format=%H", "--", folder)
    return bool(last and git("rev-list", "-1", f"{last}..HEAD", "--", other))


def news(copy: Path, settings: dict) -> str:
    """How much to say about updates: "open" once the person has offered a change
    or a skill to Centered, "quiet" before that. update_news in settings.md wins."""
    said = settings.get("update_news", "").strip()
    if said in {"open", "quiet"}:
        return said
    done = subprocess.run(["git", "log", "-1", "--format=%H", "--", "reports/drafts"], cwd=copy,
                          capture_output=True, text=True)
    return "open" if done.returncode == 0 and done.stdout.strip() else "quiet"


def noted_after(copy: Path, folder: str, name: str, now: str | None) -> bool:
    """Beside a plugin: whether manifest.json noted another fingerprint for the
    published skill `name` after the last commit that changed `folder`."""
    def git(*args: str) -> str:
        done = subprocess.run(["git", *args], cwd=copy, capture_output=True, text=True)
        return done.stdout if done.returncode == 0 else ""
    last = git("log", "-1", "--format=%H", "--", folder).strip()
    try:
        then = {e.get("name"): e.get("digest") for e in json.loads(git("show", f"{last}:manifest.json")).get("skills", [])
                if isinstance(e, dict)} if last else {}
    except (ValueError, AttributeError):
        return False
    return bool(then.get(name)) and then.get(name) != now


def own_skills(copy: Path, installed: dict, available: dict, beside: bool = False) -> list[dict]:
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
                 and (noted_after(copy, f"skills/{name}", t, installed[t].get("digest")) if beside
                      else changed_after(copy, f"skills/{name}", f"skills/{t}"))]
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


SIGNED = "Nothing from my records is in this."  # the line Centered labels an arrival from a copy by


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


class Sources:
    """Fetches each source at most once and remembers its catalog."""

    def __init__(self, copy: Path, settings: dict):
        self.copy = copy
        self.names = settings.get("sources") or DEFAULT_SOURCES
        self.temp = Path(tempfile.mkdtemp(prefix="centered-sources-"))
        self.folders: dict[str, Path | None] = {}
        self.unreachable: list[str] = []
        self.refreshed: list[str] = []

    def folder(self, source: str) -> Path | None:
        if source in self.folders:
            return self.folders[source]
        local = Path(source).expanduser()
        if not local.is_absolute():
            local = self.copy / local
        if local.is_dir():
            found: Path | None = local
        else:
            target = self.temp / short_name(source)
            url = f"https://github.com/{source}.git"
            done = subprocess.run(
                ["git", "clone", "--quiet", "--depth", "1", url, str(target)],
                capture_output=True,
                stdin=subprocess.DEVNULL,
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
            )
            found = target if done.returncode == 0 else None
        if found is None or not (found / "skills" / "catalog.json").is_file():
            found = None
            self.unreachable.append(source)
        self.folders[source] = found
        return found

    def cached(self, source: str) -> Path:
        return self.copy / "catalogs" / f"{short_name(source)}.json"

    def catalog(self, source: str, fetch: str, save: bool = True) -> dict | None:
        """A source's catalog. fetch is "no", "missing" (only when none is cached) or "yes"."""
        cached = self.cached(source)
        if fetch == "yes" or (fetch == "missing" and not cached.is_file()):
            folder = self.folder(source)
            if folder is not None:
                fresh = read_json(folder / "skills" / "catalog.json", None)
                if save and fresh != read_json(cached, None):
                    write_json(cached, fresh)
                    self.refreshed.append(cached.relative_to(self.copy).as_posix())
                return fresh
        return read_json(cached, None)

    def available(self, fetch: str, save: bool = True) -> dict[str, dict]:
        """Every skill the sources offer, by name. Earlier sources win."""
        found: dict[str, dict] = {}
        for source in self.names:
            catalog = self.catalog(source, fetch, save) or {}
            for entry in catalog.get("skills", []):
                found.setdefault(entry["name"], {**entry, "source": source})
        return found

    def pages(self, fetch: str, save: bool = True) -> dict[str, dict]:
        """The pages offered, by path. Only the first source, Centered itself, supplies
        pages, and only the known pages count."""
        found: dict[str, dict] = {}
        for source in self.names[:1]:
            catalog = self.catalog(source, fetch, save) or {}
            for entry in catalog.get("pages", []):
                if isinstance(entry, dict) and entry.get("path") in PAGES and isinstance(entry.get("digest"), str):
                    found.setdefault(entry["path"], {"path": entry["path"], "source": source, "digest": entry["digest"]})
        return found

    def find(self, name: str) -> dict | None:
        """One skill by name, fetching as few sources as will answer."""
        known = self.available(fetch="missing").get(name)
        if known is not None:
            fresh = self.catalog(known["source"], fetch="yes") or {}
            for entry in fresh.get("skills", []):
                if entry["name"] == name:
                    return {**entry, "source": known["source"]}
        return self.available(fetch="yes").get(name)

    def close(self) -> None:
        shutil.rmtree(self.temp, ignore_errors=True)


class Plugin(Sources):
    """Where a plugin carries the published skills. Its catalog, in the skills
    folder this script is in, stands in for every source's: nothing is fetched or
    saved for it, and no pages are offered. The published skills' history is
    looked for only to keep a copy of the person's own in step."""

    def __init__(self, copy: Path, settings: dict, source: str):
        super().__init__(copy, settings)
        self.source = source
        self.history_names = self.names  # "sources" in settings.md, for testing, or Centered
        self.names = [source]
        self.histories: list[Path] | None = None

    def folder(self, source: str) -> Path | None:
        """The plugin's top: the paths in its catalog start there."""
        return SKILLS.parent if (SKILLS / "catalog.json").is_file() else None

    def catalog(self, source: str, fetch: str, save: bool = True) -> dict | None:
        try:
            found = json.loads((SKILLS / "catalog.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            found = None
        if not isinstance(found, dict):
            if "plugin" not in self.unreachable:
                self.unreachable.append("plugin")
            return None
        return found

    def available(self, fetch: str, save: bool = True) -> dict[str, dict]:
        catalog = self.catalog(self.source, "no") or {}
        return {entry["name"]: {**entry, "source": self.source} for entry in catalog.get("skills", [])
                if isinstance(entry, dict) and isinstance(entry.get("name"), str)}

    def pages(self, fetch: str, save: bool = True) -> dict[str, dict]:
        return {}  # no pages are kept beside a plugin

    def find(self, name: str) -> dict | None:
        return self.available("no").get(name)

    def published(self, name: str, wanted: str, fetch: bool) -> dict[str, bytes] | None:
        """A published skill as it was, by its fingerprint: from the plugin's own
        history when git keeps one, then from its source's, cloned when fetch."""
        if self.histories is None:
            self.histories = [SKILLS.parent]
            for source in self.history_names:
                local = Path(source).expanduser()
                local = local if local.is_absolute() else self.copy / local
                if local.is_dir():
                    self.histories.append(local)
                elif fetch:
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


def read_only(folder: Path) -> None:
    """Take away write permission from every file under a skill's folder."""
    for path in folder.rglob("*"):
        if path.is_file() and not path.is_symlink():
            try:
                path.chmod(path.stat().st_mode & ~0o222)
            except OSError:
                pass


def clear(folder: Path) -> None:
    """Remove a folder, read-only files included."""

    def retry(function, path, _error):
        os.chmod(path, 0o700)
        function(path)

    if folder.exists():
        handler = {"onexc": retry} if sys.version_info >= (3, 12) else {"onerror": retry}
        shutil.rmtree(folder, **handler)


def install(copy: Path, sources: Sources, entry: dict) -> str | None:
    """Copy one skill from its source into the copy. Returns a reason if refused."""
    folder = sources.folder(entry["source"])
    if folder is None:
        return "its source could not be reached"
    origin = folder / entry["path"]
    if not origin.is_dir():
        return "its source lists it but does not hold it"
    if digest(origin) != entry["digest"]:
        return "its files do not match the fingerprint in its source's catalog"
    target = copy / "skills" / entry["name"]
    staged = target.with_name(target.name + ".incoming")
    clear(staged)
    for path in skill_files(origin):
        destination = staged / path.relative_to(origin)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, destination)
    clear(target)
    staged.rename(target)
    read_only(target)
    return None


def manifest_entry(entry: dict) -> dict:
    return {key: entry[key] for key in ("name", "type", "version", "source", "digest")}


SETTING_LISTS = ("sources", "checkup_on", "nudges_without")


def read_settings(copy: Path) -> dict:
    """The person's choices: the 'key: value' lines of settings.md."""
    page = copy / "settings.md"
    if not page.is_file():
        return {}
    found = {}
    for line in page.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^([a-z_]+):[ \t]*(.*)$", line)
        if not match or not match.group(2).strip():
            continue
        key, value = match.group(1), match.group(2).strip()
        found[key] = [part.strip() for part in value.split(",") if part.strip()] if key in SETTING_LISTS else value
    return found


# The one-time move of a copy that holds Centered's skills itself to one beside
# a plugin that carries them. These are the person's, or git's, and stay as
# they are, whatever they hold.
THEIRS = ("records", "outbox", "reports", "set-aside")
THEIRS_FILES = ("settings.md", "manifest.json", "trying.md", ".gitignore", ".gitattributes")
# Pages a new repository may start with, so they may be the person's own: taken
# out only when they are Centered's as the copy began, or as the plugin has them.
STARTED_WITH = ("README", "README.md", "LICENSE", "LICENSE.md", "LICENSE.txt")
SHOWN = 10  # the most files named in a refusal


def git_out(where: Path, *args: str) -> str | None:
    done = subprocess.run(["git", *args], cwd=where, capture_output=True)
    return done.stdout.decode("utf-8", "surrogateescape") if done.returncode == 0 else None


def tree(copy: Path, commit: str) -> dict[str, str]:
    """The files of a commit, by path, with the id of each one's contents."""
    found = {}
    for line in (git_out(copy, "ls-tree", "-r", "-z", commit) or "").split("\0"):
        info, _, path = line.partition("\t")
        parts = info.split()
        if path and len(parts) == 3 and parts[1] == "blob":
            found[path] = parts[2]
    return found


def blob_ids(data: bytes, algorithm: str) -> set[str]:
    """The ids git gives these contents, with Windows line endings or without."""
    return {hashlib.new(algorithm, b"blob %d\0" % len(each) + each).hexdigest()
            for each in {data, data.replace(b"\r\n", b"\n")}}


def load(name: str, path: Path):
    """A script of another published skill, as a module, or None."""
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module  # a dataclass looks its module up
        spec.loader.exec_module(module)
        return module
    except Exception:  # a script that cannot be read is no script
        sys.modules.pop(name, None)
        return None


def in_use(copy: Path, installed: dict, manifest: dict) -> set[str]:
    """The skills this copy has used: named on the Skill: line of a commit,
    keeping records in a folder of their name, named by a skill of the
    person's own, or with a one-time move waiting."""
    used = set(re.findall(r"(?m)^Skill:[ \t]*([a-z0-9]+(?:-[a-z0-9]+)*)", git_out(copy, "log", "--format=%B") or ""))
    used |= {name[: -len(COPY_ENDING)] for name in used if name.endswith(COPY_ENDING)}
    interests = copy / "records" / "interests"
    if interests.is_dir():
        used |= {path.name for path in interests.iterdir() if path.is_dir()}
    for name, entry in installed.items():
        if entry.get("type") != "user":
            continue
        if isinstance(entry.get("copy_of"), dict):
            used.add(str(entry["copy_of"].get("name")))
        if isinstance(entry.get("apart_from"), str):
            used.add(entry["apart_from"])
        page = copy / "skills" / name / "SKILL.md"
        head = page.read_text(encoding="utf-8", errors="replace").partition("\n---\n")[0] if page.is_file() else ""
        for field in ("centered-overrides", "centered-enhances"):
            said = " ".join(re.findall(rf"(?m)^[ \t]+{field}:[ \t]*(.*)$", head))
            used.update(re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", said))
    for move in manifest.get("moves", []):
        if isinstance(move, dict) and isinstance(move.get("skill"), str):
            used.add(move["skill"])
    return used


# The commands a copy holds, so that a person or an assistant can call a skill
# by its name. Claude Code reads commands from .claude/commands/, and those in
# Centered's folder there are /centered:NAME, as the plugin's own skills are.
# Most other apps read skills from .agents/skills/, where each is /NAME, $NAME
# or @NAME, as the app has it. Both are written from manifest.json, and each
# file says at its top that Centered wrote it, and which skill it leads to.
COMMANDS = ".claude/commands/centered"
POINTERS = ".agents/skills"
COMMAND_MARK = "centered-command"
COMMAND_FOLDERS = (COMMANDS, ".claude/commands", ".claude", POINTERS, ".agents")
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
        text = page.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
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


def commands_wanted(copy: Path, manifest: dict) -> dict[str, dict]:
    """The skills that can be called by name in this copy: for each name, the
    skill whose SKILL.md is followed, whether it is one of the person's own,
    and what it is for.

    In a copy that holds Centered's skills, each skill it lists has a command.
    Beside a plugin, the app lists the plugin's core and method skills
    already, so only the interest and shared skills on the list have one, and
    the person's own skills. A skill of theirs used in place of a published
    one is called by that one's name, when that one has a command here. A
    preference has none, and nor has a skill meant to stand in for one of the
    skills that are only ever used as published, which is never used. "found"
    says whether the skill's page is there to read: beside a plugin that, as
    it is installed, has an interest skill's page in neither place, it is
    not."""
    beside = isinstance(manifest.get("plugin"), dict)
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
    wanted = {}
    for name, entry in sorted(entries.items()):
        if entry.get("type") in PUBLISHED_TYPES and (not beside or entry.get("type") in WHEN_WANTED):
            wanted[name] = standing_in.get(name, name)
    for name in sorted(own):
        if name not in never_used and name not in wanted.values():
            wanted.setdefault(name, name)
    commands = {}
    for name, skill in wanted.items():
        page = plugins_page(skill) if beside else copy / "skills" / skill / "SKILL.md"
        said = own[skill] if skill in own else said_at_top(page)
        about = said.get("description") or f"Centered's {name} skill."
        if len(about) > LONGEST_DESCRIPTION:
            about = about[: LONGEST_DESCRIPTION - 3].rsplit(" ", 1)[0] + "..."
        commands[name] = {"skill": skill, "own": skill in own, "about": about, "found": skill in own or page.is_file()}
    return commands


def leads_to(name: str, command: dict, beside: bool) -> str:
    """What a command asks for: the skill it leads to, read and followed."""
    skill = command["skill"]
    if not command["own"]:
        where = "in Centered's plugin, which carries Centered's skills" if beside else "from the top of this copy"
        return f"Use Centered's `{name}` skill now. Read `skills/{skill}/SKILL.md` {where}, and follow it"
    if skill != name:
        return (f"Use Centered's `{name}` skill now: the person's own `{skill}` is used in its place. "
                f"Read `skills/{skill}/SKILL.md` from the top of this copy, and follow it")
    return (f"Use `{name}`, a skill of the person's own, now. Read `skills/{name}/SKILL.md` from the top of "
            "this copy, and follow it")


def or_else(command: dict, beside: bool) -> str:
    """Where the same page is when the app has left it out of the plugin. Said
    in every command of such a skill, whether or not this app has: a copy can
    be used from two apps, and its commands are the same in both."""
    if command["own"] or not beside:
        return ""
    skill = command["skill"]
    return (f" Where your app has left that page out, it is `{AGAIN}/{skill}.md` in the plugin, and the skill's "
            f"other files are in `skills/{skill}`.")


def command_files(copy: Path, manifest: dict) -> dict[str, str]:
    """Each file of the commands this copy should hold, by its path in the
    copy: a command for Claude Code, with the first sentence of what the skill
    is for, and a skill for the apps that read .agents/skills, with the whole
    of it, since they decide from it when a skill applies."""
    beside = isinstance(manifest.get("plugin"), dict)
    files = {}
    for name, command in commands_wanted(copy, manifest).items():
        mark = f"metadata:\n  {COMMAND_MARK}: {json.dumps(command['skill'])}\n"
        files[f"{COMMANDS}/{name}.md"] = (
            f"---\ndescription: {json.dumps(first_sentence(command['about']), ensure_ascii=False)}\n{mark}---\n\n"
            f"{leads_to(name, command, beside)}, with whatever the person gave with this command."
            f"{or_else(command, beside)}\n")
        files[f"{POINTERS}/{name}/SKILL.md"] = (
            f"---\nname: {name}\ndescription: {json.dumps(command['about'], ensure_ascii=False)}\n{mark}---\n\n"
            f"{leads_to(name, command, beside)}.{or_else(command, beside)}\n")
    return files


def within(copy: Path, path: Path) -> bool:
    """Whether a path is in the copy, wherever a link on the way leads."""
    inside, folder = copy.resolve(), path.parent.resolve()
    return folder == inside or inside in folder.parents


def written_by_centered(path: Path) -> bool:
    """Whether a file is one of the commands Centered writes: it says so at its top."""
    if path.is_symlink() or not path.is_file():
        return False
    try:
        top = path.read_text(encoding="utf-8").partition("\n---")[0]
    except (OSError, UnicodeDecodeError):
        return False
    return bool(re.search(rf"(?m)^[ \t]+{COMMAND_MARK}:", top))


def write_commands(copy: Path, manifest: dict, change: bool = True) -> dict[str, list[str]]:
    """Make the commands in the copy what manifest.json says: write those that
    are missing or out of date, and take away those Centered wrote that are
    not wanted now. A file by the same name that Centered did not write is
    left as it is, and listed under "left". The command of a skill whose
    page cannot be found is left as it is too, and listed nowhere: what it
    would be written from is not there to read. One is written for it only
    where there is none. With change False, only say what would change."""
    wanted = command_files(copy, manifest)
    unread = {shown for name, command in commands_wanted(copy, manifest).items() if not command["found"]
              for shown in (f"{COMMANDS}/{name}.md", f"{POINTERS}/{name}/SKILL.md")}
    done: dict[str, list[str]] = {"written": [], "removed": [], "left": []}
    found = sorted((copy / COMMANDS).glob("*.md")) + sorted((copy / POINTERS).glob("*/SKILL.md"))
    for path in found:
        shown = path.relative_to(copy).as_posix()
        if shown in wanted or not within(copy, path) or not written_by_centered(path):
            continue
        done["removed"].append(shown)
        if change:
            path.unlink()
            if path.parent.parent == copy / POINTERS:
                try:
                    path.parent.rmdir()
                except OSError:
                    pass  # something else is in it, and stays
    for shown, text in sorted(wanted.items()):
        path = copy / shown
        if path.is_symlink() or (path.exists() and not written_by_centered(path)) or not within(copy, path):
            done["left"].append(shown)
            continue
        if path.is_file() and (shown in unread or path.read_text(encoding="utf-8") == text):
            continue
        done["written"].append(shown)
        if change:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    if change:
        for folder in COMMAND_FOLDERS:
            where = copy / folder
            if where.is_dir() and not where.is_symlink() and not any(where.iterdir()):
                where.rmdir()
    return done


def what_changed(done: dict[str, list[str]]) -> dict[str, list[str]]:
    return {key: paths for key, paths in done.items() if paths}


def to_plugin(copy: Path, manifest: dict, settings: dict, attested: bool) -> tuple[dict, int]:
    """Move a copy that holds Centered's skills itself to one beside the plugin
    this script is in. Returns what to print, and the exit code."""

    def refuse(reason: str, why: str, **more) -> tuple[dict, int]:
        return {"refused": reason, "why": why, **more}, 5

    if isinstance(manifest.get("plugin"), dict):
        return refuse("beside_a_plugin", "A plugin carries this copy's skills already. There is nothing to move.")
    try:
        catalog = json.loads((SKILLS / "catalog.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        catalog = None
    setup = load("centered_setup_copy", SKILLS / "centered-setup" / "scripts" / "setup_copy.py")
    sync = load("centered_sync_copy", SKILLS / "plain-text-records" / "scripts" / "sync_copy.py")
    here, plugin = copy.resolve(), SKILLS.parent.resolve()
    if (not isinstance(catalog, dict) or setup is None or sync is None
            or here == plugin or here in plugin.parents or plugin in here.parents):
        return refuse("not_the_plugin", "Run this by the path of the plugin that is to carry Centered's skills: "
                                        "this script is not in one, or the plugin could not be read.")

    found = setup.look(copy, plugin=True)
    kind, recorded = found.get("kind"), settings.get("privacy")
    # Where it cannot be found out now, what was found or said before stands: the copy is kept
    # where it was, and what is settled is not asked again.
    privacy = ("checked" if kind == "private" else
               recorded if kind == "unknown" and recorded in ("checked", "attested") else
               "attested" if kind == "unknown" and attested else None)
    if privacy is None:
        return refuse("not_private", str(found.get("why") or ""), kind=kind, github=bool(found.get("github")))
    status = git_out(copy, "status", "--porcelain", "-z", "--untracked-files=all")
    waiting = [entry[3:] for entry in (status or "").split("\0") if len(entry) > 3]
    if status is None or waiting:
        return refuse("not_committed", "Not everything here is committed yet.", files=waiting[:SHOWN])
    if (git_out(copy, "rev-parse", "--is-shallow-repository") or "").strip() == "true":
        # What came with the copy, and what it has used, are known from its whole history.
        return refuse("not_whole", "Only part of this copy's history is here. Fetch the rest first, with "
                                   "git fetch --unshallow.")

    # What the list holds beside the plugin: each core and method skill it
    # carries, and the interest and shared skills this copy has used.
    source = str(catalog.get("repository") or DEFAULT_SOURCES[0])
    offered = {entry["name"]: {**entry, "source": source} for entry in catalog.get("skills", [])
               if isinstance(entry, dict) and isinstance(entry.get("name"), str) and entry.get("type") in PUBLISHED_TYPES}
    installed = {entry["name"]: entry for entry in manifest.get("skills", [])
                 if isinstance(entry, dict) and isinstance(entry.get("name"), str)}
    published = {name: entry for name, entry in installed.items() if entry.get("type") in PUBLISHED_TYPES}
    removed = {name for name in manifest.get("removed", []) if isinstance(name, str)}
    used = in_use(copy, installed, manifest)
    listed, older, behind = {}, [], []
    for name, entry in sorted(offered.items()):
        if name in removed or (entry["type"] in WHEN_WANTED and name not in used):
            continue
        if name not in published and (name in installed or (copy / "skills" / name).exists()):
            continue  # a skill or folder of the person's own has this name, and keeps it
        listed[name] = manifest_entry(entry)
        had = published.get(name)
        if had is not None and version_key(entry["version"]) < version_key(str(had.get("version"))):
            change = {"name": name, "here": had.get("version"), "plugin": entry["version"]}
            (older if version_key(entry["version"])[0] < version_key(str(had.get("version")))[0] else behind).append(change)
    if older:
        return refuse("older", "The plugin carries an older version of skills this copy uses, and their records may "
                               "be kept differently now. Nothing was moved.", skills=older)

    algorithm = (git_out(copy, "rev-parse", "--show-object-format") or "sha1").strip() or "sha1"
    head = tree(copy, "HEAD")
    # Centered's files as the copy began: its first commit, and the commit
    # before each that put manifest.json in, when it was set up.
    firsts = (git_out(copy, "rev-list", "--max-parents=0", "HEAD") or "").split()
    began = [tree(copy, commit) for commit in firsts]
    before_setup = [tree(copy, parents.split()[0]) for parents in
                    (git_out(copy, "log", "--diff-filter=A", "--format=%P", "--", "manifest.json") or "").splitlines()
                    if parents.split()]

    def centered_had(path: str) -> bool:
        """Whether a file is as Centered had it when the copy began, or as the plugin has it."""
        blob = head.get(path)
        theirs_maybe = path.split("/", 1)[0] in STARTED_WITH
        if blob is None:
            return False
        if any(each.get(path) == blob for each in began + ([] if theirs_maybe else before_setup)):
            return True
        kept_by_plugin = SKILLS.parent / path
        return kept_by_plugin.is_file() and blob in blob_ids(kept_by_plugin.read_bytes(), algorithm)

    gone, set_aside_now, kept = [], [], []

    def take_out(path: str) -> None:
        target = copy / path
        try:
            target.chmod(target.stat().st_mode | 0o200)
        except OSError:
            pass
        try:
            target.unlink()
        except FileNotFoundError:
            return
        gone.append(path)

    # Centered's skills: each changed by hand is set aside first.
    for name, entry in sorted(published.items()):
        folder = copy / "skills" / name
        if not NAME.match(name) or not folder.is_dir():
            continue
        files, wanted = contents(folder), str(entry.get("digest"))
        if fingerprint(files) != wanted:
            before, against = published_before(copy, name, wanted), f"{name} {entry.get('version')} as published"
            carried = contents(SKILLS / name) if (SKILLS / name).is_dir() else None
            if before is None and carried is not None and fingerprint(carried) == wanted:
                before = carried
            if before is None:
                before = published_before(SKILLS.parent, name, wanted)
            if before is None and carried is not None:
                before, against = carried, f"{name} {offered.get(name, {}).get('version')} as the plugin carries it"
            if before is None:
                before, against = {}, "nothing: the plugin does not carry it"
            set_aside_now.append(set_aside(copy, name, str(entry.get("version")), against, before, files, moving=True))
        gone.extend(path for path in head if path.startswith(f"skills/{name}/"))
        clear(folder)

    # The pages an assistant read first in this copy: the plugin's are read now.
    held = {page["path"]: page for page in manifest.get("pages", []) if isinstance(page, dict)}
    for path in PAGES:
        page = copy / path
        if not page.is_file():
            continue
        data = page.read_bytes()
        noted = held.get(path, {}).get("digest")
        if not (page_digest(data) == noted or centered_had(path)):
            before = page_before(copy, path, str(noted)) if noted else None
            if before is None:
                at_first = next((each[path] for each in began if path in each), None)
                shown = subprocess.run(["git", "cat-file", "blob", at_first], cwd=copy, capture_output=True) \
                    if at_first else None
                before = shown.stdout if shown is not None and shown.returncode == 0 else None
            if before is None and (SKILLS.parent / path).is_file():
                before = (SKILLS.parent / path).read_bytes()
            set_aside_now.append(set_page_aside(copy, path, before or b"", data, moving=True))
        take_out(path)

    # Centered's lists of the skills it publishes: the plugin's own list serves now.
    lists = {f"catalogs/{short_name(source)}.json" for source in [*DEFAULT_SOURCES, *(settings.get("sources") or [])]}
    lists |= {f"catalogs/{former}.json" for former in FORMER_SOURCES}
    for path in sorted(lists):
        take_out(path)

    # Everything else of Centered's that came with the copy.
    for path in sorted(head):
        top = path.split("/", 1)[0]
        if top in THEIRS or path in THEIRS_FILES or path in PAGES or path in lists or path in gone:
            continue
        if top == "skills" and path.count("/") >= 2 and path.split("/")[1] in installed:
            continue  # one of the person's own skills
        if top == "catalogs":
            continue  # what the platform offers, noted by native-skill-discovery
        if path.startswith((COMMANDS + "/", POINTERS + "/")) and written_by_centered(copy / path):
            continue  # written again below, from the list beside the plugin
        if centered_had(path):
            take_out(path)
        elif (copy / path).exists():
            kept.append(path)

    # Folders left empty, but for what git ignores and the system leaves behind.
    for folder in sorted({parent for path in gone for parent in Path(path).parents if parent != Path(".")},
                         key=lambda each: len(each.parts), reverse=True):
        where = copy / folder
        if not where.is_dir():
            continue
        for leftover in where.iterdir():
            if leftover.name == "__pycache__" and leftover.is_dir():
                clear(leftover)
            elif leftover.name == ".DS_Store" and leftover.is_file():
                leftover.unlink()
        try:
            where.rmdir()
        except OSError:
            pass

    # The list, then the settings page, then the commit check.
    own_entries = {name: entry for name, entry in installed.items() if name not in published}
    moved = {key: manifest[key] for key in ("manifest_version", "accepted") if key in manifest}
    moved["plugin"] = setup.plugin_entry(source)
    moved["skills"] = sorted({**listed, **own_entries}.values(), key=lambda entry: entry["name"])
    moved.update({key: value for key, value in manifest.items() if key not in {*moved, "pages"}})
    write_json(copy / "manifest.json", moved)

    page = copy / "settings.md"
    if page.is_file():
        text = page.read_text(encoding="utf-8")
        part = re.compile(r"(?ms)^## Shall skills keep themselves up to date\?[ \t]*\n.*?^updates:[^\n]*(?:\n|\Z)")
        changed, count = part.subn(setup.PLUGIN_UPDATES_PART.lstrip("\n"), text, count=1)
        if not count:
            changed = re.sub(r"(?m)^updates:[^\n]*(?:\n|\Z)", "", text, count=1)
        if changed != text:
            page.write_text(changed, encoding="utf-8")
    if read_settings(copy).get("privacy") != privacy:
        setup.write_setting(copy, "privacy", privacy)
    sync.keep_hook(copy)
    commands = what_changed(write_commands(copy, moved))

    def shown(paths: list[str]) -> list[str]:
        """Paths, a whole folder named once when all of it went."""
        groups: dict[str, list[str]] = {}
        for path in paths:
            parts = path.split("/")
            groups.setdefault("/".join(parts[:2]) if parts[0] == "skills" and len(parts) > 2 else parts[0],
                              []).append(path)
        named = []
        for key, members in groups.items():
            under = [path for path in head if path.startswith(key + "/")]
            if members == [key]:
                named.append(key)
            elif under and set(under) <= set(members):
                named.append(key + "/")
            else:
                named.extend(members)
        return sorted(named)

    return {
        "moved": True,
        "plugin": moved["plugin"],
        "kind": kind,
        "privacy": privacy,
        "github": bool(found.get("github")),
        "listed": [entry["name"] for entry in moved["skills"]],
        "removed": shown(gone),
        "set_aside": set_aside_now,
        "kept": kept,
        "withdrawn": sorted(name for name in published if name not in offered),
        "when_wanted": sorted(name for name in published if name in offered and name not in listed
                              and name not in removed),
        "plugin_behind": behind,
        **({"commands": commands} if commands else {}),
        **({"updates_were": settings["updates"]} if settings.get("updates") else {}),
    }, 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keep the skills in a personal Centered copy in step with their sources.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["list", "check", "update", "add", "remove", "copy", "drop", "offer", "own", "moved",
                                           "to-plugin", "commands"])
    parser.add_argument("names", nargs="*", help="skill names, where the action takes them")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    parser.add_argument("--again", action="store_true",
                        help="offer: write it again, though it was offered as it is now")
    parser.add_argument("--why", default="", help="offer: a sentence or two on what the change is for")
    parser.add_argument("--type", default="interest", choices=["core", "interest", "shared"],
                        help="offer, for a skill of the person's own: the kind it is offered as")
    parser.add_argument("--attested", action="store_true",
                        help="to-plugin: the person has said plainly that the repository is private and secure")
    args = parser.parse_args()
    if args.action in {"add", "remove", "copy", "drop"} and len(args.names) != 1:
        say(f"{args.action} takes exactly one skill name.")
        return 2
    if args.action == "offer" and not args.names:
        say("offer takes a skill name, or several skills of the person's own to offer together.")
        return 2
    if args.action == "moved" and not args.names:
        say("moved takes the offer id, or the skill, whose one-time move was made.")
        return 2
    if args.action == "to-plugin" and args.names:
        say("to-plugin takes no skill names: it moves the whole copy.")
        return 2
    if args.action == "commands" and args.names:
        say("commands takes no skill names: it writes the commands for every skill on the list.")
        return 2

    copy = find_copy(args.copy.resolve())
    if copy is None:
        say("No manifest.json found: this is not a set-up personal copy.")
        return 1
    manifest = read_json(copy / "manifest.json", {})
    settings = read_settings(copy)
    if args.action == "to-plugin":
        moved, code = to_plugin(copy, manifest, settings, args.attested)
        print(json.dumps(moved, indent=2, ensure_ascii=False))
        return code
    if args.action == "commands":
        print(json.dumps({"commands": what_changed(write_commands(copy, manifest))}, indent=2, ensure_ascii=False))
        return 0
    updates_on = settings.get("updates", "on") == "on"
    installed = {entry["name"]: entry for entry in manifest.get("skills", [])}
    # Published skills the person asked to have removed. An update does not bring one back.
    removed = {name for name in manifest.get("removed", []) if isinstance(name, str)}
    # Where a plugin carries the published skills, the copy holds none of them.
    beside = isinstance(manifest.get("plugin"), dict)
    sources = (Plugin(copy, settings, str(manifest["plugin"].get("source") or DEFAULT_SOURCES[0])) if beside
               else Sources(copy, settings))
    result: dict = {"updates": "on" if updates_on else "off"}
    code = 0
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
        """Where a published skill's files are: in the copy, or in the plugin."""
        return SKILLS / name if beside else copy / "skills" / name

    def published_at(name: str, wanted: str) -> dict[str, bytes] | None:
        """A published skill as it was, by its fingerprint."""
        found = published_before(copy, name, wanted)
        if found is None and beside:
            found = sources.published(name, wanted, fetch=updates_on)
        return found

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
            available = sources.available(fetch="missing" if updates_on else "no")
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
            else:
                if not beside:  # beside a plugin, a folder by this name is not Centered's
                    clear(copy / "skills" / name)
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
                reason = "it is not a published skill in this copy"
            elif name in KEPT_AS_PUBLISHED:
                reason = ("it keeps this copy private and in step, so it is only ever used as published; "
                          "a change to it can be described and offered, never run from a copy")
            elif own in installed or (copy / "skills" / own).exists():
                reason = f"a skill named {own} is already here, and it is not a copy of {name}"
            elif beside and (not here.is_dir() or digest(here) != entry.get("digest")):
                reason = "the plugin carries another version than manifest.json notes; run update first"
            elif not here.is_dir() or digest(here) != entry.get("digest"):
                reason = "it was changed by hand in this copy; run update first, which keeps that change and puts it back"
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
            available = {} if pref else sources.available(fetch="yes" if updates_on else "missing")
            not_yet = {} if pref else not_yet_addressed(copy, installed, available, args.names, updates_on or beside,
                                                        args.again)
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
                folder = sources.folder(latest["source"]) if updates_on or beside else None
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
            result["own"] = own_skills(copy, installed, sources.available(fetch="missing"), beside)

        elif args.action == "moved":
            moves = [m for m in manifest.get("moves", []) if isinstance(m, dict)]
            left_over = [m for m in moves if not {m.get("offer"), m.get("skill"), m.get("from")} & set(args.names)]
            if len(left_over) == len(moves):
                result["refused"] = {args.names[0]: "no one-time move is waiting for it"}
                code = 5
            else:
                result["moved"] = [m for m in moves if m not in left_over]
                if left_over:
                    manifest["moves"] = left_over
                else:
                    manifest.pop("moves", None)
                save_manifest()

        elif not updates_on and not beside and args.action in {"update", "add"}:
            say("Updates are turned off in settings.md. Nothing was fetched or changed.")
            code = 4

        elif args.action == "add":
            name = args.names[0]
            if name in installed:
                result["already_installed"] = [name]
            else:
                entry = sources.find(name)
                if entry is None:
                    result["refused"] = {name: "no source offers a skill with this name"}
                    code = 3 if sources.unreachable else 6
                elif entry["type"] not in PUBLISHED_TYPES:
                    result["refused"] = {name: "it is not a published skill"}
                    code = 5
                else:
                    if beside:  # the plugin carries it: it goes back on the list
                        reason = ("a folder with this name is already here, and it is not from Centered"
                                  if (copy / "skills" / name).exists() else None)
                        if reason is None and not plugins_page(name).is_file():
                            reason = "the plugin as installed here does not carry its instructions"
                            say(f"The plugin as installed here does not carry the instructions for {name}, so "
                                f"{name} cannot be added in this copy yet. Nothing was changed.")
                    else:
                        reason = install(copy, sources, entry)
                    if reason:
                        result["refused"] = {name: reason}
                        code = 5
                    else:
                        installed[name] = manifest_entry(entry)
                        removed.discard(name)
                        save_manifest()
                        result["added"] = [
                            {**{k: entry[k] for k in ("name", "type", "version", "source")},
                             **({"read": str(plugins_page(name))} if beside else {})}
                        ]

        elif beside and sources.catalog(sources.source, "no") is None:  # check, update
            say("The plugin's catalog could not be read. Nothing was changed.")
            code = 3

        else:  # check, update
            apply = args.action == "update"
            available = sources.available(fetch="yes" if updates_on else "no", save=apply)
            wanted = set(args.names) or set(installed)
            newer, changed_here, withdrawn, updated, refused, put_back = [], [], [], [], {}, []
            moved, added, new, settled = [], [], [], False
            # Beside a plugin: the plugin's own version, when it gives one.
            given, plugin_change = plugin_given() if beside else {}, None
            if given.get("version") and given["version"] != manifest["plugin"].get("version") and not args.names:
                plugin_change = {"from": manifest["plugin"].get("version"), "to": given["version"]}
                if apply:
                    manifest["plugin"]["version"] = given["version"]
                    settled = True

            # A skill listed both as installed and as removed, which can happen when a
            # copy is used from two places: its folder says which is true.
            for name in sorted(removed & set(installed)):
                if not apply:
                    continue
                if (copy / "skills" / name).is_dir() or (beside and name in available):
                    removed.discard(name)
                else:
                    del installed[name]
                    wanted.discard(name)
                settled = True
            for name in sorted(wanted):
                entry = installed.get(name)
                if entry is None or entry["type"] not in PUBLISHED_TYPES:
                    continue
                if beside:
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
                    continue
                here = copy / "skills" / name
                edited = not here.is_dir() or digest(here) != entry.get("digest")
                if edited:
                    changed_here.append(name)
                offered = available.get(name)
                if offered is None:
                    if short_name(entry["source"]) in {short_name(s) for s in sources.names}:
                        if sources.cached(entry["source"]).is_file():
                            withdrawn.append(name)
                is_newer = offered is not None and version_key(offered["version"]) > version_key(entry["version"])
                change = None
                if is_newer:
                    change = {
                        "name": name,
                        "from": entry["version"],
                        "to": offered["version"],
                        "major": version_key(offered["version"])[0] > version_key(entry["version"])[0],
                    }
                    newer.append(change)
                if (apply and not edited and not is_newer and offered is not None
                        and short_name(offered["source"]) != short_name(entry["source"])
                        and offered["digest"] == entry.get("digest")):
                    # The same skill, published from another place now.
                    entry["source"] = offered["source"]
                    moved.append(name)
                if not apply or not (edited or is_newer):
                    continue
                changed = contents(here) if edited and here.is_dir() else None
                before = published_before(copy, name, entry.get("digest", "")) if edited else None
                if is_newer:
                    reason = install(copy, sources, offered)
                    if reason:
                        refused[name] = reason
                        continue
                    installed[name] = manifest_entry(offered)
                    updated.append(change)
                elif before is not None:
                    put_files(here, before)
                elif offered is not None and offered["digest"] == entry.get("digest"):
                    if install(copy, sources, offered):
                        continue
                else:
                    continue
                if edited:
                    now = installed[name]
                    kept = None
                    if changed is not None:
                        against = f"{name} {entry['version']} as published"
                        if before is None:
                            before = contents(here)
                            against = f"{name} {now['version']} as published"
                        kept = set_aside(copy, name, entry["version"], against, before, changed)
                    put_back.append({"name": name, "version": now["version"], "kept": kept})
                    changed_here.remove(name)
            dropped = [e.pop("held") for e in installed.values() if "held" in e]

            # Skills published since this copy last looked, when no particular skill
            # was asked for. One the person had removed stays away.
            if not args.names:
                for name, offered in sorted(available.items()):
                    if name in installed or name in removed or offered["type"] not in PUBLISHED_TYPES:
                        continue
                    if beside and offered["type"] in WHEN_WANTED:  # it joins the list when wanted
                        continue
                    arrival = {k: offered[k] for k in ("name", "type", "version")}
                    new.append(arrival)
                    if not apply:
                        continue
                    if (copy / "skills" / name).exists():
                        refused[name] = "a folder with this name is already here, and it is not from Centered"
                        continue
                    reason = None if beside else install(copy, sources, offered)  # a plugin's is there already
                    if reason:
                        refused[name] = reason
                        continue
                    installed[name] = manifest_entry(offered)
                    added.append(arrival)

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
                    if (beside and entry is None and carried is not None and carried["type"] in WHEN_WANTED
                            and name not in removed and not (copy / "skills" / name).exists() and folder.is_dir()
                            and (not args.names or {name, own} & set(args.names))):
                        # The plugin carries a skill under the name theirs was offered as. It joins the
                        # list now, as "add" puts one there, just as it arrives in a copy of the template.
                        entry = installed[name] = manifest_entry(carried)
                        added.append({k: carried[k] for k in ("name", "type", "version")})
                    if (entry is not None and entry["type"] in PUBLISHED_TYPES and folder.is_dir()
                            and (not args.names or {name, own} & set(args.names))):
                        if (mark.get("id") in available.get(name, {}).get("taken_in", [])
                                and entry.get("digest") == available[name].get("digest")
                                and digest(folder) == mark.get("digest")):
                            note_move(copy, manifest, own, name, str(mark["id"]), published_dir(name).parent.parent)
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
                    if apply:  # removed in another place the copy is used from
                        del installed[own]
                        settled = True
                    continue
                entry = installed.get(name)
                here = published_dir(name)
                if entry is None or entry["type"] not in PUBLISHED_TYPES or not here.is_dir():
                    continue
                published = contents(here)
                # Beside a plugin, before "update" has noted it, the plugin may carry a newer version.
                expected = available.get(name, entry) if beside and not apply else entry
                if fingerprint(published) != expected.get("digest"):
                    continue  # changed by hand and not yet put back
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

            # Lists kept for the two repositories that skills used to come from.
            stale = []
            if apply and not args.names and not sources.unreachable and not beside:
                current = {short_name(source) for source in sources.names}
                for former in FORMER_SOURCES:
                    kept = copy / "catalogs" / f"{former}.json"
                    if former not in current and kept.is_file():
                        kept.unlink()
                        stale.append(kept.relative_to(copy).as_posix())

            # The pages at the top of the copy, when no particular skill was asked for.
            pages_newer, pages_changed, pages_updated, pages_put_back, noted = [], [], [], [], False
            if not args.names and not beside:  # no pages are kept beside a plugin
                held = {p["path"]: p for p in manifest.get("pages", []) if isinstance(p, dict) and p.get("path") in PAGES}
                offers = sources.pages(fetch="yes" if updates_on else "no", save=apply)
                for path in sorted(set(held) | set(offers)):
                    entry, offered, here = held.get(path), offers.get(path), copy / path
                    current = page_digest(here.read_bytes()) if here.is_file() else None
                    edited = entry is not None and current != entry["digest"]
                    wanted = offered["digest"] if offered else None
                    is_newer = wanted is not None and wanted != (entry["digest"] if entry else current)
                    if edited:
                        pages_changed.append(path)
                    if is_newer:
                        pages_newer.append(path)
                    if not apply:
                        continue
                    if entry is None and wanted is not None and current == wanted:
                        held[path], noted = offered, True  # already as published: only note it
                        continue
                    if not (edited or is_newer):
                        continue
                    changed = here.read_bytes() if edited and here.is_file() else None
                    before = page_before(copy, path, entry["digest"]) if edited else None
                    fresh = None
                    if offered is not None and (is_newer or before is None):
                        folder = sources.folder(offered["source"])
                        origin = folder / path if folder is not None else None
                        if origin is not None and origin.is_file() and page_digest(origin.read_bytes()) == wanted:
                            fresh = origin.read_bytes()
                    if is_newer and fresh is not None:
                        put_page(copy, path, fresh)
                        held[path], noted = offered, True
                        pages_updated.append(path)
                    elif is_newer:
                        refused[path] = "its source lists it but could not supply it"
                        continue
                    elif before is not None:
                        put_page(copy, path, before)
                    elif fresh is not None:
                        put_page(copy, path, fresh)
                    else:
                        continue
                    if edited:
                        kept = None
                        if changed is not None:
                            kept = set_page_aside(copy, path, before if before is not None else fresh, changed)
                        pages_put_back.append({"path": path, "kept": kept})
                        pages_changed.remove(path)
                if noted:
                    manifest["pages"] = [held[path] for path in sorted(held)]
            if updated or dropped or noted or moved or added or settled:
                save_manifest()
            if apply:
                result["updated"] = updated
            else:
                result["newer_available"] = newer
            if not args.names:
                result["added" if apply else "new_available"] = added if apply else new
            if plugin_change:
                result["plugin_updated" if apply else "plugin_newer"] = plugin_change
            if moved:
                result["source_changed"] = moved
            if stale:
                result["catalogs_removed"] = stale
            result["changed_here"] = changed_here
            result["withdrawn"] = withdrawn
            if apply:
                for key, found in (("copies_dropped", let_go), ("copies_in_step", in_step),
                                   ("copies_clashed", clashed), ("copies_left", left)):
                    if found:
                        result[key] = found
            elif behind:
                result["copies_behind"] = behind
            if not args.names and not beside:
                result["pages_updated" if apply else "pages_newer"] = pages_updated if apply else pages_newer
                result["pages_changed_here"] = pages_changed
            if apply:
                result["put_back"] = put_back
                if not args.names and not beside:
                    result["pages_put_back"] = pages_put_back
                if refused:
                    result["refused"] = refused
        if args.action in {"add", "update"} and not beside:  # beside a plugin, the copy holds none of them
            for name, entry in installed.items():
                if entry["type"] in PUBLISHED_TYPES and (copy / "skills" / name).is_dir():
                    read_only(copy / "skills" / name)
            for page in manifest.get("pages", []):
                path = copy / str(page.get("path"))
                if page.get("path") in PAGES and path.is_file():
                    path.chmod(path.stat().st_mode & ~0o222)
        if args.action == "update" and code in (0, 3):
            keep_commands()  # also where nothing else changed: a copy made before commands were written
        elif args.action == "check" and code in (0, 3):
            out_of_step = what_changed(write_commands(copy, manifest, change=False))
            if out_of_step.get("written") or out_of_step.get("removed"):
                result["commands_out_of_step"] = out_of_step
        if sources.refreshed:
            result["catalogs_refreshed"] = sorted(set(sources.refreshed))
        if sources.unreachable:
            result["unreachable"] = sources.unreachable
    finally:
        sources.close()
    if what_changed(commands):
        result["commands"] = what_changed(commands)

    setter = Path(__file__).resolve().parents[2] / "centered-setup" / "scripts" / "setup_copy.py"
    if (args.action in {"check", "update"} and not manifest.get("accepted") and setter.is_file()
            and "ACCEPTED_PAGE" in setter.read_text(encoding="utf-8")):
        # Set up before acceptance was asked for; centered-setup says what to do.
        result["not_accepted"] = True
    if args.action in {"check", "update", "own"}:
        if manifest.get("moves"):
            result["moves"] = manifest["moves"]  # one-time moves still to make; skill-updates says how
        result["news"] = news(copy, settings)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
