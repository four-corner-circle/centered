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
"""Keep a personal Centered instance in step with the place it is kept.

A person may use their instance from more than one place: a phone, a computer,
a task that runs on a schedule. Each works on a copy of its own and they
meet at the repository's remote. Run from anywhere in the repository a
set-up instance is in.

    sync_copy.py pull   before the first read or write of a conversation
    sync_copy.py push   after committing

Both do the same three things, in order: fetch what other places have
saved, bring it together with what is here, and send what is here. "push"
only skips the fetch when the remote takes the push at once.

An instance has one line of history, on its main branch: main, or, where the
remote has branches and none of that name, the branch the remote itself
starts from. Some places start every conversation on a branch of their
own. Whatever branch this place is on, what the main branch has is brought
in here, and what is here is sent to the main branch. Only when the remote
will not take it there, as where a place may send to its own branch alone,
does it go to this place's own branch, to wait. What another place could
only send to a branch of its own is brought in here as well, so that no
place is left without what the others saved: every branch of the remote
that began from this instance's setup and holds something this place does not
have. A branch with any other history is not this instance's, and is left
alone.

A branch that waited is removed from the remote once the main branch
holds all of it, by a place that may send to the main branch. Left there,
every place would go on bringing it in, whatever became of its history
since. It is removed only as this place last saw it, so one that has been
sent more since stays, and the branch the remote itself starts from is
never removed.

An instance is one hidden folder, .centered, at the top of a repository of the
person's own, which may hold other files of theirs beside it. Git keeps a
repository as one thing, so all of it is fetched, brought together and
sent. Every file here is named from the top of the instance, and one of the
person's own, outside the instance, by a path that begins with "../". Nothing
of theirs out there is committed by this script, and where two places
changed one, both versions are kept as for any page of theirs.

An instance's folder may also have been put somewhere else in a repository by
hand: deeper in a project's, or in one that is shared. That repository's
branches, hooks and settings are not the instance's. This script stands aside
there: it fetches, brings together and sends nothing, changes nothing of
the repository's, and prints only "inside".

The first send to a remote with nothing in it makes its main branch,
whatever branch this place is on. The remote is asked which branch it
starts from, and that one is made: on GitHub, main, unless the account
there has another name for it. A remote that does not say is sent main
where its address shows it is on GitHub, which starts a repository from
the first branch it is sent, and this place's own branch anywhere else, as
it always was.

Every branch of the remote is fetched by name, and where each one is after
a send is noted here: some places make their clone without the rule that
has git do either by itself.

Bringing together never rewrites history, and nothing is ever forced.

  - If only the remote has moved, this instance moves up to it.
  - If both have moved, they are merged in one commit, which ends with the
    Skill line and the names line like every other commit in the instance.
  - If both changed the same lines of a file:
      * a .jsonl log keeps every line from both;
      * a record or page of the person's own keeps the remote's version,
        and what this place had instead is written beside it: for a
        Markdown file under records/, in a section at its end headed
        "Two versions"; for any other file, in a file under set-aside/;
      * a file one place removed and the other changed stays removed;
      * a file only one place has under its name, since the other renamed
        it, or the folder it is in, is kept: under both names where each
        place gave it one, and in the folder's new place where one place
        renamed the folder and the other added to it;
      * manifest.json keeps every skill either place lists;
      * settings.md, and a list kept under catalogs/, takes the remote's
        version.
    No file is ever left holding conflict markers. When what is brought in
    is another place's own branch, "the remote's version" above is the one
    already here instead: this place holds the instance's main line by then,
    and a branch that waited beside it does not put that line's lists
    or choices back to what they were.

An instance is sent only to a place that was looked at. Setup looks before
the first commit is sent, and "moved" looks whenever that place changes, and
both have the place noted in this clone's own git folder, where nothing is
ever committed or sent. Before anything else the remote is compared with
that note: the address it is fetched from, and each one it sends to. Where
one of them is not in the note, or the settings page says the instance is
kept nowhere but this machine and it has a remote, nothing is brought in and
nothing is sent ("look_again"). The settings page cannot stand in for the
note: a line of it can be changed by hand. A clone that has no note yet, such
as one just made, goes by what the place holds: one that has this instance
already is where it is kept, and is noted, and any other is looked at first.
Of several remotes, none called origin, the one that was looked at is the one
it is kept at.

Nothing is merged while files here are changed and not committed; they are
listed and left alone, and what is committed here goes to this place's own
branch meanwhile, where the remote takes it as it stands.

A place may be on no branch at all, where an app checked out a commit by
itself. It is kept in step like any other: what the main branch has is
brought in, and what is saved here is sent to the main branch. Only the
branch of its own to fall back on is missing.

One JSON object is printed to standard output. Keys that have nothing to
say are left out.

    remote           false when the instance has no remote: nothing to do
    inside           true when the instance's folder is not at the top of the
                     repository it is in: nothing was done, and nothing is,
                     until it is at the top of one of the person's own
    look_again       true when the instance would be sent somewhere nobody
                     looked at: nothing was brought in and nothing sent
    reached          false when the remote could not be reached
    branch           the branch this place is on, left out where it is on none
    other_branch     the instance's main branch, when this place is on another:
                     what that branch has is brought in here, and what is
                     here is sent to it
    also_from        other branches of the remote whose changes were brought
                     in here: what a place could only send to its own branch
    tidied           branches removed from the remote, once its main branch
                     held all of each
    uncommitted      files changed here and not committed, when that
                     stopped the two from being brought together: one that
                     begins with "../" is the person's own, outside the instance
    pulled           how many commits were brought in
    merged           true when a merge commit was made
    joined           .jsonl files whose lines were joined
    both_kept        [{"path", "kept"}] files changed in both places, and
                     where the other version was kept ("kept" is the same
                     path when it is in the record itself)
    stayed_removed   files one place removed and the other changed
    kept_renamed     files kept where a rename in one place left them: one
                     renamed two ways, under both names, or one added to a
                     folder the other place renamed, in its new place
    took_remote      files that took the remote's version
    skills_changed   skills whose files changed in what was brought in
    pages_changed    AGENTS.md or CLAUDE.md at the top of the repository,
                     or AGENTS-user.md in the instance, when what was brought
                     in changed them
    records_changed  how many files under records/ what was brought in changed
    pushed           true when commits were sent, false when they could not be
    waiting_for_main how many commits the remote would not take on its main
                     branch: they are on this place's own branch there
                     instead, or on another place's, and not on the main
                     one yet
    waiting_to_push  how many commits are here and nowhere on the remote

Exit codes:
  0  done, including when there was nothing to do or the remote could
     not be reached
  1  this is not a set-up personal instance (no .centered folder, here or
     above, with a manifest.json that lists skills beside the settings
     page of one)
  2  git failed in a way this script does not handle; the instance was put
     back as it was
"""

from __future__ import annotations

