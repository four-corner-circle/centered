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

Every published skill comes from one repository, four-corner-circle/centered,
and a copy holds all of them. A "sources" list in settings.json replaces that
repository and is there for testing. An entry is "owner/name" on GitHub, or a
path to a local checkout (a relative path starts at the top of the copy).

A skill published after the copy was made arrives with the next "update" that
is run without names. A skill the person had removed does not: "remove" notes
its name under "removed" in manifest.json, and it stays away until "add"
brings it back.

Skills used to be published from three repositories. A copy set up then is
brought over by "update": a skill installed from one of the other two is
taken from Centered from then on, and the lists of available skills kept for
those two are removed from catalogs/.

Core, interest and shared skills are read-only in a personal copy: they
change only by update. So that a slip cannot change one, "add" and "update"
take write permission away from the files of every such skill. A user skill
is the person's own and is left as it is.

A change can still be forced into one of them by hand. "update" does not
leave it there and does not lose it: it writes what was changed to
set-aside/<skill>-<version>.md, a plain-text file in the copy, puts the skill
back as published (at the newer version, when there is one), and lists it
under "put_back" with the path of that file. The published files come from
the copy's own git history when it holds them, and from the source otherwise.
If neither can supply them, the skill is left alone for now and is listed
only under "changed_here".

Three pages at the top of the copy are kept the same way: AGENTS.md,
CLAUDE.md and INSTALL.md. A source's catalog lists them with a fingerprint
each, and manifest.json notes the ones the copy holds. "check" and "update",
run without skill names, look at them too: a page that differs from what its
source now publishes is replaced, a page changed by hand is written to
set-aside/ and put back, and each is left read-only. Pages come only from the
first source, which is Centered itself. No other file at the top of the copy
is ever written this way, whatever a catalog lists, and a page of the
person's own such as AGENTS-user.md is never touched.

The script changes only skills/, catalogs/, set-aside/, manifest.json and
those three pages. It never touches records/ and never changes or removes a
user skill. It makes no commits.
"check" changes nothing at all. When updates are turned off in settings.json,
nothing is fetched by any action.

One JSON object is printed to standard output. Messages go to standard error.

Exit codes:
  0  done
  1  this is not a set-up personal copy (no manifest.json)
  2  bad usage
  3  a source that was needed could not be reached
  4  updates are turned off in settings.json; nothing was fetched or changed
  5  add, remove: the skill was refused (see "refused" in the output);
     nothing was changed
  6  add: no source offers a skill with this name
"""

from __future__ import annotations

import argparse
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
# Where interest and shared skills were published before they moved into Centered.
FORMER_SOURCES = ("centered-interests", "centered-shared")
PUBLISHED_TYPES = {"core", "interest", "shared"}
# The only files outside skills/ that an update may write, whatever a catalog lists.
PAGES = ("AGENTS.md", "CLAUDE.md", "INSTALL.md")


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


def fingerprint(files: dict[str, bytes]) -> str:
    """Fingerprint a skill's files, as defined in docs/catalog-and-manifest.md."""
    lines = [f"{hashlib.sha256(files[path]).hexdigest()}  {path}\n" for path in sorted(files)]
    return "sha256:" + hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


def digest(skill_dir: Path) -> str:
    return fingerprint(contents(skill_dir))


def published_before(copy: Path, name: str, wanted: str) -> dict[str, bytes] | None:
    """The files of a skill as they were published, found in the copy's own history."""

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
              published: dict[str, bytes], changed: dict[str, bytes]) -> str:
    """Write what was changed by hand in a skill to a plain-text file. Returns its path."""
    parts = differences(published, changed)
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
        f"The `{name}` skill comes from Centered, and skills that come from Centered",
        "change only by update. It was changed by hand in this copy, so it has been",
        "put back as published. What was changed is kept below, so nothing is lost.",
        "A line starting `-` was in the published skill; a line starting `+` is what",
        "the change had in its place.",
        "",
        *parts,
    ])
    return keep_aside(copy, f"{name}-{version}", text)


