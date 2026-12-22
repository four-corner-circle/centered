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
"""Keep a personal Centered copy in step with the place it is kept.

A person may use their copy from more than one place: a phone, a computer,
a task that runs on a schedule. Each works on a copy of its own and they
meet at the repository's remote. Run from anywhere inside a set-up copy.

    sync_copy.py pull   before the first read or write of a conversation
    sync_copy.py push   after committing

Both do the same three things, in order: fetch what other places have
saved, bring it together with what is here, and send what is here. "push"
only skips the fetch when the remote takes the push at once.

A copy has one line of history, on its main branch: main, or, where the
remote has branches and none of that name, the branch the remote itself
starts from. Some places start every conversation on a branch of their
own. Whatever branch this place is on, what the main branch has is brought
in here, and what is here is sent to the main branch. Only when the remote
will not take it there, as where a place may send to its own branch alone,
does it go to this place's own branch, to wait. What another place could
only send to a branch of its own is brought in here as well, so that no
place is left without what the others saved: every branch of the remote
that began from this copy's setup and holds something this place does not
have. A branch with any other history is not this copy's, and is left
alone.

A branch that waited is removed from the remote once the main branch
holds all of it, by a place that may send to the main branch. Left there,
every place would go on bringing it in, whatever became of its history
since, and something the person had erased from the history would come
back. It is removed only as this place last saw it, so one that has been
sent more since stays, and the branch the remote itself starts from is
never removed.

All of that is for a copy that is the whole of its repository. Setup
refuses a folder inside a larger one, but a copy may have been kept that
way from before. That repository's branches, hooks and settings are not
the copy's, and it may be shared with other people. This script stands
aside there: it fetches, brings together and sends nothing, changes
nothing of the repository's, and prints only "inside".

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

Bringing together never rewrites history, and nothing is ever forced. A
send says where this place last saw the branch, and is taken only if the
branch is still there.

  - If only the remote has moved, this copy moves up to it.
  - If both have moved, they are merged in one commit, which ends with the
    Skill line and the names line like every other commit in the copy.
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
      * anything else that comes from Centered (a published skill, a
        list of available skills, settings.md, AGENTS.md and
        CLAUDE.md) takes the remote's version.
    No file is ever left holding conflict markers. When what is brought in
    is another place's own branch, "the remote's version" above is the one
    already here instead: this place holds the copy's main line by then,
    and a branch that waited beside it does not put that line's skills,
    pages or choices back to what they were.

Nothing is fetched or sent when the copy was set up with no remote and
has one now ("look_again"): where the copy lives has changed, and that
is looked at before anything else. Nothing is merged while files here are
changed and not committed; they are listed and left alone, and what is
committed here goes to this place's own branch meanwhile, where the remote
takes it as it stands. "pull" ends by making the published skills and
pages read-only again, since git does not carry that from one place to
another.

The main branch is replaced where the copy is kept for one thing only:
the person had something erased from the history. A place that still
holds the old history never brings it back. With nothing of its own saved
on it, it moves to the new history. What it did save there and never sent
is listed, and nothing is done.

A place may be on no branch at all, where an app checked out a commit by
itself. It is kept in step like any other: what the main branch has is
brought in, and what is saved here is sent to the main branch. Only the
branch of its own to fall back on is missing.

One JSON object is printed to standard output. Keys that have nothing to
say are left out.

    remote           false when the copy has no remote: nothing to do
    inside           true when the copy is a folder inside a larger repository:
                     nothing was done, and nothing is, until it has one of
                     its own
    look_again       true when the copy has gained a remote since setup
    replaced         true when the main branch was replaced where the copy is
                     kept, as it is when something is erased from the history,
                     and this place still held the old one. With nothing else
                     beside it, this place has moved to the new history
    kept_here        beside replaced: commits this place made on the old
                     history and never sent, oldest first. Nothing was done
    reached          false when the remote could not be reached
    branch           the branch this place is on, left out where it is on none
    other_branch     the copy's main branch, when this place is on another:
                     what that branch has is brought in here, and what is
                     here is sent to it
    also_from        other branches of the remote whose changes were brought
                     in here: what a place could only send to its own branch
    tidied           branches removed from the remote, once its main branch
                     held all of each
    uncommitted      files changed here and not committed, when that
                     stopped the two from being brought together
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
    pages_changed    AGENTS.md, AGENTS-user.md or CLAUDE.md,
                     when what was brought in changed them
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
  1  this is not a set-up personal copy (no manifest.json above here)
  2  git failed in a way this script does not handle; the copy was put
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

PUBLISHED_TYPES = {"core", "method", "interest", "shared"}
# An address on GitHub: github.com as the host, not the tail of another host's name.
GITHUB = re.compile(r"(?:^|[/@.])github\.com[:/]", re.IGNORECASE)
# What a new repository may start with, before a copy is kept in it.
NEW_REPOSITORY = {".gitignore", ".gitattributes", "README", "README.md", "LICENSE", "LICENSE.md", "LICENSE.txt"}
PAGES = ("AGENTS.md", "CLAUDE.md")
SHOWN_PAGES = (*PAGES, "AGENTS-user.md")


class GitFailed(Exception):
    pass


def find_copy(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file():
            return folder
    return None


def alone(copy: Path) -> bool:
    """Whether the copy is the whole of its git repository. It may also be a
    folder inside a larger one, a project's or one the person keeps many
    things in, from before setup refused such a folder. That repository's
    branches, hooks and settings are not the copy's to bring together, to
    send or to change. Git is asked where the folder is inside its
    repository, and says nothing at the top of one: two paths are not
    compared, which a link or an odd name can make differ."""
    asked = git(copy, "rev-parse", "--show-prefix", check=False)
    return asked.returncode != 0 or not asked.stdout.strip()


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


def names_line(copy: Path) -> str:
    """The line every commit in the copy ends with. The names are on the
    settings page; a copy from before they moved there has them in about-me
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
    """Write a file where it belongs, over one that is read-only too, as a
    published skill's files are in a copy that holds them. It is left as
    it was found: read-only again."""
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
    to the copy later is given the same, for this repository alone."""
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
    # installed now, the next update settles it by whether its folder is there.
    removed = {n for side in (ours, theirs) for n in side.get("removed", []) if isinstance(n, str)}
    if removed:
        theirs["removed"] = sorted(removed)
    return json.dumps(theirs, indent=2, ensure_ascii=False) + "\n"


def from_centered(path: str, published: set[str]) -> bool:
    """Whether a path holds something that comes from Centered, not the person's own."""
    parts = Path(path).parts
    if path in PAGES or path in {"settings.md", "manifest.json"} or parts[0] == "catalogs":
        return True
    if parts[0] == "skills":
        return len(parts) < 3 or parts[1] in published
    return False