import argparse
import datetime
import difflib
import json
import os
import re
import shlex
import stat
import subprocess
import sys
import zoneinfo
from pathlib import Path

# An address on GitHub: github.com as the host, not the tail of another host's name.
GITHUB = re.compile(r"(?:^|[/@.])github\.com[:/]", re.IGNORECASE)
# What a new repository may start with, before an instance is kept in it.
NEW_REPOSITORY = {".gitignore", ".gitattributes", "README", "README.md", "LICENSE", "LICENSE.md", "LICENSE.txt"}
# GitHub's own hosts: the one its addresses name, and the one it takes ssh on, by another port.
GITHUB_HOSTS = {"github.com", "www.github.com", "ssh.github.com"}
# An address with its host said outright, and one as ssh takes it: who signs in, the host, its port, and the path.
WITH_SCHEME = re.compile(r"(?i)^(?:https?|ssh|git|git\+ssh|ssh\+git)://(?:([^/@]*)@)?(\[[^\]/]*\]|[^/:@]+)(:\d*)?/+(.*)$")
AS_SSH_TAKES_IT = re.compile(r"^(?:([^/@:]+)@)?([^/:@\\]{2,})():/*(.*)$")
# Where a clone notes the places its instance may be sent to: a file in its own git folder.
LOOKED_AT = "centered-looked-at.json"
# The one folder, at the top of a person's repository, that holds their instance.
HIDDEN = ".centered"
NOT_A_COPYS = ("The manifest.json here does not read as a Centered instance's list of skills, so nothing was done. "
               "If this is the person's instance, that file is damaged: put back the one last committed that lists "
               "skills, and run this again.")
NO_PAGE = ("This folder has a list of skills in manifest.json but no settings page of a Centered instance, so nothing "
           "was done. If this is the person's instance, centered-setup's restore puts the page back.")
NO_LIST = ("This instance's manifest.json is lost or does not read as its list of skills, so nothing was done. Run "
           "centered-setup's restore, which puts it back, and then run this again.")
# Git is asked for its own words, untranslated, where what it says is gone by.
PLAINLY = {"LC_ALL": "C"}
# What git says when a file or a folder here that is not committed is in the way of a merge.
IN_THE_WAY = re.compile(r"would be overwritten by merge|would be removed by merge|would lose untracked files")
SHOWN_PAGES = ("AGENTS.md", "CLAUDE.md", "AGENTS-user.md")


class GitFailed(Exception):
    pass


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


def places(start: Path) -> list[Path]:
    """Where an instance may be, looking from a folder: the hidden folder each
    folder on the way up holds, or that folder itself where it is one."""
    return [folder if folder.name == HIDDEN else folder / HIDDEN for folder in [start, *start.parents]]


def find_copy(start: Path) -> Path | None:
    return next((copy for copy in places(start) if all(signs(copy))), None)


def alone(copy: Path) -> bool:
    """Whether the instance is where setup keeps one: the hidden folder at the
    top of its git repository, which is then the instance's own to bring
    together and to send, with whatever else of the person's it holds. An
    instance's folder may also have been put deeper in a repository by hand, a
    project's or one that is shared. That repository's branches, hooks and
    settings are not the instance's to bring together, to send or to change.
    Git is asked where the folder is inside its repository: two paths are
    not compared, which a link or an odd name can make differ."""
    asked = git(copy, "rev-parse", "--show-prefix", check=False)
    return asked.returncode != 0 or text(asked) == f"{copy.name}/"


def shown(copy: Path, path: str) -> str:
    """A file by its path from the top of the instance, given as git names it,
    from the top of the repository. One outside the instance, a file of the
    person's own, begins with "../"."""
    own = f"{copy.name}/"
    return path[len(own):] if path.startswith(own) else f"../{path}"


def git(copy: Path, *args: str, check: bool = True, timeout: int | None = None,
        told: dict | None = None) -> subprocess.CompletedProcess:
    try:
        done = subprocess.run(
            ["git", *args], cwd=copy, capture_output=True, stdin=subprocess.DEVNULL, timeout=timeout,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_MERGE_AUTOEDIT": "no", **(told or {})},
        )
    except subprocess.TimeoutExpired as error:
        if check:
            raise GitFailed(f"git {args[0]} took too long") from error
        return subprocess.CompletedProcess(error.cmd, 124, b"", b"timed out")
    if check and done.returncode != 0:
        raise GitFailed(f"git {' '.join(args[:2])}: {done.stderr.decode(errors='replace').strip()}")
    return done


def text(done: subprocess.CompletedProcess) -> str:
    return done.stdout.decode(errors="replace").strip()


def read_json(data: bytes | None, default):
    try:
        return json.loads(data.decode("utf-8")) if data is not None else default
    except (ValueError, UnicodeDecodeError):
        return default


def place_of(address: str) -> str:
    """Where an address leads, so that two of them can be compared. Left out is
    what can differ from one day to the next and lead to the same place: who
    signs in there and with what, and the port of an app's own way out
    through this machine. A name given to ssh stays, since it can lead to
    another person's folder, unless it is the one every host shares. An
    address on GitHub is read the same however it is written."""
    address = address.strip()
    found = WITH_SCHEME.match(address) or AS_SSH_TAKES_IT.match(address)
    if not found:
        return address  # a folder on this machine, or on a drive
    who, host, port, path = (part or "" for part in found.groups())
    who, host = who.partition(":")[0], host.lower().rstrip(".")
    path = re.sub(r"(?i)(?:\.git)?/*$", "", path)
    if host in GITHUB_HOSTS:
        return f"github.com/{path.lower()}"
    if who == "git" or address.lower().startswith("http"):
        who = ""
    if host in ("localhost", "127.0.0.1", "[::1]"):
        port = ""
    return f"{who}{'@' if who else ''}{host}{port}/{path}"


def leads_to(folder: Path, remote: str) -> dict[str, str]:
    """Every place a remote leads to, each with the address that leads there:
    first the one it is fetched from, then any other it sends to."""
    found: dict[str, str] = {}
    for way in ((), ("--push",)):
        for address in text(git(folder, "remote", "get-url", "--all", *way, remote, check=False)).splitlines():
            found.setdefault(place_of(address), address)
    return found


def note_of(folder: Path) -> Path:
    """The file this clone keeps that note in. Every working folder of the
    clone shares it, as they share its remotes."""
    common = Path(text(git(folder, "rev-parse", "--git-common-dir", check=False)) or ".git")
    return (common if common.is_absolute() else folder / common) / LOOKED_AT


