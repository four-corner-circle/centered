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
# dependencies = ["jsonschema==4.25.1"]
# ///
"""Check the plugin's manifests, as the apps that install it read them.

    check_plugin.py [--schemas DIR] [--loaded FILE] [--github]

Centered is described twice: in .claude-plugin/plugin.json, which Claude's
apps read, and in plugin.json, in the portable Agent Plugins format. Both
say the same of it, and the marketplace in .claude-plugin/marketplace.json
offers it under the same name, from the branch of this repository that
.github/workflows/release.yml moves when a release is published.
scripts/build_catalog.py writes and checks the skills that entry names.
The icon Claude's manifest names for a plugin directory is a square PNG
image in the plugin, 512 to 2048 pixels on a side. A directory listing
also shows four links from it: the documentation, support, the privacy
policy and the terms. Each is there, starts https://, and leads to a page
that is kept: on Centered's site (the homepage), a page the site is
built from (README.md, LICENSE.md or a page in docs/), and anywhere else,
somewhere in this repository on GitHub.

This repository is the plugin, so everything in it is what an app
installs. A plugin directory holds a version back until a person there
has read it when the plugin has too many files, or one that is too large
and neither an image nor a font, and takes none with a link to another
file or a repository inside it. The numbers are at the top of this
script, and a fault is found some way before each is reached, so that a
change never meets it by surprise.

With --schemas, plugin.json and hooks.json must also be valid against the
Agent Plugins schemas kept in DIR as plugin.schema.json and
hooks.schema.json. That needs the jsonschema package.

With --loaded, FILE holds what `claude plugin details` printed once the
plugin was installed from this repository's marketplace. The skills it
says Claude Code loads must be the ones the marketplace entry names, no
more and no fewer.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

TOP = Path(__file__).resolve().parent.parent
CLAUDE = ".claude-plugin/plugin.json"
PORTABLE = "plugin.json"
MARKETPLACE = ".claude-plugin/marketplace.json"
# Where the marketplace has an app take the plugin from: the branch that holds the release people have. By its https
# address, since by its name on GitHub an app may ask for a key that most people do not have.
RELEASED = {"source": "url", "url": "https://github.com/four-corner-circle/centered.git", "ref": "release"}
SCHEMA = "https://agent-plugins.org/schemas/1.1.0/plugin.schema.json"
# What both manifests say about the plugin, which must be the same in each.
SHARED = ("name", "displayName", "description", "author", "homepage", "repository", "license", "keywords",
          "privacyPolicyUrl", "termsOfServiceUrl")
# The links a directory shows on the plugin's listing, read from Claude's manifest.
LISTING = ("documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl")
PNG = b"\x89PNG\r\n\x1a\n"
# What a plugin directory holds a version back for, as one directory's checklist said on 30 December 2026.
MOST_FILES = 512
LARGEST_FILE = 256 * 1024  # in bytes, for a file that is neither an image nor a font
NOT_COUNTED = (".gif", ".ico", ".jpeg", ".jpg", ".otf", ".png", ".svg", ".ttf", ".webp", ".woff", ".woff2")
NEARLY = 0.95  # how much of each may be used before it is a fault here
faults: list[str] = []


def read(path: str) -> dict:
    try:
        found = json.loads((TOP / path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        faults.append(f"{path} cannot be read: {error}")
        return {}
    if not isinstance(found, dict):
        faults.append(f"{path} is not a JSON object")
        return {}
    return found


def png_size(path: str) -> tuple[int, int] | None:
    """The width and height of a PNG image inside the plugin, or None."""
    try:
        found = (TOP / path).resolve()
        if not found.is_relative_to(TOP):
            return None
        with found.open("rb") as image:
            head = image.read(24)
    except (OSError, ValueError):
        return None
    if head[:8] != PNG or head[12:16] != b"IHDR":
        return None
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def agree(claude: dict, portable: dict, market: dict) -> None:
    if portable.get("$schema") != SCHEMA:
        faults.append(f"{PORTABLE}: its $schema is not {SCHEMA}")
    for field in SHARED:
        if claude.get(field) != portable.get(field):
            faults.append(f"{CLAUDE} and {PORTABLE} say different things for {field}")
    if "icon" in claude:
        size = png_size(str(claude["icon"]))
        if size is None or size[0] != size[1] or not 512 <= size[0] <= 2048:
            faults.append(f"{CLAUDE}: its icon is not a square PNG image in the plugin, 512 to 2048 pixels on a side")
    offered = [plugin for plugin in market.get("plugins", []) if isinstance(plugin, dict)]
    from_here = [plugin for plugin in offered if plugin.get("source") == RELEASED]
    if len(from_here) != 1 or from_here[0].get("name") != claude.get("name"):
        faults.append(f'{MARKETPLACE}: it does not offer {claude.get("name")!r}, from the branch {RELEASED["ref"]!r} '
                      f'of {RELEASED["url"]}, once')


def kept(url: str, claude: dict) -> bool:
    """Whether a link leads to a page this repository keeps: on the site, a page
    it is built from, as scripts/build_pages.py builds it; otherwise a place
    in the repository on GitHub."""
    site, repository = str(claude.get("homepage", "")).rstrip("/"), str(claude.get("repository", "")).rstrip("/")
    page = url.split("#")[0]
    if site and (page.startswith(site + "/") or page == site):
        path = page[len(site):].lstrip("/")
        if path in ("", "index.html", "LICENSE.html"):
            return True
        match = re.fullmatch(r"docs/([a-z0-9-]+)\.html", path)
        return bool(match) and (TOP / "docs" / f"{match.group(1)}.md").is_file()
    return bool(repository) and (page == repository or page.startswith(repository + "/"))


def listing(claude: dict) -> None:
    for field in LISTING:
        url = claude.get(field)
        if url is None:
            faults.append(f"{CLAUDE}: it does not give {field}, a link its directory listing shows")
        elif not isinstance(url, str) or not url.startswith("https://"):
            faults.append(f"{CLAUDE}: {field}, a link its directory listing shows, is not an https:// address")
        elif not kept(url, claude):
            faults.append(f"{CLAUDE}: {field} leads to {url}, which is not a page this repository keeps")


def limits() -> None:
    try:
        out = subprocess.run(["git", "-C", str(TOP), "ls-files", "-s", "-z"], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as error:
        faults.append(f"the plugin's files cannot be listed: {error}")
        return
    files = [(entry.split(" ", 1)[0], entry.split("\t", 1)[1])
             for entry in out.decode("utf-8", "surrogateescape").split("\0") if entry]
    if len(files) > MOST_FILES * NEARLY:
        faults.append(f"the plugin has {len(files)} files, and a plugin directory holds back one with more than "
                      f"{MOST_FILES}: keep it to {int(MOST_FILES * NEARLY)}")
    for mode, path in files:
        if mode in ("120000", "160000"):
            faults.append(f"{path}: a link to another file, or a repository inside this one, "
                          "which a plugin directory does not take")
        elif not path.lower().endswith(NOT_COUNTED) and (TOP / path).is_file():
            size = (TOP / path).stat().st_size
            if size > LARGEST_FILE * NEARLY:
                faults.append(f"{path}: {size} bytes, and a plugin directory holds back a plugin with a file over "
                              f"{LARGEST_FILE}: keep each to {int(LARGEST_FILE * NEARLY)}, in two files if need be")


def valid(schemas: Path) -> None:
    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        faults.append("--schemas needs the jsonschema package")
        return
    for name, path in (("plugin", PORTABLE), ("hooks", "hooks.json")):
        try:
            schema = json.loads((schemas / f"{name}.schema.json").read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            faults.append(f"the Agent Plugins schema for {name} cannot be read: {error}")
            continue
        for error in sorted(Draft202012Validator(schema).iter_errors(read(path)), key=lambda each: list(each.path)):
            where = "/".join(str(part) for part in error.path) or "the top"
            faults.append(f"{path}: at {where}, {error.message}")


def loaded(details: Path, market: dict) -> None:
    try:
        text = details.read_text(encoding="utf-8")
    except OSError as error:
        faults.append(f"what Claude Code printed cannot be read: {error}")
        return
    found = re.search(r"^\s*Skills \((\d+)\)[ \t]*(.*)$", text, re.MULTILINE)
    if not found:
        faults.append("Claude Code printed no line of the skills it loads")
        return
    names = sorted(name.strip() for name in found.group(2).split(",") if name.strip())
    from_here = [plugin for plugin in market.get("plugins", []) if isinstance(plugin, dict)
                 and plugin.get("source") == RELEASED]
    listed = sorted(str(path).rstrip("/").rsplit("/", 1)[-1] for path in (from_here[0].get("skills") or [])) \
        if from_here else []
    if names != listed or int(found.group(1)) != len(listed):
        faults.append(f"Claude Code loads {found.group(1)} skills ({', '.join(names)}), not the "
                      f"{len(listed)} that {MARKETPLACE} names")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the plugin's manifests.")
    parser.add_argument("--schemas", type=Path, help="a folder holding the Agent Plugins schemas")
    parser.add_argument("--loaded", type=Path, help="what `claude plugin details` printed, once installed")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    market = read(MARKETPLACE)
    claude = read(CLAUDE)
    agree(claude, read(PORTABLE), market)
    listing(claude)
    limits()
    if args.schemas:
        valid(args.schemas)
    if args.loaded:
        loaded(args.loaded, market)
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("The plugin's manifests agree"
              + (", and are valid Agent Plugins" if args.schemas else "")
              + (", and Claude Code loads the skills the marketplace names" if args.loaded else "")
              + ". Its files are inside a plugin directory's limits.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