def settle(copy: Path, today: str, keep_here: bool = False) -> dict:
    """Settle every file both places changed. Leaves the merge ready to commit.

    Where one version has to stand, it is the one being brought in: the
    copy's main line, as the remote has it. With keep_here it is the one
    already here, since what is being brought in is then another place's
    own branch, and this place already holds the main line."""
    result: dict = {"joined": [], "both_kept": [], "stayed_removed": [], "kept_renamed": [], "took_remote": []}
    # A name is taken as the system holds it, so that one that is not UTF-8 comes back to git as it was.
    listed = git(copy, "diff", "--name-only", "--diff-filter=U", "-z").stdout
    unmerged = [os.fsdecode(name) for name in listed.split(b"\0") if name]
    stands = 2 if keep_here else 3
    manifest = read_json(stage(copy, stands, "manifest.json"), None) or read_json(
        (copy / "manifest.json").read_bytes(), {})
    published = {
        e.get("name") for e in manifest.get("skills", []) if isinstance(e, dict) and e.get("type") in PUBLISHED_TYPES
    }
    for path in unmerged:
        # "there" is the version that stands, and "here" the other one.
        base, here, there = (stage(copy, number, path) for number in ((1, 3, 2) if keep_here else (1, 2, 3)))
        target = copy / path
        if here is None or there is None:
            only = here if there is None else there
            if from_centered(path, published) and there is not None:
                put(target, there)
                git(copy, "add", "--", path)
                result["took_remote"].append(path)
            elif only is not None and base is None and not from_centered(path, published):
                # Not a removal: neither place had this before under this
                # name. One of them renamed a file or a folder, and git could
                # put it in one place only: under the name that place gave it,
                # or where a folder the other renamed now is. It is kept there,
                # as that place committed it where it committed it under this
                # name: for a file renamed two ways, what git holds instead is
                # its own try at joining the two, markers and all.
                side = "HEAD" if stage(copy, 2, path) is not None else "MERGE_HEAD"
                put(target, committed(copy, side, path) or only)
                git(copy, "add", "--", path)
                result["kept_renamed"].append(path)
            else:
                if target.exists():
                    if not os.access(target, os.W_OK):
                        target.chmod(target.stat().st_mode | stat.S_IWUSR)
                    target.unlink()
                git(copy, "rm", "-q", "--cached", "--ignore-unmatch", "--", path)
                if only is not None:
                    # One place removed it and the other changed it. Where
                    # neither has it, it is the name both moved it from.
                    result["stayed_removed"].append(path)
            continue
        if path == "manifest.json" and (joined := join_manifest(here, there)) is not None:
            put(target, joined)
            result["took_remote"].append(path)
        elif from_centered(path, published):
            put(target, there)
            result["took_remote"].append(path)
        elif path.endswith(".jsonl"):
            put(target, join_lines(base, here, there))
            result["joined"].append(path)
        elif path.endswith(".md") and Path(path).parts[0] == "records":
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
                difference(path, there, here),
                "",
            ]))
            result["both_kept"].append({"path": path, "kept": path})
        else:
            put(target, there)
            folder = copy / "set-aside"
            folder.mkdir(exist_ok=True)
            stem = "two-versions-" + re.sub(r"[^a-z0-9]+", "-", Path(path).with_suffix("").as_posix().lower()).strip("-")
            aside, count = folder / f"{stem}.md", 1
            while aside.exists():
                count += 1
                aside = folder / f"{stem}-{count}.md"
            aside.write_text("\n".join([
                "---",
                f"name: Two versions of {path}",
                f"file: {path}",
                "---",
                "",
                f"# Two versions of `{path}`",
                "",
                f"`{path}` was changed in two places before they were brought together on",
                f"{today}. The file holds one version. The other differed as shown here: a",
                "line starting `-` is in the file, and a line starting `+` is what the other",
                "had.",
                "",
                difference(path, there, here),
                "",
            ]), encoding="utf-8")
            git(copy, "add", "--", aside.relative_to(copy).as_posix())
            result["both_kept"].append({"path": path, "kept": aside.relative_to(copy).as_posix()})
        git(copy, "add", "--", path)
    left = git(copy, "diff", "--name-only", "--diff-filter=U").stdout.strip()
    if left:
        raise GitFailed("some files could not be settled")
    return {key: value for key, value in result.items() if value}