def last_look(folder: Path) -> dict:
    """What this clone has noted of the last look at where its instance is
    kept: "places", the ones it may be sent to, and "privacy", what setup
    wrote on the settings page then. Empty where it has no note yet."""
    try:
        noted = json.loads(note_of(folder).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return noted if isinstance(noted, dict) and isinstance(noted.get("places"), list) else {}


def note_looked_at(folder: Path, places, privacy: str = "") -> None:
    """Note the places somebody looked at, in place of any noted before. With
    none, nothing is sent from this clone until one has been looked at."""
    try:
        put(note_of(folder), json.dumps({"places": sorted(places), "privacy": privacy}, indent=2) + "\n")
    except OSError:
        return  # a git folder that takes no file takes no commit either


def looked_at(folder: Path) -> set | None:
    """The places somebody looked at, or None where this clone has no note yet."""
    noted = last_look(folder)
    return {place for place in noted["places"] if isinstance(place, str)} if noted else None


def kept_at(folder: Path) -> tuple[str | None, dict[str, str]]:
    """The remote an instance is kept at, and every place it leads to: origin
    where there is one, otherwise the one that leads where somebody looked,
    and otherwise the first by name."""
    remotes = text(git(folder, "remote", check=False)).split()
    noted = looked_at(folder) or set()
    remote = "origin" if "origin" in remotes else max(
        remotes, key=lambda name: len(noted & set(leads_to(folder, name))), default=None)
    return remote, leads_to(folder, remote) if remote else {}


def to_look_at(copy: Path, places) -> bool:
    """Whether where an instance leads has to be looked at before anything is
    sent there: the settings page says it is kept nowhere but this machine,
    or one of the places is not noted. A clone with no note yet goes by what
    the place holds, once that is fetched, and can say so of one only."""
    noted = looked_at(copy)
    return bool(places) and (read_settings(copy).get("privacy") == "local"
                             or (len(places) > 1 if noted is None else not set(places) <= noted))


def names_line(copy: Path) -> str:
    """The line every commit in the instance ends with. The names are on the
    settings page; an instance from before they moved there has them in about-me
    and the word list."""
    full = called = ""
    agent = "EF"  # the assistant starts out as EF, until the person gives it another name
    page = copy / "settings.md"
    lines = dict(re.findall(r"^([a-z_]+):[ \t]*(.*)$", page.read_text(encoding="utf-8"), re.M)) if page.is_file() else {}
    if "system_name" in lines:
        full, called = lines.get("full_name", "").strip(), lines.get("called", "").strip()
        agent = lines.get("assistant_name", "").strip() or agent
        person = full or called
        return f"{person}, assisted by {agent}" if person else f"Assisted by {agent}"
    about = copy / "records" / "personhood" / "about-me.md"
    if about.is_file():
        head = about.read_text(encoding="utf-8").partition("\n---")[0]
        for key, value in re.findall(r"^(full_name|called):\s*(.+)$", head, re.M):
            value = value.strip()
            try:
                value = json.loads(value) if value.startswith('"') else value.strip("'")
            except ValueError:
                pass
            if key == "full_name":
                full = str(value)
            else:
                called = str(value)
    words = copy / "records" / "personhood" / "words.jsonl"
    if words.is_file():
        for line in words.read_text(encoding="utf-8").splitlines():
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if isinstance(entry, dict) and entry.get("means") == "name: agent" and entry.get("word"):
                agent = str(entry["word"])
    person = full or called
    return f"{person}, assisted by {agent}" if person else f"Assisted by {agent}"


def their_today(copy: Path) -> datetime.date:
    """Today where the person is: in the time zone on their settings page,
    or by the machine's own clock when none is kept."""
    page = copy / "settings.md"
    text = page.read_text(encoding="utf-8") if page.is_file() else ""
    found = re.search(r"^time_zone:[ \t]*(\S+)[ \t]*$", text, re.MULTILINE)
    if found:
        try:
            return datetime.datetime.now(zoneinfo.ZoneInfo(found.group(1))).date()
        except (zoneinfo.ZoneInfoNotFoundError, ValueError):
            pass
    return datetime.date.today()  # no time zone kept


def skill_version() -> str:
    skill_md = Path(__file__).resolve().parents[1] / "SKILL.md"
    found = re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")) if skill_md.is_file() else None
    return found.group(1) if found else "unknown"


def stage(copy: Path, number: int, path: str) -> bytes | None:
    done = git(copy, "show", f":{number}:{path}", check=False)
    return done.stdout if done.returncode == 0 else None


def put(target: Path, data: bytes | str) -> None:
    """Write a file where it belongs, over one that is read-only too. It is
    left as it was found: read-only again."""
    target.parent.mkdir(parents=True, exist_ok=True)
    mode = target.stat().st_mode if target.exists() else None
    if mode is not None and not mode & stat.S_IWUSR:
        target.chmod(mode | stat.S_IWUSR)
    target.write_bytes(data.encode("utf-8") if isinstance(data, str) else data)
    if mode is not None and not mode & stat.S_IWUSR:
        target.chmod(mode)


def give_identity(copy: Path) -> None:
    """Git puts a name on every commit, and will neither commit nor bring two
    places together on a machine that has told it none. Setup gives the
    repository the person's name there, and no address. A place that came
    to the instance later is given the same, for this repository alone."""
    if git(copy, "var", "GIT_AUTHOR_IDENT", check=False).returncode == 0:
        return
    person = names_line(copy).rpartition(", assisted by ")[0]
    name = person or str(read_settings(copy).get("system_name") or "Centered")
    for key, value in (("user.name", name), ("user.email", "")):
        if git(copy, "config", "--get", key, check=False).returncode != 0:
            git(copy, "config", "--local", key, value, check=False)


def committed(copy: Path, side: str, path: str) -> bytes | None:
    """A file as one of the two places being brought together committed it:
    HEAD is this place, and MERGE_HEAD the one being brought in."""
    done = git(copy, "show", f"{side}:{path}", check=False)
    return done.stdout if done.returncode == 0 else None


def as_that_place_had_it(copy: Path, side: str, other: str, path: str, held: bytes) -> bytes:
    """One place's own version of a file that git could put in one place
    only, where that place did not commit it under this name: the other
    place renamed a folder, and git moved the file along with it.

    What git holds for such a file is the file as it was committed, or, for
    a file renamed two ways, its own try at joining the two versions, with
    its markers in it. Those markers are never looked for: a record may
    hold lines of its own that look like them. The place's own commit is
    asked for the file instead, under the name it had there. Where that
    cannot be told, what git holds is kept as it is."""
    def names(*words: str) -> list[str]:
        listed = git(copy, *words, check=False)
        return [os.fsdecode(name) for name in listed.stdout.split(b"\0")] if listed.returncode == 0 else []

    # The file as git holds it is in that place's commit as it stands: nothing of git's is in it.
    staged = {entry.split("\t")[0].split(" ")[1] for entry in
              names("--literal-pathspecs", "ls-files", "--stage", "-z", "--", path) if "\t" in entry}
    there = {entry.split("\t")[0].split(" ")[2] for entry in names("ls-tree", "-r", "-z", side) if "\t" in entry}
    if staged and staged <= there:
        return held
    began = text(git(copy, "merge-base", "HEAD", "MERGE_HEAD", check=False)).split()
    if not began:
        return held

    def renamed(to: str) -> list[tuple[str, str]]:
        found = names("diff", "-z", "--name-status", "-M", "--diff-filter=R", began[0], to)
        return [(found[at + 1], found[at + 2]) for at in range(0, len(found) - 2, 3)]

    # The folders the other place renamed: where one of its files went, by that file's own folders.
    moved: set[tuple[str, str]] = set()
    for was, now in renamed(other):
        before, after = Path(was).parts, Path(now).parts
        if before[-1] != after[-1]:
            continue
        before, after = before[:-1], after[:-1]
        while before and after and before != after:
            moved.add(("/".join(before), "/".join(after)))
            if before[-1] != after[-1]:
                break
            before, after = before[:-1], after[:-1]
    under = [now for _, now in renamed(side) if Path(now).name == Path(path).name]
    fits = [now for now in under
            if any(now.startswith(was + "/") and new + now[len(was):] == path for was, new in moved)]
    found = fits if len(fits) == 1 else under if len(under) == 1 else []
    own = committed(copy, side, found[0]) if found else None
    return held if own is None else own


def lines_of(data: bytes | None) -> list[str]:
    return [line for line in (data or b"").decode("utf-8", errors="replace").splitlines() if line.strip()]


def join_lines(base: bytes | None, here: bytes, there: bytes) -> str:
    """Every line from both places, without what either took out."""
    was, ours, theirs = lines_of(base), lines_of(here), lines_of(there)
    gone = {line for line in was if line not in ours}
    seen = set(theirs) | set(was)
    joined = [line for line in theirs if line not in gone]
    joined += [line for line in ours if line not in seen]
    return "\n".join(joined) + "\n"


def difference(path: str, there: bytes, here: bytes) -> str:
    """What this place had in place of the remote's version, as a fenced diff."""
    lines = list(difflib.unified_diff(
        there.decode("utf-8", errors="replace").splitlines(),
        here.decode("utf-8", errors="replace").splitlines(),
        f"kept/{path}", f"other/{path}", lineterm="",
    ))
    fence = "`" * max(4, max((len(run) for line in lines for run in re.findall(r"`+", line)), default=0) + 1)
    return "\n".join([fence + "diff", *lines, fence])


def join_manifest(here: bytes, there: bytes) -> str | None:
    """The remote's manifest, with any skill only this place lists added to it."""
    ours, theirs = read_json(here, None), read_json(there, None)
    if not isinstance(ours, dict) or not isinstance(theirs, dict):
        return None
    listed = {entry.get("name") for entry in theirs.get("skills", []) if isinstance(entry, dict)}
    extra = [e for e in ours.get("skills", []) if isinstance(e, dict) and e.get("name") not in listed]
    theirs["skills"] = sorted([*theirs.get("skills", []), *extra], key=lambda e: str(e.get("name")))
    # Skills the person had removed, in either place. If one is also listed as
    # installed now, the next update settles it.
    removed = {n for side in (ours, theirs) for n in side.get("removed", []) if isinstance(n, str)}
    if removed:
        theirs["removed"] = sorted(removed)
    return json.dumps(theirs, indent=2, ensure_ascii=False) + "\n"


def from_centered(path: str) -> bool:
    """Whether a path holds something Centered keeps for the instance, not a
    record or a page of the person's own: its choices, its list of skills,
    and a list kept under catalogs/. The plugin carries Centered's skills,
    so every skill in an instance is the person's."""
    return path in {"settings.md", "manifest.json"} or Path(path).parts[0] == "catalogs"


def settle(copy: Path, today: str, keep_here: bool = False) -> dict:
    """Settle every file both places changed. Leaves the merge ready to commit.

    Where one version has to stand, it is the one being brought in: the
    instance's main line, as the remote has it. With keep_here it is the one
    already here, since what is being brought in is then another place's
    own branch, and this place already holds the main line."""
    result: dict = {"joined": [], "both_kept": [], "stayed_removed": [], "kept_renamed": [], "took_remote": []}
    # Git names every file from the top of the repository, which holds the
    # person's own files beside the instance: it is asked from there, and each
    # file is told apart, and listed, by its path from the top of the instance.
    top = copy.parent
    # A name is taken as the system holds it, so that one that is not UTF-8 comes back to git as it was.
    listed = git(top, "diff", "--name-only", "--diff-filter=U", "-z").stdout
    unmerged = [os.fsdecode(name) for name in listed.split(b"\0") if name]
    for path in unmerged:
        name = shown(copy, path)
        # "there" is the version that stands, and "here" the other one.
        base, here, there = (stage(top, number, path) for number in ((1, 3, 2) if keep_here else (1, 2, 3)))
        target = top / path
        if here is None or there is None:
            only = here if there is None else there
            if from_centered(name) and there is not None:
                put(target, there)
                git(top, "add", "--", path)
                result["took_remote"].append(name)
            elif only is not None and base is None and not from_centered(name):
                # Not a removal: neither place had this before under this
                # name. One of them renamed a file or a folder, and git could
                # put it in one place only: under the name that place gave it,
                # or where a folder the other renamed now is. It is kept there,
                # as that place committed it where it committed it under this
                # name: for a file renamed two ways, what git holds instead is
                # its own try at joining the two, markers and all. Where it
                # did not, its own commit is asked for it by another name.
                side, other = ("HEAD", "MERGE_HEAD") if stage(top, 2, path) is not None else ("MERGE_HEAD", "HEAD")
                own = committed(top, side, path)
                put(target, as_that_place_had_it(top, side, other, path, only) if own is None else own)
                git(top, "add", "--", path)
                result["kept_renamed"].append(name)
            else:
                if target.exists():
                    if not os.access(target, os.W_OK):
                        target.chmod(target.stat().st_mode | stat.S_IWUSR)
                    target.unlink()
                git(top, "rm", "-q", "--cached", "--ignore-unmatch", "--", path)
                if only is not None:
                    # One place removed it and the other changed it. Where
                    # neither has it, it is the name both moved it from.
                    result["stayed_removed"].append(name)
            continue
        if name == "manifest.json" and (joined := join_manifest(here, there)) is not None:
            put(target, joined)
            result["took_remote"].append(name)
        elif from_centered(name):
            put(target, there)
            result["took_remote"].append(name)
        elif name.endswith(".jsonl") and not name.startswith("../"):  # one of the instance's: a line for each record
            put(target, join_lines(base, here, there))
            result["joined"].append(name)
        elif name.endswith(".md") and Path(name).parts[0] == "records":
            kept = there.decode("utf-8", errors="replace").rstrip("\n")
            put(target, "\n".join([
                kept,
                "",
                "## Two versions",
                "",
                f"This was changed in two places before they were brought together on {today}.",
                "What is above is one version. The other differed as shown here: a line",
                "starting `-` is above, and a line starting `+` is what the other had.",
                "",
                difference(name, there, here),
                "",
            ]))
            result["both_kept"].append({"path": name, "kept": name})
        else:
            put(target, there)
            folder = copy / "set-aside"
            folder.mkdir(exist_ok=True)
            stem = "two-versions-" + re.sub(r"[^a-z0-9]+", "-", Path(name).with_suffix("").as_posix().lower()).strip("-")
            aside, count = folder / f"{stem}.md", 1
            while aside.exists():
                count += 1
                aside = folder / f"{stem}-{count}.md"
            aside.write_text("\n".join([
                "---",
                f"name: Two versions of {name}",
                f"file: {name}",
                "---",
                "",
                f"# Two versions of `{name}`",
                "",
                f"`{name}` was changed in two places before they were brought together on",
                f"{today}. The file holds one version. The other differed as shown here: a",
                "line starting `-` is in the file, and a line starting `+` is what the other",
                "had.",
                "",
                difference(name.removeprefix("../"), there, here),
                "",
            ]), encoding="utf-8")
            git(copy, "add", "--", aside.relative_to(copy).as_posix())
            result["both_kept"].append({"path": name, "kept": aside.relative_to(copy).as_posix()})
        git(top, "add", "--", path)
    left = git(copy, "diff", "--name-only", "--diff-filter=U").stdout.strip()
    if left:
        raise GitFailed("some files could not be settled")
    return {key: value for key, value in result.items() if value}


def bring_together(copy: Path, upstream: str, today: str, keep_here: bool = False,
                   remote: str | None = None) -> dict | None:
    """Merge the remote's commits with the ones here, in one commit.

    Returns None, with nothing changed, when git would not start the merge
    because of a file or a folder here that is not committed. keep_here is
    as for settle(). The remote is named so that a place that holds only the
    latest of the history can fetch the rest of it.

    What is here and what is being brought in may have no beginning in
    common: the instance was set up in a folder of its own, and the repository
    it is kept in was begun with a page or two, as a host offers to. Those
    are joined, and where both have a file of one name the instance's stands.
    Anything more there is another history, and nothing is done with it.
    """
    start = text(git(copy, "rev-parse", "HEAD"))

    def under_way() -> bool:
        return git(copy, "rev-parse", "--verify", "--quiet", "MERGE_HEAD", check=False).returncode == 0

    def unmerged() -> bool:
        return bool(git(copy, "diff", "--name-only", "--diff-filter=U", check=False).stdout.strip())

    def forget() -> None:
        """Have git forget a merge, with its index and every file left as
        they are. No merge may be left under way: the next ordinary commit
        here would conclude it, with this place's files alone. Where git
        cannot forget it, its note of it is taken away."""
        git(copy, "merge", "--quit", check=False)
        for name in ("MERGE_HEAD", "MERGE_MODE", "MERGE_MSG"):
            kept = text(git(copy, "rev-parse", "--git-path", name, check=False))
            if kept and (copy / kept).is_file() and under_way():
                (copy / kept).unlink()

    def put_back() -> None:
        git(copy, "merge", "--abort", check=False)
        git(copy, "reset", "-q", "--hard", start, check=False)
        forget()  # where git could not undo it, as when its index is locked

    def strangers() -> bool:
        return git(copy, "merge-base", "HEAD", upstream, check=False).returncode != 0

    more: list[str] = []
    fetched = False
    shallow = text(git(copy, "rev-parse", "--is-shallow-repository", check=False)) == "true"
    if strangers() and shallow and remote:
        # Some places hold only the latest of an instance's history, and what they
        # are given later may not join up with it. The rest is fetched before
        # the two are taken for histories that never met.
        fetched = git(copy, "fetch", "--quiet", "--unshallow", remote, f"+refs/heads/*:refs/remotes/{remote}/*",
                      check=False, timeout=120).returncode == 0
        shallow = text(git(copy, "rev-parse", "--is-shallow-repository", check=False)) == "true"
    if strangers():
        there = text(git(copy.parent, "ls-tree", "--name-only", upstream)).splitlines()  # at the repository's top
        if not there or any(name not in NEW_REPOSITORY for name in there):
            if shallow and not fetched:
                # Where the rest was fetched and the two still never met, the
                # remote holds something else, however this place was cloned.
                raise GitFailed("this place holds only the latest of the instance's history, and could not fetch the "
                                "rest to bring the two together")
            raise GitFailed("what is kept there did not begin from this instance, and holds more than a new repository does")
        more, keep_here = ["--allow-unrelated-histories"], True
    # A setting of the person's own may have git put unsaved changes away and
    # bring them back around a merge, which can leave its markers in a file.
    merged = git(copy, "-c", "merge.autoStash=false", "merge", "--no-commit", "--no-ff", *more, upstream,
                 check=False, told=PLAINLY)
    said = merged.stderr.decode(errors="replace").strip()
    if not under_way():
        if git(copy, "diff", "--cached", "--quiet", start, check=False).returncode == 0:
            # Git may have stopped part-way through writing files: they are
            # put back as committed. Where something is staged, another
            # program staged it meanwhile, and nothing is touched.
            git(copy, "reset", "-q", "--hard", start, check=False)
        if merged.returncode != 128 and IN_THE_WAY.search(said):
            return None  # a file or a folder here that is not committed stood in the way
        raise GitFailed(f"git merge: {said}")
    if merged.returncode != 0 and not unmerged() and b"CONFLICT (" not in merged.stdout:
        # Git says it failed, names nothing it could not join and has left
        # nothing to settle: it merged nothing, as when another program
        # holds its index. Committing now would keep this place's files
        # alone and drop what was being brought in. Git touched no file, so
        # it is only told to forget the merge: the index and the files stay
        # as they are, with whatever that program has staged since.
        forget()
        raise GitFailed(f"git merge: {said}")
    # Where git names something it could not join and has left no path to
    # settle, it has kept everything from both places: it could not tell
    # where a new file belongs once its folder was split in two, or made one
    # of two, and has left that file where it was.
    try:
        result = settle(copy, today, keep_here) if merged.returncode != 0 else {}
        message = "\n".join([
            "copy: bring together changes made in two places",
            "",
            f"Skill: plain-text-records {skill_version()}",
            "",
            names_line(copy),
        ])
        git(copy, "commit", "-q", "--no-verify", "-m", message)
    except BaseException:
        # Whatever went wrong, a merge is never left half done.
        put_back()
        raise
    return {"merged": True, **result}


def left_under_way(copy: Path) -> None:
    """Put back a merge that is under way here with nothing in it: nothing
    staged, nothing to settle. That is what a run leaves when git could
    start a merge and could not go on, and the next ordinary commit would
    conclude it with this place's files alone. A merge that holds changes
    is someone's work, and is left: its files are listed as not committed."""
    if git(copy, "rev-parse", "--verify", "--quiet", "MERGE_HEAD", check=False).returncode != 0:
        return
    if git(copy, "status", "--porcelain", "--untracked-files=no", check=False).stdout.strip():
        return
    git(copy, "merge", "--abort", check=False)
    git(copy, "merge", "--quit", check=False)


def brought_in(copy: Path, before: str, after: str) -> dict:
    """What changed between two commits, by kind."""
    paths = [p for p in text(git(copy, "diff", "--name-only", before, after)).splitlines() if p]
    # Git names each file from the top of the repository: what is the instance's is told by its path from the instance.
    inner = [p[len(copy.name) + 1:] for p in paths if p.startswith(f"{copy.name}/")]
    skills = sorted({Path(p).parts[1] for p in inner if p.startswith("skills/") and len(Path(p).parts) > 2})
    pages = [p for p in SHOWN_PAGES if p in paths or p in inner]
    records = sum(1 for p in inner if p.startswith("records/"))
    found = {"skills_changed": skills, "pages_changed": pages, "records_changed": records}
    return {key: value for key, value in found.items() if value}


def starts_from(copy: Path, remote: str) -> str | None:
    """The branch a remote with nothing in it says it starts from, or None
    when it does not say. A remote tells git that as git lists its
    branches, where both are new enough, and git shows it only in its
    trace of what passed between them. A name that would not come through
    the trace as it is spelled counts as not said."""
    asked = git(copy, "ls-remote", "--symref", remote, "HEAD", check=False, timeout=60,
                told={"GIT_TRACE_PACKET": "1"})
    said = re.search(r"unborn HEAD symref-target:refs/heads/(\S+)", asked.stderr.decode(errors="replace"))
    if asked.returncode != 0 or not said or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", said.group(1)):
        return None
    return said.group(1)


def first_branch(address: str, branch: str) -> str:
    """The branch to send first to a remote with nothing in it that does
    not say which branch it starts from. GitHub starts a repository from
    the first branch it is sent, so there it is main, whatever branch this
    place is on. A remote of any other kind may have settled already which
    branch it starts from, and this place's own branch is sent as it
    always was."""
    return "main" if GITHUB.search(address) else branch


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


HOOK = """#!/bin/sh
# Centered: check settings.md before every commit that changes it.
setup={setup}
page={page}
if [ -f "$page" ] && [ -f "$setup" ] && ! git diff --quiet HEAD -- "$page" 2>/dev/null; then
  python3 "$setup" settings --at-commit && git add "$page"
fi
{after}exit 0
"""
HOOK_MARK = "\n".join(HOOK.split("\n")[:2])  # how a hook of Centered's begins
# How the hook goes on to the person's own, where git keeps their hooks for every repository.
AFTER = """theirs={theirs}
if [ -x "$theirs" ]; then
  exec "$theirs" "$@"
fi
"""


def hook_for(copy: Path, theirs: Path | None = None) -> str:
    """The hook, naming setup's script where it is kept, in full: in a
    plugin, whose folder is named for its version. Every pull and push
    writes the hook again if that place has changed, and until then a hook
    that names a script no longer there lets the commit go on unchecked.
    Git runs a hook at the top of the repository, so the settings page is
    named from there. When the person keeps hooks of their own for every
    repository, the hook runs theirs after its check."""
    setup = Path(__file__).resolve().parents[2] / "centered-setup" / "scripts" / "setup_copy.py"
    after = AFTER.format(theirs=shlex.quote(theirs.as_posix())) if theirs else ""
    return HOOK.format(setup=shlex.quote(setup.as_posix()), page=shlex.quote(f"{copy.name}/settings.md"), after=after)


def keep_hook(copy: Path) -> None:
    """Make sure this clone checks the settings page at every commit. The
    hook is kept in the instance's own git folder and nowhere else. Where git is
    told to keep the hooks of every repository in one place of the person's,
    the instance is told to use its own folder, and the hook there runs the
    person's own from that place after its check; a hook of Centered's
    found in that place, where it would run for every repository, is taken
    away. A hook of the person's own in the instance's folder is left alone, and
    so is a place for hooks set for this instance alone."""
    try:
        top = copy.parent  # git reads a place for hooks that is not given in full from the top of the repository
        common = Path(text(git(copy, "rev-parse", "--git-common-dir")))
        folder = (common if common.is_absolute() else copy / common).resolve() / "hooks"
        local = text(git(copy, "config", "--local", "--type=path", "--get", "core.hooksPath", check=False))
        if local and (Path(local) if Path(local).is_absolute() else top / local).resolve() != folder:
            return
        theirs = None
        for scope in ("--global", "--system"):
            everywhere = text(git(copy, "config", scope, "--type=path", "--get", "core.hooksPath", check=False))
            if everywhere:
                kept_at = (Path(everywhere) if Path(everywhere).is_absolute() else top / everywhere).resolve()
                theirs = None if kept_at == folder else kept_at / "pre-commit"
                break
        if theirs is not None and theirs.is_file() and theirs.read_text(
                encoding="utf-8", errors="replace").startswith(HOOK_MARK):
            theirs.unlink()  # Centered's, where it was once put by mistake
        path = folder / "pre-commit"
        if path.is_file() and "Centered:" not in path.read_text(encoding="utf-8", errors="replace"):
            return
        hook = hook_for(copy, theirs)
        if not path.is_file() or path.read_text(encoding="utf-8") != hook:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(hook, encoding="utf-8")
            path.chmod(0o755)
        if theirs is not None and not local:
            git(copy, "config", "--local", "core.hooksPath", str(folder))
    except (OSError, GitFailed):
        return


def keep_home(copy: Path) -> None:
    """Note in this clone's own git settings where Centered is on this
    machine, so that an assistant that was handed nothing as the
    conversation began can find it: the page at the top of the repository
    says to ask git for it. It is never committed or sent, and is noted
    again whenever Centered's folder has moved, as a plugin's does with
    each version. On Windows a name that begins with a dot is shown like
    any other: there the instance's folder is marked hidden, and git is told
    to mark what it makes later the same way."""
    try:
        home = str(Path(__file__).resolve().parents[3])
        if text(git(copy, "config", "--local", "--get", "centered.home", check=False)) != home:
            git(copy, "config", "--local", "centered.home", home)
        if os.name == "nt":
            import ctypes
            if text(git(copy, "config", "--local", "--get", "core.hideDotFiles", check=False)) != "true":
                git(copy, "config", "--local", "core.hideDotFiles", "true")
            shown = ctypes.windll.kernel32.GetFileAttributesW(str(copy))
            if shown != -1 and not shown & 2:
                ctypes.windll.kernel32.SetFileAttributesW(str(copy), shown | 2)
    except Exception:  # nothing here may stop an instance being kept in step
        return


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keep a personal Centered instance in step with the place it is kept.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["pull", "push"])
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the instance")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        looked = places(args.copy.resolve())
        found = next((each for each in map(signs, looked) if any(each)), None)
        print(NO_PAGE if found == (True, False) else NO_LIST if found
              else NOT_A_COPYS if any((folder / "manifest.json").is_file() for folder in looked)
              else f"No {HIDDEN} folder with a manifest.json here or above: this is not a set-up Centered instance.",
              file=sys.stderr)
        return 1

    # Where the instance's folder is not at the top of its repository this script
    # stands aside: nothing is fetched, brought together or sent, and nothing
    # of that repository's is changed.
    if not alone(copy):
        print(json.dumps({"inside": True}, indent=2))
        return 0

    result: dict = {}
    keep_hook(copy)
    keep_home(copy)
    # The person may have changed their settings page by hand since the last conversation.
    edited: dict = {}
    if args.action == "pull" and subprocess.run(["git", "status", "--porcelain", "--", "settings.md"], cwd=copy,
                                                capture_output=True, text=True).stdout.strip():
        edited = {"settings_edited": True}
    try:
        remote, leads = kept_at(copy)
        if remote is None:
            print(json.dumps({"remote": False, **edited}, indent=2))
            return 0
        if to_look_at(copy, leads):
            print(json.dumps({"look_again": True, **edited}, indent=2))
            return 0

        # The branch by its whole name: git's short one is "heads/NAME" beside
        # a tag called NAME. A place may be on no branch at all, where an app
        # checked out a commit by itself: what is saved there goes to the
        # instance's main branch like anything else.
        head = text(git(copy, "symbolic-ref", "--quiet", "HEAD", check=False))
        branch = head[len("refs/heads/"):] if head.startswith("refs/heads/") else ""
        if branch:
            result["branch"] = branch
        give_identity(copy)
        left_under_way(copy)
        today = their_today(copy).isoformat()

        def tracked(name: str) -> str:
            """Where this place notes how far one of the remote's branches has got."""
            return f"refs/remotes/{remote}/{name}"

        def has(ref: str) -> bool:
            return git(copy, "rev-parse", "--verify", "--quiet", ref, check=False).returncode == 0

        def count(*span: str) -> int:
            return int(text(git(copy, "rev-list", "--count", *span)))

        def waiting() -> int:
            """How many commits are here and nowhere on the remote."""
            return count("HEAD", "--not", f"--remotes={remote}")

        def apart(main: str) -> int:
            """How many commits are here that the remote's main branch does not have."""
            return count(f"{tracked(main)}..HEAD") if has(tracked(main)) else count("HEAD")

        def known_main() -> str | None:
            """The instance's main branch, as far as this place knows without asking the remote."""
            if has(tracked("main")):
                return "main"
            head = text(git(copy, "symbolic-ref", "--quiet", tracked("HEAD"), check=False))
            name = head[len(tracked("")):] if head.startswith(tracked("")) else ""
            return name if name and has(tracked(name)) else None

        def find_main() -> str:
            """The instance's main branch, once the remote has been fetched: main
            where the remote has one, otherwise the branch the remote itself
            starts from, and, where it has nothing yet, the first branch to
            send it."""
            if has(tracked("main")):
                return "main"
            listed = text(git(copy, "for-each-ref", "--format=%(refname)", tracked("").rstrip("/"))).splitlines()
            if not [ref for ref in listed if ref != tracked("HEAD")]:
                return starts_from(copy, remote) \
                    or first_branch(text(git(copy, "remote", "get-url", remote, check=False)), branch or "main")
            asked = git(copy, "ls-remote", "--symref", remote, "HEAD", check=False, timeout=60)
            starts = re.search(r"(?m)^ref: refs/heads/(\S+)\tHEAD$", asked.stdout.decode(errors="replace"))
            if asked.returncode == 0 and starts and has(tracked(starts.group(1))):
                git(copy, "symbolic-ref", tracked("HEAD"), tracked(starts.group(1)), check=False)
                return starts.group(1)
            return known_main() or branch or "main"

        def send(name: str) -> bool:
            """Send what is here to one of the remote's branches, and note where
            that branch now is, which git does only in a clone made to follow it."""
            head = text(git(copy, "rev-parse", "HEAD"))
            if git(copy, "push", "--quiet", "--set-upstream", remote, f"HEAD:refs/heads/{name}",
                   check=False, timeout=60).returncode != 0:
                return False
            git(copy, "update-ref", tracked(name), head, check=False)
            return True

        def changed_here(untracked: bool) -> list[str]:
            """What is not committed, anywhere in the repository: git puts back
            a merge it cannot finish over the whole of it, so a file of the
            person's own, outside the instance, stands in the way like any other."""
            listed = git(copy, "status", "--porcelain", "-z",
                         "--untracked-files=" + ("normal" if untracked else "no"))
            names, earlier = [], False
            for entry in listed.stdout.decode(errors="replace").split("\0"):
                # Asked this way, git gives each name as it is, spaces and accents included, and after a
                # renamed file the name it had before, which is not one more file.
                if not earlier and len(entry) > 3:
                    names.append(shown(copy, entry[3:]))
                earlier = not earlier and len(entry) > 3 and bool(set(entry[:2]) & set("RC"))
            return names

        def take_in(ref: str, keep_here: bool = False) -> bool:
            """Bring in what a remote branch has. False when files not
            committed here stood in the way. keep_here is as for settle()."""
            behind = count(f"HEAD..{ref}") if has(ref) else 0
            if not behind:
                return True
            before = text(git(copy, "rev-parse", "HEAD"))
            if count(f"{ref}..HEAD") == 0:
                moved = git(copy, "-c", "merge.autoStash=false", "merge", "--quiet", "--ff-only", ref,
                            check=False, told=PLAINLY)
                if moved.returncode != 0:
                    said = moved.stderr.decode(errors="replace").strip()
                    if not IN_THE_WAY.search(said):
                        raise GitFailed(f"git merge: {said}")
                    result["uncommitted"] = changed_here(untracked=True)
                    return False
            else:
                unsaved = changed_here(untracked=False)
                together = None if unsaved else bring_together(copy, ref, today, keep_here, remote)
                if together is None:
                    result["uncommitted"] = unsaved or changed_here(untracked=True)
                    return False
                for key, value in together.items():
                    result[key] = value if key == "merged" else [*result.get(key, []), *value]
            result["pulled"] = result.get("pulled", 0) + behind
            found = brought_in(copy, before, text(git(copy, "rev-parse", "HEAD")))
            for key in ("skills_changed", "pages_changed"):
                if found.get(key) or result.get(key):
                    result[key] = sorted({*result.get(key, []), *found.get(key, [])})
            if found.get("records_changed"):
                result["records_changed"] = result.get("records_changed", 0) + found["records_changed"]
            return True

        def setup_commits() -> list[str]:
            """The commits this instance began with: each one in its history
            that added a manifest.json that lists skills. A repository may
            have held something else with a file of that name before. There
            is more than one where setup was run in two places before either
            had the other's, and the two were brought together since: git is
            asked for the whole history, since it would otherwise follow one
            of two lines that hold the same file. It is also told to show a
            first commit's changes, which a setting of the person's own may
            have turned off."""
            listed = text(git(copy, "-c", "log.showRoot=true", "log", "--full-history", "--diff-filter=A",
                              "--format=%H", "--", "manifest.json")).split()
            return [commit for commit in listed
                    if lists_skills(git(copy, "show", f"{commit}:./manifest.json", check=False).stdout)]

        def began_here(commit: str, began: list[str]) -> bool:
            """Whether a commit comes after one of this instance's setups."""
            return any(git(copy, "merge-base", "--is-ancestor", setup, commit, check=False).returncode == 0
                       for setup in began)

        def tidy(main: str) -> None:
            """Remove, where the instance is kept, the branches that waited beside
            its main branch, once the main branch holds all of each. Left
            there, every place would go on bringing one in, whatever became of
            its history since. Only a branch that began from this
            instance's setup is the instance's to remove, never the one the remote
            itself starts from, and only where it still is as this place saw
            it: one that has been sent more since stays."""
            listed = text(git(copy, "for-each-ref", "--format=%(refname) %(objectname)", f"--merged={tracked(main)}",
                              tracked("").rstrip("/"))).splitlines()
            waited = dict(line.split() for line in listed)
            for ref in (tracked("HEAD"), tracked(main)):
                waited.pop(ref, None)
            began = setup_commits() if waited else []
            waited = {ref[len(tracked("")):]: commit for ref, commit in waited.items() if began_here(commit, began)}
            if not waited:
                return
            asked = git(copy, "ls-remote", "--symref", remote, "HEAD", check=False, timeout=60)
            starts = re.search(r"(?m)^ref: refs/heads/(\S+)\tHEAD$", asked.stdout.decode(errors="replace"))
            if asked.returncode != 0 or not starts:
                return  # where the remote starts from cannot be told: nothing is removed
            waited.pop(starts.group(1), None)
            if not waited:
                return
            said = git(copy, "push", "--porcelain", remote,
                       *(f"--force-with-lease=refs/heads/{name}:{commit}" for name, commit in waited.items()),
                       *(f":refs/heads/{name}" for name in waited), check=False, timeout=60)
            removed = sorted(name for name in waited
                             if f"-\t:refs/heads/{name}\t" in said.stdout.decode(errors="replace"))
            for name in removed:
                git(copy, "update-ref", "-d", tracked(name), check=False)
            if removed:
                result["tidied"] = removed

        def take_in_others(main: str) -> bool:
            """Bring in what another place could only send to a branch of its
            own: each of the remote's other branches that holds something
            this place does not have, and began from this instance's setup, the
            commit that first added manifest.json. Where both changed the
            same lines, what is here stands. A clone that holds only the
            latest of the history takes a branch that parted before then for
            another history, and leaves it for a place that holds it all.
            False when files not committed here stood in the way."""
            listed = text(git(copy, "for-each-ref", "--sort=-committerdate", "--format=%(refname)",
                              "--no-merged=HEAD", tracked("").rstrip("/"))).splitlines()
            listed = [ref for ref in listed if ref not in (tracked("HEAD"), tracked(branch), tracked(main))]
            began = setup_commits() if listed else []
            for ref in listed:
                if not began_here(ref, began):
                    continue  # another history: not a place of this instance
                if not count(f"HEAD..{ref}"):
                    continue  # a branch brought in before this one already held it
                if not take_in(ref, keep_here=True):
                    return False
                result["also_from"] = [*result.get("also_from", []), ref[len(tracked("")):]]
            return True

        def holds_it() -> bool:
            """Whether the remote, once fetched, has this instance already: one of
            its branches comes after one of this instance's setups. A clone
            that holds only the latest of the history, which may not join up
            with what was fetched, fetches the rest before it says no."""
            def found() -> bool:
                began = setup_commits()
                listed = text(git(copy, "for-each-ref", "--format=%(refname)", tracked("").rstrip("/"))).splitlines()
                return any(began_here(ref, began) for ref in listed if ref != tracked("HEAD"))

            if found():
                return True
            if text(git(copy, "rev-parse", "--is-shallow-repository", check=False)) != "true":
                return False
            git(copy, "fetch", "--quiet", "--unshallow", remote, f"+refs/heads/*:{tracked('*')}",
                check=False, timeout=120)
            return found()

        # Whether the remote would not take what is here on its main branch, as it stands.
        refused = False
        # In a clone with no note yet, what the place holds is looked at before anything is sent.
        noted = looked_at(copy) is not None
        main = known_main() if args.action == "push" and noted else None
        if main and apart(main):
            if send(main):
                print(json.dumps({**result, **({"other_branch": main} if main != branch else {}), "pushed": True},
                                 indent=2))
                return 0
            refused = True

        main = None
        for attempt in range(2):
            if git(copy, "fetch", "--quiet", "--prune", remote, f"+refs/heads/*:{tracked('*')}",
                   check=False, timeout=60).returncode != 0:
                result["reached"] = False
                break
            if not noted:
                if not holds_it():
                    print(json.dumps({"look_again": True, **edited}, indent=2))
                    return 0
                note_looked_at(copy, leads)
                noted = True
            main = find_main()
            if main != branch:
                result["other_branch"] = main
            before = result.get("pulled", 0)
            if not ((not branch or take_in(tracked(branch))) and take_in(tracked(main)) and take_in_others(main)):
                main = None
                break
            if not apart(main):
                refused = False
                break
            if refused and main != branch and result.get("pulled", 0) == before:
                break  # refused as it stands, and nothing has come in since: this place may not send there
            if send(main):
                result["pushed"], refused = True, False
                break
            result["pushed"], refused = False, True
        if refused and main and result.get("reached") is not False:
            # Some places may send only to a branch of their own. What is here
            # is safe on this place's branch, and waits there for the main one.
            # So does what another place sent to a branch of its own, when
            # that is all the main branch lacks: nothing of this place's waits.
            sent = True
            if not waiting():
                result.pop("pushed", None)
            elif branch and main != branch:
                sent = result["pushed"] = send(branch)
            else:
                sent = result["pushed"] = False  # no branch of its own to send it to
            if sent:
                result["waiting_for_main"] = apart(main)
        elif main and result.get("reached") is not False and not refused and not apart(main):
            tidy(main)
        elif main is None and branch and result.get("uncommitted") is not None \
                and result.get("reached") is not False and waiting():
            # Files not committed here stood in the way of bringing the places
            # together. What is committed goes to this place's own branch
            # meanwhile, where the remote takes it as it stands, so that it is
            # safe where the instance is kept whatever becomes of this place.
            send(branch)
        if waiting():
            result["waiting_to_push"] = waiting()
    except GitFailed as error:
        print(error, file=sys.stderr)
        return 2

    try:
        print(json.dumps({**result, **edited}, indent=2, ensure_ascii=False))
    except UnicodeEncodeError:
        print(json.dumps({**result, **edited}, indent=2))  # a file name that is not UTF-8
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # noqa: BLE001
        # Not git's doing, and a traceback is never what an assistant is left
        # to read: one plain line, and what was being brought together has
        # been put back as it was.
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(2)
