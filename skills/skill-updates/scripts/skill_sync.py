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

    skill_sync.py list             installed skills, and available ones not installed
    skill_sync.py check            what would change; changes no skill
    skill_sync.py update [NAME..]  take newer versions of installed skills
    skill_sync.py add NAME         bring in a skill that is available but not installed
    skill_sync.py remove NAME      remove an interest or shared skill

Skills come from the repositories listed under "sources" in settings.json, or
from the three Four-Corner Circle repositories when that list is absent. An
entry is "owner/name" on GitHub, or a path to a local checkout (a relative
path starts at the top of the copy).

A skill that has been changed by hand in this copy is never overwritten. The
first time an update to it is held back, "update" lists it under "held_back"
and notes the version in manifest.json, so the person is told once and not
every time.

Core, interest and shared skills are read-only in a personal copy: they
change only by update. So that a slip cannot change one, "add" and "update"
take write permission away from the files of every such skill. A user skill
is the person's own and is left as it is.

The script changes only skills/, catalogs/ and manifest.json. It never touches
records/ and never changes or removes a user skill. It makes no commits.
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
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_SOURCES = [
    "four-corner-circle/centered",
    "four-corner-circle/centered-interests",
    "four-corner-circle/centered-shared",
]
PUBLISHED_TYPES = {"core", "interest", "shared"}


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


def digest(skill_dir: Path) -> str:
    """Fingerprint a skill's files, as defined in docs/catalog-and-manifest.md."""
    lines = []
    for path in sorted(skill_files(skill_dir), key=lambda p: p.relative_to(skill_dir).as_posix()):
        file_hash = hashlib.sha256(path.read_bytes()).hexdigest()
        lines.append(f"{file_hash}  {path.relative_to(skill_dir).as_posix()}\n")
    return "sha256:" + hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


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
    sources = Sources(copy, settings)
    result: dict = {"updates": "on" if updates_on else "off"}
    code = 0

    def save_manifest() -> None:
        manifest["skills"] = sorted(installed.values(), key=lambda e: e["name"])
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
                    k: e[k]
                    for k in ("name", "type", "source", "description", "enhances")
                    if k in e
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
                        save_manifest()
                        result["added"] = [
                            {k: entry[k] for k in ("name", "type", "version", "source")}
                        ]

        else:  # check, update
            apply = args.action == "update"
            available = sources.available(fetch="yes" if updates_on else "no", save=apply)
            wanted = set(args.names) or set(installed)
            newer, changed_here, withdrawn, updated, refused, held_back = [], [], [], [], {}, []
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
                    continue
                if version_key(offered["version"]) <= version_key(entry["version"]):
                    continue
                change = {
                    "name": name,
                    "from": entry["version"],
                    "to": offered["version"],
                    "major": version_key(offered["version"])[0] > version_key(entry["version"])[0],
                }
                newer.append(change)
                if not apply:
                    continue
                if edited:
                    if entry.get("held") != offered["version"]:
                        entry["held"] = offered["version"]
                        held_back.append(change)
                    continue
                reason = install(copy, sources, offered)
                if reason:
                    refused[name] = reason
                    continue
                installed[name] = manifest_entry(offered)
                updated.append(change)
            if updated or held_back:
                save_manifest()
            if apply:
                result["updated"] = updated
            else:
                result["newer_available"] = newer
            result["changed_here"] = changed_here
            result["withdrawn"] = withdrawn
            if apply:
                result["held_back"] = held_back
                if refused:
                    result["refused"] = refused
        if args.action in {"add", "update"}:
            for name, entry in installed.items():
                if entry["type"] in PUBLISHED_TYPES and (copy / "skills" / name).is_dir():
                    read_only(copy / "skills" / name)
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