def bring_together(copy: Path, upstream: str, today: str, keep_here: bool = False) -> dict | None:
    """Merge the remote's commits with the ones here, in one commit.

    Returns None, with nothing changed, when git would not start the merge
    because of a file here that is not committed. keep_here is as for
    settle().

    What is here and what is being brought in may have no beginning in
    common: the copy was set up in a folder of its own, and the repository
    it is kept in was begun with a page or two, as a host offers to. Those
    are joined, and where both have a file of one name the copy's stands.
    Anything more there is another history, and nothing is done with it.
    """
    start = text(git(copy, "rev-parse", "HEAD"))
    more: list[str] = []
    if git(copy, "merge-base", "HEAD", upstream, check=False).returncode != 0:
        there = text(git(copy, "ls-tree", "--name-only", upstream)).splitlines()
        if not there or any(name not in NEW_REPOSITORY for name in there):
            raise GitFailed("what is kept there did not begin from this copy, and holds more than a new repository does")
        more, keep_here = ["--allow-unrelated-histories"], True
    # In English, whatever language git speaks here: what it says is read below.
    merged = git(copy, "merge", "--no-commit", "--no-ff", *more, upstream, check=False,
                 told={"LC_ALL": "C", "LANGUAGE": "C"})
    merging = git(copy, "rev-parse", "--verify", "--quiet", "MERGE_HEAD", check=False).returncode == 0
    if not merging:
        git(copy, "reset", "-q", "--hard", start, check=False)
        said = merged.stderr.decode(errors="replace").strip()
        if merged.returncode == 0 or "would be overwritten" in said:
            return None
        raise GitFailed(f"git merge: {said}")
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
        git(copy, "merge", "--abort", check=False)
        git(copy, "reset", "-q", "--hard", start, check=False)
        raise
    return {"merged": True, **result}


