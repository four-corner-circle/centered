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
"""Keep a person's writing, in a repository of its own, apart from their records.

    keep_apart.py look WHERE [--copy COPY]
        Say whether the folder WHERE is a place their writing may go: a git
        repository of its own, and private. When it is, and their records
        name it, bring in what was saved there from another place.

    keep_apart.py save WHERE -m "WHAT CHANGED" FILE... [--theirs] [--copy COPY]
        Look again, read what is new in the files named, commit those files
        and nothing else, with the names line, and send them on. A folder
        stands for everything in it. Nothing is committed when the place may
        not be used, or when something new belongs in the records:

            record  a file of theirs, such as a log or a person's page, or
                    the notes on a piece
            link    a link to something in the records
            field   a line at the top of a page that only a record has
            line    five words or more that a record says too
            mark    words still marked as the assistant's, on a page that
                    says "publish: true"

        What the person wrote there themself, as part of the piece, is let
        through with --theirs, when it was held back as a field or a line.

COPY is a folder in the repository the person's instance is in, or in the instance
itself; without it, the one you are in.
In records/interests/, the about.md of a folder of theirs names the repository
its writing is in as "repository:", with "privacy: attested" beside it when
they gave their word that it is private, or "privacy: public" when they asked
for it to be public. Both commands go by that. No file they have typed in and
not saved yet is ever changed.

Each prints one JSON object. "ok" says whether the place may be used, "kind"
and "why" what it is, and "folders" which of theirs name it. For save, "found"
is what kept it back, "saved" the commit, and "sent" whether that has reached
the main branch of where the repository is kept. "waits" says what stands in
the way of bringing in or sending. "both" names the files where another place
had changed the same lines: each has both ways of saying it, one below the
other.

Exit codes:
  0  the place may be used; for save, it is saved, or there was nothing new
  1  something new belongs in the records; nothing was saved
  2  bad usage, or git refused
  4  the place may not be used; nothing was saved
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

FIELD = re.compile(r"^([A-Za-z_][\w-]*):[ \t]*(.*?)[ \t]*$")
TOP_OF_PAGE = re.compile(r"\A---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", re.DOTALL)
LINK = re.compile(r"(?<![\w/.-])(?:personhood|interests)/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)+")
NOTES = "## Notes, not part of the piece"  # the heading that writing puts over what is kept in the records
STATES = {"open", "started", "waiting", "paused", "done", "retired", "cancelled"}
RECORDS_ONLY = {"template", "to_me", "sensitivity", "best_guess"}
WORDS = 5  # a line shorter than this could be anyone's


def setup_script():
    """The script of the setup skill, which judges how private a place is."""
    path = Path(__file__).resolve().parents[2] / "centered-setup" / "scripts" / "setup_instance.py"
    spec = importlib.util.spec_from_file_location("centered_setup_instance", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["centered_setup_instance"] = module
    spec.loader.exec_module(module)
    return module


def git(folder: Path, *words: str, told: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *words], cwd=folder, capture_output=True, text=True, errors="replace",
                          stdin=subprocess.DEVNULL, env={**os.environ, **(told or {})})


def fields(text: str) -> dict[str, str]:
    """What is at the top of a page, between its two --- lines."""
    found = TOP_OF_PAGE.match(text)
    lines = map(FIELD.match, found.group(1).splitlines()) if found else ()
    return {line.group(1): line.group(2).strip("\"'") for line in lines if line}


def one_spelling(address: str, beside: Path) -> str:
    """An address, or a folder named from the instance, so that two can be compared."""
    address = re.sub(r"(?:\.git)?/*$", "", address.strip())
    if re.match(r"(?i)(?!file:)[a-z][a-z0-9+.-]*://|[^/\\]+@[^/\\]+:", address):
        bare = re.sub(r"(?i)^[a-z][a-z0-9+.-]*://", "", address)
        return re.sub(r"^[^/@]*@", "", bare).replace(":", "/", 1).lower()
    return str((beside / Path(re.sub(r"^file://", "", address)).expanduser()).resolve())


def folders_kept_in(copy: Path, top: Path) -> dict[str, dict[str, str]]:
    """The folders of theirs whose about.md names this repository, with what it says."""
    pages = {page: fields(page.read_text(encoding="utf-8", errors="replace"))
             for page in sorted((copy / "records" / "interests").glob("*/about.md"))}
    pages = {page: said for page, said in pages.items() if said.get("repository")}
    if not pages:
        return {}
    names = {one_spelling(str(top), copy), *(one_spelling(line.split()[1], copy) for line in
                                             git(top, "remote", "-v").stdout.splitlines() if len(line.split()) > 1)}
    return {page.parent.name: said for page, said in pages.items() if one_spelling(said["repository"], copy) in names}


def look(setup, copy: Path, where: Path) -> tuple[dict, Path]:
    said = git(where, "rev-parse", "--show-toplevel") if where.is_dir() else None
    if said is None or said.returncode != 0:
        return {"ok": False, "kind": "none", "why": "There is no git repository there."}, where
    top = Path(said.stdout.strip()).resolve()
    judged = setup.look(top / setup.HIDDEN)  # that repository, and any instance it holds
    if (top == copy or top in copy.parents or copy in top.parents or judged["kind"] in ("reference", "fork")
            or any(judged.get(sign) for sign in ("set_up", "set_up_there", "set_up_before", "trying"))):
        return {"ok": False, "kind": "copy", "why": "This is Centered, or the repository an instance of it is in. Writing "
                "kept apart goes in a repository of its own, beside that one."}, top
    noted = folders_kept_in(copy, top)
    word = next((page["privacy"] for page in noted.values() if page.get("privacy")), None)
    ok = judged["kind"] in ("private", "local-only") or (judged["kind"], word) in (("unknown", "attested"),
                                                                                  ("public", "public"))
    # Setup says of a place with no remote what that means for an instance. This is no instance.
    why = "There is no remote, so it exists only on this machine." if judged["kind"] == "local-only" else judged["why"]
    return {"ok": ok, "kind": judged["kind"], "why": why,
            "folders": sorted(noted), **({"their_word": word} if word else {})}, top


def plain(text: str) -> str:
    return " ".join(re.findall(r"\w+", text.lower()))


def sentences(value: object) -> list[str]:
    """The sentences in a page, or in a line of a log, its names left out."""
    if isinstance(value, dict):
        return [each for key, item in value.items() if key not in ("name", "title") for each in sentences(item)]
    if isinstance(value, list):
        return [each for item in value for each in sentences(item)]
    parts = re.split(r"(?<=[.!?;])\s+|\n\s*\n|\n(?=\s*(?:[-*|#>]|\d+\.\s))", value) if isinstance(value, str) else []
    return [part for part in map(plain, parts) if len(part.split()) >= WORDS]


def kept(copy: Path, writing: set[str]) -> dict[str, str]:
    """Every sentence the records hold, with the file it is in. The pages of
    the pieces themselves are writing, and are left out."""
    records, found = copy / "records", {}
    for path in sorted(records.rglob("*.*")):
        parts = path.relative_to(records).parts
        if path.suffix not in (".md", ".json", ".jsonl") or not path.is_file() or (
                parts[0] == "interests" and parts[1] in writing and "pieces" in parts[2:3]):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        top = TOP_OF_PAGE.match(text)
        held = [TOP_OF_PAGE.sub("", text)] if path.suffix == ".md" else []
        held += [re.sub(r"^\s*(?:-\s+|[\w-]+:\s+)+", "", line) for line in (top.group(1).splitlines() if top else ())]
        for line in [] if held else text.split("\n") if path.suffix == ".jsonl" else [text]:
            try:
                held.append(json.loads(line))
            except ValueError:
                continue
        for each in sentences(held):
            found.setdefault(each, path.relative_to(copy).as_posix())
    return found


def named(top: Path, copy: Path, name: str) -> str | None:
    """A file or a folder as git names it there, given from the top of the
    repository or from the instance; None when there is no such thing."""
    for beside in (top, copy):
        path = Path(os.path.normpath(beside / name))
        if path == top or top in path.parents:
            name = path.relative_to(top).as_posix()
            if path.exists() or git(top, "ls-files", "--error-unmatch", "--", name).returncode == 0:
                return name
    return None


def changed(top: Path, names: list[str]) -> list[str]:
    """The files that differ from what was last saved, among those named or in a folder named."""
    given = [git(top, "diff", "--name-only", "-z", "HEAD", "--", *names),
             git(top, "ls-files", "--others", "--exclude-standard", "-z", "--", *names)]
    if given[0].returncode != 0:  # nothing has been saved here yet
        given[0] = git(top, "ls-files", "-z", "--", *names)
    return sorted({name for each in given for name in each.stdout.split("\0") if name})


def belongs(setup, top: Path, name: str, held: dict[str, str], agent: str) -> list[dict]:
    """What is new in a file and belongs in the records, or may not be published."""
    path = top / name
    before = git(top, "show", f"HEAD:{name}")
    if not path.is_file():
        return []
    data = path.read_bytes()
    if before.returncode != 0 and (path.suffix == ".jsonl" or "personhood" in Path(name).parts
                                   or path.name == "manifest.json" and setup.lists_skills(data)
                                   or path.name == "settings.md" and setup.PRIVACY_LINE.search(data)):
        return [{"file": name, "kind": "record", "what": path.name}]
    if b"\0" in data:  # a picture, or a file of an app's own
        return []
    old, text = before.stdout if before.returncode == 0 else "", data.decode("utf-8", errors="replace")
    was, now, known = fields(old), fields(text), set(old.splitlines())
    new = "\n".join("" if line in known else line for line in text.splitlines())
    spoken = f" {plain(new)} "
    marks = re.findall(rf"\[{re.escape(agent)}:[^\n]{{0,60}}", text, re.IGNORECASE) if (
        now.get("publish", "").lower() == "true") else []
    return [
        *({"file": name, "kind": "record", "what": line} for line in new.splitlines() if line.strip() == NOTES),
        *({"file": name, "kind": "link", "what": link} for link in sorted(set(LINK.findall(new)))),
        *({"file": name, "kind": "field", "what": f"{key}: {value}"} for key, value in now.items()
          if was.get(key) != value and (key in RECORDS_ONLY or key == "state" and value in STATES)),
        *({"file": name, "kind": "line", "what": line, "kept_in": place} for line, place in held.items()
          if f" {line} " in spoken),
        *({"file": name, "kind": "mark", "what": mark} for mark in marks),
    ]


def whose(names: str) -> tuple[str, str]:
    """The person's name and the assistant's, from the names line."""
    return re.fullmatch(r"(?:(.*), a|A)ssisted by (.*)", names).groups(default="")


def as_theirs(person: str, *places: Path) -> dict[str, str]:
    """The writing is the person's, whoever's name this machine puts on a
    commit: what tells git so, with the address of theirs it has seen last."""
    if not person:
        return {}
    seen = [address for place in places for address in
            git(place, "log", "-200", "-F", f"--author={person} <", "--format=%ae").stdout.split()]
    return {"GIT_AUTHOR_NAME": person, "GIT_AUTHOR_EMAIL": next(iter(seen), "")}


def bring_in(top: Path, names: str, told: dict[str, str]) -> tuple[str | None, str, dict]:
    """Bring in what the main branch of where it is kept has, whatever branch
    this place is on: the remote, that branch, and what there is to say."""
    remote = next(iter(git(top, "remote").stdout.split()), None)
    here = git(top, "symbolic-ref", "--short", "-q", "HEAD").stdout.strip()
    if remote is None:
        return None, here, {}
    asked = git(top, "ls-remote", "--symref", remote, "HEAD")
    if asked.returncode != 0:  # it cannot be reached from here
        return remote, here or "main", {"waits": asked.stderr.strip()}
    said = re.search(r"^ref: refs/heads/(\S+)\s+HEAD$", asked.stdout, re.M)
    if not said:  # nothing has been sent there yet
        return remote, here or "main", {}
    got, both = git(top, "fetch", "-q", remote, said.group(1)), []
    if got.returncode == 0 and git(top, "merge-base", "--is-ancestor", "FETCH_HEAD", "HEAD").returncode != 0:
        for keep in ([], ["-c", "merge.default=union"]):  # git keeps every line changed in both, so no words are lost
            got = git(top, "-c", "merge.autoStash=false", *keep, "merge", "-q", "-m",
                      f"Bring in what was saved from another place\n\n{names}", "FETCH_HEAD", told=told)
            if got.returncode == 0:
                break
            both = [name for name in git(top, "diff", "--name-only", "-z", "--diff-filter=U").stdout.split("\0") if name]
            git(top, "merge", "--abort")
    if got.returncode != 0:
        return remote, said.group(1), {"waits": (got.stderr or got.stdout).strip()}
    return remote, said.group(1), {"both": both} if both else {}


def send(top: Path, names: str, told: dict[str, str]) -> dict:
    """Send what is here to that main branch, after bringing in what it has. Never forced."""
    remote, main, said = bring_in(top, names, told)
    if remote is None:
        return {}
    if "waits" in said:
        return {"sent": False, **said}
    pushed = git(top, "push", "-q", remote, f"HEAD:refs/heads/{main}")
    if pushed.returncode == 0:
        return {"sent": True, **said}
    here = git(top, "symbolic-ref", "--short", "-q", "HEAD").stdout.strip()
    if here and here != main and git(top, "push", "-q", "-u", remote, "HEAD").returncode == 0:
        return {"sent": False, **said, "waits": f"This place may send only to its own branch, {here}. It is there, "
                                                f"and not on {main} yet."}
    return {"sent": False, **said, "waits": pushed.stderr.strip()}


def save(setup, copy: Path, top: Path, result: dict, message: str, given: list[str], theirs: bool) -> int:
    names = setup.names_line(setup.read_settings(copy))
    person, agent = whose(names)
    files = changed(top, given)
    held = kept(copy, set(result["folders"]))
    found = [each for name in files for each in belongs(setup, top, name, held, agent)]
    found += [{"file": None, "kind": "line", "what": line, "kept_in": place} for line, place in held.items()
              if f" {line} " in f" {plain(message)} "]
    found = [each for each in found if not (theirs and each["kind"] in ("field", "line"))]
    done = {**result, "saved": None, "found": found}
    if files and not found:
        setup.give_identity(top, person or agent)
        told = as_theirs(person, top, copy)
        for words in (["add", "--", *files], ["commit", "-q", "-m", f"{message}\n\n{names}", "--", *files]):
            ran = git(top, *words, told=told)
            if ran.returncode != 0:
                print((ran.stderr or ran.stdout).strip(), file=sys.stderr)
                return 2
        done["saved"] = git(top, "rev-parse", "--short", "HEAD").stdout.strip()
        done.update(send(top, names, told))
    print(json.dumps(done, indent=2, ensure_ascii=False))
    return 1 if found else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keep a person's writing, in a repository of its own, apart from their records.",
        epilog="Exit codes:" + __doc__.split("Exit codes:")[1],
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["look", "save"])
    parser.add_argument("where", type=Path, help="the folder their writing repository is in")
    parser.add_argument("files", nargs="*", help="with save: the files to save, named from the top of that repository")
    parser.add_argument("-m", "--message", default="", help="with save: what changed, in a few plain words")
    parser.add_argument("--theirs", action="store_true",
                        help="with save: the person wrote the fields and lines held back there themself")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the person's instance")
    args = parser.parse_intermixed_args()

    setup = setup_script()
    start = args.copy.expanduser().resolve()
    copy = next((folder for folder in setup.places(start) if all(setup.signs(folder))), None)
    if copy is None:
        print("No set-up instance of Centered was found here. Name one with --copy.", file=sys.stderr)
        return 2
    result, top = look(setup, copy, args.where.expanduser().resolve())
    if args.action == "look" or not result["ok"]:
        if result["ok"] and result["folders"]:
            names = setup.names_line(setup.read_settings(copy))
            result.update(bring_in(top, names, as_theirs(whose(names)[0], top, copy))[2])
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["ok"] else 4
    if not args.files or not args.message.strip():
        print("save needs -m with what changed, and the files to save.", file=sys.stderr)
        return 2
    if not result["folders"]:
        print("No folder of theirs names this repository yet: put its address on the folder's about.md first, as "
              "\"repository:\".", file=sys.stderr)
        return 2
    given = [named(top, copy, name) for name in args.files]
    if None in given:
        print(f"There is no {args.files[given.index(None)]} in that repository.", file=sys.stderr)
        return 2
    return save(setup, copy, top, result, args.message.strip(), given, args.theirs)


if __name__ == "__main__":
    sys.exit(main())