def set_page_aside(copy: Path, path: str, published: bytes, changed: bytes) -> str:
    """Write what was changed by hand in a page to a plain-text file. Returns its path."""
    text = "\n".join([
        "---",
        f"name: A change made by hand to {path}",
        f"page: {path}",
        "---",
        "",
        f"# A change made by hand to `{path}`",
        "",
        f"`{path}` comes from Centered and changes only by update. It was changed by",
        "hand in this copy, so it has been put back as published. What was changed is",
        "kept below, so nothing is lost. A line starting `-` was in the published",
        "page; a line starting `+` is what the change had in its place. Standing",
        "instructions of the person's own belong in `AGENTS-user.md`.",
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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Keep the skills in a personal Centered copy in step with their sources.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["list", "check", "update", "add", "remove"])
    parser.add_argument("names", nargs="*", help="skill names, where the action takes them")
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    args = parser.parse_args()
    if args.action in {"add", "remove"} and len(args.names) != 1:
        say(f"{args.action} takes exactly one skill name.")
        return 2

    copy = find_copy(args.copy.resolve())
    if copy is None:
        say("No manifest.json found: this is not a set-up personal copy.")
        return 1
    manifest = read_json(copy / "manifest.json", {})
    settings = read_json(copy / "settings.json", {})
    updates_on = settings.get("updates", "on") == "on"
    installed = {entry["name"]: entry for entry in manifest.get("skills", [])}
    # Published skills the person asked to have removed. An update does not bring one back.
    removed = {name for name in manifest.get("removed", []) if isinstance(name, str)}
    sources = Sources(copy, settings)
    result: dict = {"updates": "on" if updates_on else "off"}
    code = 0

    def save_manifest() -> None:
        manifest["skills"] = sorted(installed.values(), key=lambda e: e["name"])
        if removed:
            manifest["removed"] = sorted(removed)
        else:
            manifest.pop("removed", None)
        write_json(copy / "manifest.json", manifest)

    try:
        if args.action == "list":
            available = sources.available(fetch="missing" if updates_on else "no")
            result["installed"] = [
                {"name": e["name"], "type": e["type"], "version": e["version"]}
                for e in sorted(installed.values(), key=lambda e: e["name"])
            ]
            result["available"] = [
                {
                    **{k: e[k] for k in ("name", "type", "source", "description", "enhances") if k in e},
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
            else:
                clear(copy / "skills" / name)
                del installed[name]
                removed.add(name)
                save_manifest()
                result["removed"] = [name]

        elif not updates_on and args.action in {"update", "add"}:
            say("Updates are turned off in settings.json. Nothing was fetched or changed.")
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
                    result["refused"] = {name: "it is not a core, interest or shared skill"}
                    code = 5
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
                            {k: entry[k] for k in ("name", "type", "version", "source")}
                        ]

        else:  # check, update
            apply = args.action == "update"
            available = sources.available(fetch="yes" if updates_on else "no", save=apply)
            wanted = set(args.names) or set(installed)
            newer, changed_here, withdrawn, updated, refused, put_back = [], [], [], [], {}, []
            moved, added, new, settled = [], [], [], False
            # A skill listed both as installed and as removed, which can happen when a
            # copy is used from two places: its folder says which is true.
            for name in sorted(removed & set(installed)):
                if not apply:
                    continue
                if (copy / "skills" / name).is_dir():
                    removed.discard(name)
                else:
                    del installed[name]
                    wanted.discard(name)
                settled = True
            for name in sorted(wanted):
                entry = installed.get(name)
                if entry is None or entry["type"] not in PUBLISHED_TYPES:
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
                    arrival = {k: offered[k] for k in ("name", "type", "version")}
                    new.append(arrival)
                    if not apply:
                        continue
                    if (copy / "skills" / name).exists():
                        refused[name] = "a folder with this name is already here, and it is not from Centered"
                        continue
                    reason = install(copy, sources, offered)
                    if reason:
                        refused[name] = reason
                        continue
                    installed[name] = manifest_entry(offered)
                    added.append(arrival)

            # Lists kept for the two repositories that skills used to come from.
            stale = []
            if apply and not args.names and not sources.unreachable:
                current = {short_name(source) for source in sources.names}
                for former in FORMER_SOURCES:
                    kept = copy / "catalogs" / f"{former}.json"
                    if former not in current and kept.is_file():
                        kept.unlink()
                        stale.append(kept.relative_to(copy).as_posix())

            # The pages at the top of the copy, when no particular skill was asked for.
            pages_newer, pages_changed, pages_updated, pages_put_back, noted = [], [], [], [], False
            if not args.names:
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
            if moved:
                result["source_changed"] = moved
            if stale:
                result["catalogs_removed"] = stale
            result["changed_here"] = changed_here
            result["withdrawn"] = withdrawn
            if not args.names:
                result["pages_updated" if apply else "pages_newer"] = pages_updated if apply else pages_newer
                result["pages_changed_here"] = pages_changed
            if apply:
                result["put_back"] = put_back
                if not args.names:
                    result["pages_put_back"] = pages_put_back
                if refused:
                    result["refused"] = refused
        if args.action in {"add", "update"}:
            for name, entry in installed.items():
                if entry["type"] in PUBLISHED_TYPES and (copy / "skills" / name).is_dir():
                    read_only(copy / "skills" / name)
            for page in manifest.get("pages", []):
                path = copy / str(page.get("path"))
                if page.get("path") in PAGES and path.is_file():
                    path.chmod(path.stat().st_mode & ~0o222)
        if sources.refreshed:
            result["catalogs_refreshed"] = sorted(set(sources.refreshed))
        if sources.unreachable:
            result["unreachable"] = sources.unreachable
    finally:
        sources.close()

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