def protect(copy: Path) -> None:
    """Make what comes from Centered read-only again.

    Git does not carry that from place to place, so a file another place
    saved arrives here writable.
    """
    manifest = read_json((copy / "manifest.json").read_bytes(), {})
    files = [copy / str(e.get("path")) for e in manifest.get("pages", []) if isinstance(e, dict)]
    for entry in manifest.get("skills", []):
        if isinstance(entry, dict) and entry.get("type") in PUBLISHED_TYPES:
            files += (copy / "skills" / str(entry.get("name"))).rglob("*")
    for path in files:
        try:
            if path.is_file() and not path.is_symlink():
                path.chmod(path.stat().st_mode & ~0o222)
        except OSError:
            pass


def brought_in(copy: Path, before: str, after: str) -> dict:
    """What changed between two commits, by kind."""
    paths = [p for p in text(git(copy, "diff", "--name-only", before, after)).splitlines() if p]
    skills = sorted({Path(p).parts[1] for p in paths if p.startswith("skills/") and len(Path(p).parts) > 2})
    pages = [p for p in SHOWN_PAGES if p in paths]
    records = sum(1 for p in paths if p.startswith("records/"))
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
if [ -f settings.md ] && [ -f "$setup" ] && ! git diff --quiet HEAD -- settings.md 2>/dev/null; then
  python3 "$setup" settings --at-commit && git add settings.md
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
    """The hook, naming setup's script where it is kept: from the top of the
    copy when it is in the copy, so that the hook goes on working when the
    copy is moved, and in full when it is kept somewhere else, such as in a
    plugin whose folder is named for its version. Every pull and push writes
    the hook again if that place has changed, and until then a hook that
    names a script no longer there lets the commit go on unchecked. When
    the person keeps hooks of their own for every repository, the hook runs
    theirs after its check."""
    setup = Path(__file__).resolve().parents[2] / "centered-setup" / "scripts" / "setup_copy.py"
    try:
        named = setup.relative_to(copy.resolve()).as_posix()
    except ValueError:
        named = setup.as_posix()
    after = AFTER.format(theirs=shlex.quote(theirs.as_posix())) if theirs else ""
    return HOOK.format(setup=shlex.quote(named), after=after)


