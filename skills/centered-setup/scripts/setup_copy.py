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
"""Look at where a Centered copy lives, and set it up as someone's own.

Run from anywhere inside the copy.

    setup_copy.py look
        Report what kind of place this is. Changes nothing.

    setup_copy.py start --updates on|off --telemetry on|off [--attested]
        Write manifest.json and settings.json, and move skills/catalog.json to
        catalogs/, where a personal copy keeps its lists of available skills.
        Refuses unless "look" finds the place safe for private records. Makes
        no commit.

"look" prints one JSON object whose "kind" is one of:

    local-only  no remote: the copy exists only on this machine
    private     a private repository on GitHub that is not a fork of Centered
    reference   one of the Four-Corner Circle repositories themselves
    fork        a fork of a Four-Corner Circle repository
    public      a public repository: GitHub says so, or it could be read
                without signing in
    unknown     it has a remote, and whether that is private could not be found out

GitHub is asked through the gh command when it is there. When it cannot
answer, the script tries to read the remote without signing in; a repository
that anyone can read is public wherever it is kept.

"start" goes ahead for local-only and private. For unknown it goes ahead only
with --attested, which records that the person has said, in so many words,
that the repository is private and secure.

Exit codes:
  0  done
  1  already set up (manifest.json exists); nothing was changed
  2  bad usage
  3  skills/catalog.json was not found; this does not look like Centered
  4  this place is not safe for private records; nothing was written
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ORGANIZATION = "four-corner-circle"
REFERENCE_NAMES = {"centered", "centered-interests", "centered-shared"}
GITHUB = re.compile(r"github\.com[:/]+([^/\s]+)/([^/\s]+?)(?:\.git)?/?$", re.IGNORECASE)


def run(args: list[str], cwd: Path) -> tuple[int, str]:
    try:
        done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""
    return done.returncode, done.stdout.strip()


def find_root(start: Path) -> Path | None:
    for folder in [start, *start.parents]:
        if (folder / "manifest.json").is_file() or (folder / "skills" / "catalog.json").is_file():
            return folder
    return None


def open_to_all(remote: str) -> bool:
    """True when the remote can be read with no sign-in at all."""
    url = remote
    scp_like = re.match(r"^(?:ssh://)?git@([^:/]+)[:/](.+)$", remote)
    if scp_like:
        url = f"https://{scp_like.group(1)}/{scp_like.group(2)}"
    if not url.lower().startswith(("https://", "http://")):
        return False
    url = re.sub(r"//[^/@]*@", "//", url, count=1)
    env = {
        **os.environ,
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_NOSYSTEM": "1",
    }
    try:
        done = subprocess.run(
            ["git", "-c", "credential.helper=", "-c", "core.askPass=", "ls-remote", "--heads", url],
            cwd=tempfile.gettempdir(),
            capture_output=True,
            stdin=subprocess.DEVNULL,
            env=env,
            timeout=20,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return done.returncode == 0


def classify(remote: str | None, facts: dict | None, readable: bool = False) -> tuple[str, str]:
    """Decide the kind of place from the remote's address, what GitHub says,
    and whether the remote could be read without signing in."""
    if not remote:
        return "local-only", "There is no remote, so the copy exists only on this machine."
    match = GITHUB.search(remote)
    if match:
        owner, name = match.group(1).lower(), match.group(2).lower()
        if owner == ORGANIZATION and name in REFERENCE_NAMES:
            return "reference", "This is a Four-Corner Circle repository itself, not a personal copy."
    if facts is None:
        if readable:
            return "public", "This repository could be read without signing in, so anyone can read it."
        if match:
            return "unknown", "GitHub could not be asked whether this repository is private."
        return "unknown", "The remote is not on GitHub, so its privacy could not be checked."
    parents = [facts.get("parent") or {}, facts.get("source") or {}]
    if facts.get("fork") and any(
        str(p.get("full_name", "")).lower().startswith(ORGANIZATION + "/") for p in parents
    ):
        return "fork", "This repository is a fork of a Four-Corner Circle repository."
    if facts.get("private") is True:
        return "private", "GitHub reports this repository as private."
    if facts.get("private") is False:
        return "public", "GitHub reports this repository as public."
    return "unknown", "GitHub did not say whether this repository is private."


def look(root: Path) -> dict:
    code, _ = run(["git", "rev-parse", "--git-dir"], root)
    is_git = code == 0
    remote = None
    if is_git:
        code, out = run(["git", "remote", "get-url", "origin"], root)
        if code != 0:
            code, names = run(["git", "remote"], root)
            first = names.splitlines()[0] if code == 0 and names else None
            code, out = run(["git", "remote", "get-url", first], root) if first else (1, "")
        remote = out if code == 0 and out else None
    facts = None
    match = GITHUB.search(remote) if remote else None
    if match:
        code, out = run(["gh", "api", f"repos/{match.group(1)}/{match.group(2)}"], root)
        if code == 0:
            try:
                facts = json.loads(out)
            except json.JSONDecodeError:
                facts = None
    readable = False
    if remote and facts is None and not classify(remote, None)[0] == "reference":
        readable = open_to_all(remote)
    kind, why = classify(remote, facts, readable)
    return {
        "set_up": (root / "manifest.json").is_file(),
        "git": is_git,
        "remote": remote,
        "kind": kind,
        "why": why,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look at where a Centered copy lives, and set it up as someone's own.",
        epilog=__doc__.split("Exit codes:")[1].join(["Exit codes:", ""]),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("action", choices=["look", "start"])
    parser.add_argument("--updates", choices=["on", "off"])
    parser.add_argument("--telemetry", choices=["on", "off"])
    parser.add_argument(
        "--attested",
        action="store_true",
        help="the person has said plainly that the repository is private and secure",
    )
    parser.add_argument("--copy", type=Path, default=Path.cwd(), help="a folder inside the copy")
    args = parser.parse_args()

    root = find_root(args.copy.resolve())
    if root is None:
        print("skills/catalog.json was not found here.", file=sys.stderr)
        return 3
    found = look(root)
    if args.action == "look":
        print(json.dumps(found, indent=2))
        return 0

    if args.updates is None or args.telemetry is None:
        print("start needs both --updates and --telemetry.", file=sys.stderr)
        return 2
    if found["set_up"]:
        print("manifest.json already exists. Nothing was changed.", file=sys.stderr)
        return 1
    privacy = {"local-only": "local", "private": "checked"}.get(found["kind"])
    if privacy is None and found["kind"] == "unknown" and args.attested:
        privacy = "attested"
    if privacy is None:
        print(json.dumps(found, indent=2))
        print("This place is not safe for private records. Nothing was written.", file=sys.stderr)
        return 4

    catalog = json.loads((root / "skills" / "catalog.json").read_text(encoding="utf-8"))
    source = catalog.get("repository", f"{ORGANIZATION}/centered")
    manifest = {
        "manifest_version": "1",
        "skills": [
            {
                "name": entry["name"],
                "type": entry["type"],
                "version": entry["version"],
                "source": source,
                "digest": entry["digest"],
            }
            for entry in sorted(catalog.get("skills", []), key=lambda e: e["name"])
        ],
    }
    settings = {
        "settings_version": "1",
        "updates": args.updates,
        "telemetry": args.telemetry,
        "privacy": privacy,
    }
    for name, data in (("manifest.json", manifest), ("settings.json", settings)):
        (root / name).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    # The copy's own catalog becomes the first of its lists of available skills.
    kept = root / "catalogs" / (source.split("/")[-1] + ".json")
    kept.parent.mkdir(exist_ok=True)
    (root / "skills" / "catalog.json").replace(kept)
    wrote = ["manifest.json", "settings.json", kept.relative_to(root).as_posix()]
    print(
        json.dumps(
            {**found, "set_up": True, "wrote": wrote, "removed": ["skills/catalog.json"], "settings": settings},
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