def keep_hook(copy: Path) -> None:
    """Make sure this clone checks the settings page at every commit. The
    hook is kept in the copy's own git folder and nowhere else. Where git is
    told to keep the hooks of every repository in one place of the person's,
    the copy is told to use its own folder, and the hook there runs the
    person's own from that place after its check; a hook of Centered's
    found in that place, where it would run for every repository, is taken
    away. A hook of the person's own in the copy's folder is left alone, and
    so is a place for hooks set for this copy alone."""
    try:
        common = Path(text(git(copy, "rev-parse", "--git-common-dir")))
        folder = (common if common.is_absolute() else copy / common).resolve() / "hooks"
        local = text(git(copy, "config", "--local", "--type=path", "--get", "core.hooksPath", check=False))
        if local and (Path(local) if Path(local).is_absolute() else copy / local).resolve() != folder:
            return
        theirs = None
        for scope in ("--global", "--system"):
            everywhere = text(git(copy, "config", scope, "--type=path", "--get", "core.hooksPath", check=False))
            if everywhere:
                kept_at = (Path(everywhere) if Path(everywhere).is_absolute() else copy / everywhere).resolve()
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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keep a personal Centered copy in step with the place it is kept.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["pull", "push"])
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    args = parser.parse_args()

    copy = find_copy(args.copy.resolve())
    if copy is None:
        print("No manifest.json here or above: this is not a set-up Centered copy.", file=sys.stderr)
        return 1

    # Inside a larger repository this script stands aside: nothing is fetched,
    # brought together or sent, and nothing of that repository's is changed.
    if not alone(copy):
        print(json.dumps({"inside": True}, indent=2))
        return 0

    result: dict = {}
    keep_hook(copy)
    # The person may have changed their settings page by hand since the last conversation.
    edited: dict = {}
    if args.action == "pull" and subprocess.run(["git", "status", "--porcelain", "--", "settings.md"], cwd=copy,
                                                capture_output=True, text=True).stdout.strip():
        edited = {"settings_edited": True}
    try:
        remotes = text(git(copy, "remote")).split()
        if not remotes:
            print(json.dumps({"remote": False, **edited}, indent=2))
            return 0
        remote = "origin" if "origin" in remotes else remotes[0]
        settings = read_settings(copy)
        if settings.get("privacy") == "local":
            print(json.dumps({"look_again": True, **edited}, indent=2))
            return 0

        # The branch by its whole name: git's short one is "heads/NAME" beside
        # a tag called NAME. A place may be on no branch at all, where an app
        # checked out a commit by itself: what is saved there goes to the
        # copy's main branch like anything else.
        head = text(git(copy, "symbolic-ref", "--quiet", "HEAD", check=False))
        branch = head[len("refs/heads/"):] if head.startswith("refs/heads/") else ""
        if branch:
            result["branch"] = branch
        give_identity(copy)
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
            """The copy's main branch, as far as this place knows without asking the remote."""
            if has(tracked("main")):
                return "main"
            head = text(git(copy, "symbolic-ref", "--quiet", tracked("HEAD"), check=False))
            name = head[len(tracked("")):] if head.startswith(tracked("")) else ""
            return name if name and has(tracked(name)) else None

        def find_main() -> str:
            """The copy's main branch, once the remote has been fetched: main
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
            that branch now is, which git does only in a clone made to follow it.

            Where this place holds all it last saw of that branch, the send
            says where it saw it, and the remote takes it only if the branch
            is still there. That is git's lease, and nothing is forced by it
            here: such a send only adds to what was seen. It is what stops a
            place from sending an old history back after the branch was
            replaced with an earlier state of itself."""
            head = text(git(copy, "rev-parse", "HEAD"))
            seen = text(git(copy, "rev-parse", "--verify", "--quiet", tracked(name), check=False))
            holds = seen and git(copy, "merge-base", "--is-ancestor", seen, "HEAD", check=False).returncode == 0
            lease = [f"--force-with-lease=refs/heads/{name}:{seen}"] if holds else []
            if git(copy, "push", "--quiet", "--set-upstream", *lease, remote, f"HEAD:refs/heads/{name}",
                   check=False, timeout=60).returncode != 0:
                return False
            git(copy, "update-ref", tracked(name), head, check=False)
            return True

        def changed_here(untracked: bool) -> list[str]:
            listed = git(copy, "status", "--porcelain", "--untracked-files=" + ("normal" if untracked else "no"))
            return [line[3:] for line in listed.stdout.decode(errors="replace").splitlines() if line]

        def take_in(ref: str, keep_here: bool = False) -> bool:
            """Bring in what a remote branch has. False when files not
            committed here stood in the way. keep_here is as for settle()."""
            behind = count(f"HEAD..{ref}") if has(ref) else 0
            if not behind:
                return True
            before = text(git(copy, "rev-parse", "HEAD"))
            if count(f"{ref}..HEAD") == 0:
                if git(copy, "merge", "--quiet", "--ff-only", ref, check=False).returncode != 0:
                    result["uncommitted"] = changed_here(untracked=True)
                    return False
            else:
                unsaved = changed_here(untracked=False)
                together = None if unsaved else bring_together(copy, ref, today, keep_here)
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

        def setup_commit() -> str | None:
            """The commit this copy began with: the oldest that added
            manifest.json. Asked for with git told to show a first commit's
            changes, which a setting of the person's own may have turned off."""
            listed = text(git(copy, "-c", "log.showRoot=true", "log", "--diff-filter=A", "--format=%H", "--",
                              "manifest.json")).split()
            return listed[-1] if listed else None

        def tidy(main: str) -> None:
            """Remove, where the copy is kept, the branches that waited beside
            its main branch, once the main branch holds all of each. Left
            there, every place would go on bringing one in, whatever became of
            its history since: something the person had erased from the
            history would come back. Only a branch that began from this
            copy's setup is the copy's to remove, never the one the remote
            itself starts from, and only where it still is as this place saw
            it: one that has been sent more since stays."""
            listed = text(git(copy, "for-each-ref", "--format=%(refname) %(objectname)", f"--merged={tracked(main)}",
                              tracked("").rstrip("/"))).splitlines()
            waited = dict(line.split() for line in listed)
            for ref in (tracked("HEAD"), tracked(main)):
                waited.pop(ref, None)
            began = setup_commit() if waited else None
            waited = {ref[len(tracked("")):]: commit for ref, commit in waited.items()
                      if began and git(copy, "merge-base", "--is-ancestor", began, commit, check=False).returncode == 0}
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
            this place does not have, and began from this copy's setup, the
            commit that first added manifest.json. Where both changed the
            same lines, what is here stands. A clone that holds only the
            latest of the history takes a branch that parted before then for
            another history, and leaves it for a place that holds it all.
            False when files not committed here stood in the way."""
            listed = text(git(copy, "for-each-ref", "--sort=-committerdate", "--format=%(refname)",
                              "--no-merged=HEAD", tracked("").rstrip("/"))).splitlines()
            listed = [ref for ref in listed if ref not in (tracked("HEAD"), tracked(branch), tracked(main))]
            began = setup_commit() if listed else None
            for ref in listed if began else []:
                if git(copy, "merge-base", "--is-ancestor", began, ref, check=False).returncode != 0:
                    continue  # another history: not a place of this copy
                if not count(f"HEAD..{ref}"):
                    continue  # a branch brought in before this one already held it
                if not take_in(ref, keep_here=True):
                    return False
                result["also_from"] = [*result.get("also_from", []), ref[len(tracked("")):]]
            return True

        # Whether the remote would not take what is here on its main branch, as it stands.
        refused = False
        main = known_main() if args.action == "push" else None
        if main and apart(main):
            if send(main):
                print(json.dumps({**result, **({"other_branch": main} if main != branch else {}), "pushed": True},
                                 indent=2))
                return 0
            refused = True

        main = None
        for attempt in range(2):
            knew = known_main()
            was = text(git(copy, "rev-parse", "--verify", "--quiet", tracked(knew), check=False)) if knew else ""
            if git(copy, "fetch", "--quiet", "--prune", remote, f"+refs/heads/*:{tracked('*')}",
                   check=False, timeout=60).returncode != 0:
                result["reached"] = False
                break
            main = find_main()
            if main != branch:
                result["other_branch"] = main
            if was and main == knew and count(f"{tracked(main)}..HEAD") \
                    and git(copy, "merge-base", "--is-ancestor", was, tracked(main), check=False).returncode != 0:
                # The main branch was replaced where the copy is kept, which is
                # done for one thing only: the person had something erased from
                # its history, from another place. What this place still holds
                # of the old history is never brought back. With nothing of its
                # own saved on it, this place moves to the new history, unless
                # a file here stands in the way. What it did save on the old
                # one is for the assistant to carry over: nothing is done.
                result["replaced"] = True
                mine = text(git(copy, "rev-list", "--reverse", "--abbrev-commit", "HEAD", "--not", tracked(main),
                                was)).split()
                if mine:
                    result["kept_here"] = mine
                elif git(copy, "reset", "-q", "--keep", tracked(main), check=False).returncode != 0:
                    result["uncommitted"] = changed_here(untracked=True)
                if mine or "uncommitted" in result:
                    main = None
                    break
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
        elif main is None and branch and result.get("uncommitted") is not None and not result.get("replaced") \
                and result.get("reached") is not False and waiting():
            # Files not committed here stood in the way of bringing the places
            # together. What is committed goes to this place's own branch
            # meanwhile, where the remote takes it as it stands, so that it is
            # safe where the copy is kept whatever becomes of this place.
            send(branch)
        if waiting() and not (result.get("replaced") and main is None):
            result["waiting_to_push"] = waiting()
    except GitFailed as error:
        print(error, file=sys.stderr)
        return 2
    except (OSError, ValueError) as error:
        # Not git's doing, and not a reason to show a person a traceback:
        # what was being brought together has been put back as it was.
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        return 2

    if args.action == "pull":
        protect(copy)
    try:
        print(json.dumps({**result, **edited}, indent=2, ensure_ascii=False))
    except UnicodeEncodeError:
        print(json.dumps({**result, **edited}, indent=2))  # a file name that is not UTF-8
    return 0


if __name__ == "__main__":
    sys.exit(main())
