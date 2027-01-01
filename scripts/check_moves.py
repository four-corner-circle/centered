#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check that an instance is handed what each version it missed asks of it, in
instances and with a plugin made up for the purpose.

    check_moves.py [--github]

A version of a skill that needs something done once in an instance already in use
has a page that says what: references/moves/VERSION.md. skill-updates hands
an instance the page of every version it missed. What is tried:

- an instance several versions behind is handed each page since the version it
  had, and none from before. The pages of different skills come in the order
  of the days they were published, after a move for an offer taken in;
- each stays on the list until that skill and that version are marked made,
  and is never on it twice. The skill's name alone marks none made;
- a skill that was removed and comes back is handed the pages since the
  version it had, which the instance's history has, or every page where that
  history is cut short. One that is new to the instance is handed none;
- a page that cannot be followed here, because its skill is off the list or
  the plugin here is an older one, is kept, and not handed over until it can;
- a move that was made is never asked for again, also where another app or
  another place the instance is used from knew nothing of it;
- an app whose plugin is older than the list changes nothing, and says so. It
  may be behind, or have been set back with every other, so nobody is told
  that it is behind. The person is reminded of an app that has brought no
  updates for a good while, once in a long while, and an app that is older
  counts from when the list went on without it. New tests alone change
  nothing that is listed;
- the person's own changed copy of a skill is kept in step in an app that
  installs the plugin with no history, so that the skill as it was has to be
  fetched from GitHub. Git is told to take that address from a folder here;
- what scripts/build_catalog.py asks of the pages: every major version has
  one, each belongs to a version the skill has had or to an offer that was
  taken in, and each says the day it was published, never before the last.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOP = Path(__file__).resolve().parent.parent
SYNC = "skills/skill-updates/scripts/skill_sync.py"
C = ".centered"  # the one folder, at the top of a person's repository, that holds their instance
# The made-up skills: the version each is at, and the day the page of each version that has one was published.
NOW = {
    "bird-notes": ("1.2.0", {"1.0.0": "2026-11-01"}),
    "houseplants": ("2.1.0", {"1.0.0": "2026-11-20", "2.0.0": "2026-12-08"}),
    "reading-list": ("0.3.0", {"0.3.0": "2026-12-01"}),
}
EARLIER = {"houseplants": ("1.3.0", {"1.0.0": "2026-11-20"})}
OFFER = "sha256:" + "ab" * 32
PLANTS = """---
name: houseplants
description: Keeps houseplants.
metadata:
  version: "{version}"
  centered-type: interest
---

# Houseplants

{place}

## What is kept

One file for each plant.

## Water

{water}
"""
faults: list[str] = []


def load(path: Path):
    spec = importlib.util.spec_from_file_location(f"centered_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def page(folder: Path, name: str, day: str | None) -> None:
    (folder / "references" / "moves").mkdir(parents=True, exist_ok=True)
    top = f"---\npublished: {day}\n---\n\n" if day else ""
    (folder / "references" / "moves" / f"{name}.md").write_text(f"{top}# The move\n", encoding="utf-8")


def plugin_with(top: Path, skills: dict, text: str = "") -> Path:
    """A plugin that carries these skills, each with this text, and the script that keeps an instance in step."""
    sync = load(TOP / SYNC)
    (top / SYNC).parent.mkdir(parents=True)
    (top / SYNC).write_bytes((TOP / SYNC).read_bytes())
    listed = []
    for name, (version, pages) in skills.items():
        folder = top / "skills" / name
        folder.mkdir()
        (folder / "SKILL.md").write_text(
            text or f"---\nname: {name}\ndescription: Keeps {name}.\n---\n\n# {name}\n", encoding="utf-8")
        for number, day in pages.items():
            page(folder, number, day)
        listed.append({"name": name, "type": "interest", "version": version, "digest": sync.digest(folder)})
    (top / "skills" / "catalog.json").write_text(json.dumps({"skills": listed}), encoding="utf-8")
    return top / SYNC


def instance_with(top: Path, skills: dict[str, str], **more) -> Path:
    """An instance whose list has these skills, each at the version it was last brought to."""
    (top / C).mkdir(parents=True)
    listed = [{"name": name, "type": "interest", "version": version, "digest": f"sha256:{version}"}
              for name, version in skills.items()]
    manifest = {"manifest_version": "1", "plugin": {"name": "centered", "source": "four-corner-circle/centered"},
                "skills": listed, **more}
    (top / C / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return top / C


def run(script: Path, copy: Path, *args: str, env: dict | None = None) -> tuple[int, dict]:
    done = subprocess.run([sys.executable, str(script), *args], cwd=copy, capture_output=True, text=True, env=env)
    try:
        return done.returncode, json.loads(done.stdout)
    except ValueError:
        faults.append(f"{' '.join(args)} printed no answer: {done.stderr.strip()[:300]}")
        return done.returncode, {}


def git(where: Path, *args: str, day: str | None = None) -> None:
    dated = {"GIT_AUTHOR_DATE": f"{day}T12:00:00+0000", "GIT_COMMITTER_DATE": f"{day}T12:00:00+0000"} if day else {}
    subprocess.run(["git", "-c", "user.name=Sam", "-c", "user.email=sam@example.org", *args], cwd=where, check=True,
                   capture_output=True, env={**os.environ, **dated})


def keep(copy: Path, day: str | None = None) -> None:
    """Commit what the instance holds now, as an assistant does after every change."""
    git(copy.parent, "init", "--quiet")
    git(copy.parent, "add", "--all")
    git(copy.parent, "commit", "--quiet", "--allow-empty", "--message", "instance: as it is now", day=day)


def days_ago(count: int) -> str:
    return (datetime.datetime.now(datetime.timezone.utc).date() - datetime.timedelta(days=count)).isoformat()


def names(moves: list[dict] | None) -> list[str]:
    return [f"{move['skill']} {move['version']}" if "version" in move else "the offer" for move in moves or []]


def waiting(copy: Path) -> list[str]:
    return names(json.loads((copy / "manifest.json").read_text(encoding="utf-8")).get("moves"))


def same(what: str, found, wanted) -> None:
    if found != wanted:
        faults.append(f"{what}: {found}, and not {wanted}")


def check_versions_behind(base: Path, now: Path) -> None:
    offered = {"offer": OFFER, "skill": "reading-list", "from": "book-log"}
    copy = instance_with(base / "behind", {"bird-notes": "1.0.0", "houseplants": "0.9.0", "reading-list": "0.1.0"},
                         moves=[offered])
    each = ["the offer", "houseplants 1.0.0", "reading-list 0.3.0", "houseplants 2.0.0"]
    code, said = run(now, copy, "update")
    same("an instance several versions behind is handed", (code, names(said.get("moves"))), (0, each))
    for move in said.get("moves", [])[1:]:
        if not (now.parents[3] / move["read"]).is_file():
            faults.append(f"the page of {names([move])[0]} is not where the update says it is")
    same("a second update hands over", names(run(now, copy, "update")[1].get("moves")), each)
    same("and notes", sorted(waiting(copy)), sorted(each))
    for given, versions in ((["houseplants"], ("1.0.0", "2.0.0")), (["reading-list"], ("0.3.0",))):
        code, said = run(now, copy, "moved", *given)
        same(f"a move marked made by the name of {given[0]} alone", (code, sorted(waiting(copy))), (5, sorted(each)))
        if not all(version in said.get("refused", {}).get(given[0], "") for version in versions):
            faults.append(f"marking a move of {given[0]} made without a version does not say which versions wait")
    same("the exit code for a version that is not waiting", run(now, copy, "moved", "houseplants", "2.1.0")[0], 5)
    for given in (["houseplants", "1.0.0"], [OFFER], ["reading-list", "0.3.0"], ["houseplants", "2.0.0"]):
        each.remove("the offer" if given == [OFFER] else " ".join(given))
        same(f"what waits once {names([offered])[0] if given == [OFFER] else ' '.join(given)} is marked made",
             (run(now, copy, "moved", *given)[0], names(run(now, copy, "check")[1].get("moves"))), (0, each))
    if "moves" in json.loads((copy / "manifest.json").read_text(encoding="utf-8")):
        faults.append("manifest.json still has moves once every one of them is marked made")


def check_coming_back(base: Path, now: Path) -> None:
    copy = instance_with(base / "back", {"houseplants": "0.9.0"})
    keep(copy)
    listing = copy / "manifest.json"
    listing.write_text(listing.read_text(encoding="utf-8").replace("0.9.0", "1.0.0"), encoding="utf-8")
    keep(copy)
    run(now, copy, "remove", "houseplants")
    keep(copy)
    git(base, "clone", "--quiet", "--depth", "1", (base / "back").as_uri(), "cut-short")
    same("a skill that comes back is handed", names(run(now, copy, "add", "houseplants")[1].get("moves")),
         ["houseplants 2.0.0"])
    same("one that comes back where the history is cut short is handed",
         names(run(now, base / "cut-short" / C, "add", "houseplants")[1].get("moves")),
         ["houseplants 1.0.0", "houseplants 2.0.0"])
    same("a skill that is new to the instance is handed",
         names(run(now, base / "cut-short" / C, "add", "bird-notes")[1].get("moves")),
         ["houseplants 1.0.0", "houseplants 2.0.0"])


def check_not_here(base: Path, now: Path, earlier: Path) -> None:
    copy = instance_with(base / "not-here", {"houseplants": "1.0.0"})
    run(now, copy, "update")
    same("a plugin older than the instance hands over", names(run(earlier, copy, "update")[1].get("moves")), [])
    same("and keeps", waiting(copy), ["houseplants 2.0.0"])
    run(now, copy, "update")
    keep(copy)
    run(now, copy, "remove", "houseplants")
    keep(copy)
    same("with its skill off the list, an instance is handed", names(run(now, copy, "check")[1].get("moves")), [])
    same("and keeps, once more,", waiting(copy), ["houseplants 2.0.0"])
    same("and is handed, once the skill is back,", names(run(now, copy, "add", "houseplants")[1].get("moves")),
         ["houseplants 2.0.0"])


def check_two_apps(base: Path, now: Path, earlier: Path) -> None:
    """An instance used from two apps, one of which carries an earlier Centered."""
    copy = instance_with(base / "two-apps", {"houseplants": "1.0.0"})
    listing = copy / "manifest.json"
    run(now, copy, "update")
    run(now, copy, "moved", "houseplants", "2.0.0")
    before = listing.read_bytes()
    code, said = run(earlier, copy, "update")
    same("the app that is behind", (code, said.get("older_here"), said.get("updated"), said.get("remind")),
         (0, ["houseplants"], [], None))
    same("what it changed", listing.read_bytes() == before, True)
    same("the app that is behind, asked for a copy", run(earlier, copy, "copy", "houseplants")[0], 5)
    # An app from before this was so notes its earlier version all the same.
    listed = json.loads(listing.read_text(encoding="utf-8"))
    listed["skills"][0].update(version="1.3.0", digest="sha256:earlier")
    listing.write_text(json.dumps(listed), encoding="utf-8")
    said = run(now, copy, "update")[1]
    same("a move that was made is asked for again", (len(said.get("updated", [])), names(said.get("moves"))), (1, []))
    # Another place's list, brought in without that move marked made.
    sync = load(TOP / "skills" / "plain-text-records" / "scripts" / "sync_instance.py")
    ours = json.loads(listing.read_text(encoding="utf-8"))
    move = {"skill": "houseplants", "version": "2.0.0", "read": "skills/houseplants/references/moves/2.0.0.md"}
    theirs = {**ours, "moves": [move, {"offer": OFFER, "skill": "houseplants"}]}
    del theirs["moved"]
    joined = json.loads(sync.join_manifest(json.dumps(ours).encode(), json.dumps(theirs).encode()))
    same("what waits once two places are brought together", (names(joined.get("moves")), joined.get("moved")),
         (["the offer"], ours["moved"]))


def check_older(base: Path, now: Path, earlier: Path) -> None:
    """An app that carries an earlier Centered than the list is from. It may be behind another app, or everyone was
    set back, and nothing here tells which: the person hears nothing until a good while after the list went on."""
    for what, count, wanted in (("set back, or behind, for a few days", 3, None),
                                ("behind for months, while another app went on", 100,
                                 {"why": "unchanged", "since": days_ago(100)})):
        copy = instance_with(base / f"older-{count}", {"houseplants": "0.9.0"})
        for plugin, day in ((earlier, days_ago(count + 200)), (now, days_ago(count))):
            run(plugin, copy, "update")
            keep(copy, day)
        code, said = run(earlier, copy, "update")
        same(f"an app that is {what}", (code, said.get("older_here"), said.get("remind")), (0, ["houseplants"], wanted))
        run(earlier, copy, "reminded")
        same(f"an app that is {what}, once they were told", run(earlier, copy, "update")[1].get("remind"), None)


def check_quiet(base: Path, now: Path) -> None:
    """An app that brings no updates, and a skill of which only the tests have changed."""
    copy = instance_with(base / "quiet", {name: version for name, (version, _) in NOW.items()})
    listing = copy / "manifest.json"
    run(now, copy, "add", "bird-notes")
    carried = {e["name"]: e["digest"] for e in json.loads((now.parents[2] / "catalog.json").read_text())["skills"]}

    def noted(digests: dict[str, str], **plugin) -> None:
        listed = json.loads(listing.read_text(encoding="utf-8"))
        listed["plugin"] = {"name": "centered", "source": "four-corner-circle/centered", **plugin}
        for entry in listed["skills"]:
            entry["digest"] = digests.get(entry["name"], "sha256:other")
        listing.write_text(json.dumps(listed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    for what, digests, plugin, wanted in (
        ("nothing new for a week", carried, {"since": days_ago(7)}, None),
        ("nothing new for months", carried, {"since": days_ago(100)}, {"why": "unchanged", "since": days_ago(100)}),
        ("nothing new, and they were told lately", carried, {"since": days_ago(100), "reminded": days_ago(20)}, None),
        ("nothing new, and they were told long ago", carried, {"since": days_ago(300), "reminded": days_ago(200)},
         {"why": "unchanged", "since": days_ago(300)}),
        ("a day that cannot be read", carried, {"since": "a while ago"}, None),
        ("only tests are new", {}, {"since": days_ago(100)}, None),
    ):
        noted(digests, **plugin)
        run(now, copy, "commands")
        before = listing.read_bytes()
        said = run(now, copy, "update")[1]
        same(what, (said.get("updated"), said.get("remind"), listing.read_bytes() == before), ([], wanted, True))
    same("a copy where only tests are new", run(now, copy, "copy", "houseplants")[0], 0)
    if json.loads(listing.read_text(encoding="utf-8"))["skills"][0]["digest"] not in carried.values():
        faults.append("the fingerprint of a skill whose tests changed is not written down with the next change")
    behind = instance_with(base / "since", {"houseplants": "1.0.0"})
    run(now, behind, "update")
    if "since" not in json.loads((behind / "manifest.json").read_text())["plugin"]:
        faults.append("an update that brought something notes no day")


def check_copies(base: Path) -> None:
    """A skill the person changed for themself, in an app whose plugin has no history of its own."""
    github = base / "github" / "four-corner-circle" / "centered.git"
    room, window = "Keep the room a plant is in.", "Keep the room a plant is in, and the window."
    silent, day = "Ask nothing.", "Ask nothing, and keep the day."

    def published(version: str, place: str, water: str) -> Path:
        """This version of the skill, on GitHub and in the plugin as an app installs it."""
        script = plugin_with(base / f"app-{version}", {"houseplants": (version, {})},
                             PLANTS.format(version=version, place=place, water=water))
        shutil.copytree(script.parents[2] / "houseplants", github / "skills" / "houseplants", dirs_exist_ok=True)
        git(github, "init", "--quiet")
        git(github, "add", "--all")
        git(github, "commit", "--quiet", "--message", f"houseplants {version}")
        return script

    def reaching(place: Path) -> dict[str, str]:
        """GitHub's address leads to this folder, and a bare clone is not read from inside it, as from git 3.0 on."""
        first = int(os.environ.get("GIT_CONFIG_COUNT") or 0)
        env = {**os.environ, "GIT_CONFIG_COUNT": str(first + 2)}
        for n, (key, value) in enumerate(((f"url.{place.as_uri()}/.insteadOf", "https://github.com/"),
                                          ("safe.bareRepository", "explicit")), first):
            env.update({f"GIT_CONFIG_KEY_{n}": key, f"GIT_CONFIG_VALUE_{n}": value})
        return env

    def made(name: str) -> tuple[Path, Path]:
        """An instance with a copy of the skill as it was first, and the copy's page."""
        copy = instance_with(base / name, {})
        run(then, copy, "add", "houseplants")
        run(then, copy, "copy", "houseplants")
        return copy, copy / "skills" / "houseplants-user" / "SKILL.md"

    then, now = published("1.0.0", room, silent), published("1.1.0", window, day)
    online, offline = reaching(base / "github"), reaching(base / "nowhere")
    kept, named = "One file for each plant.", "One file for each plant, by its name."
    shelf = "Keep the shelf a plant is on."
    for what, was, mine, listed, holds in (
        ("changed in another place", kept, named, "copies_in_step", (window, day)),
        ("changed in another place, as git hands it over on Windows", kept, named, "copies_in_step", (window, day)),
        ("changed in the same place", room, shelf, "copies_clashed", (day,)),
        ("made from a version the history does not hold", room, shelf, "copies_left", (silent,)),
    ):
        copy, page = made(what.replace(" ", "-"))
        listing = copy / "manifest.json"
        text = page.read_bytes().replace(was.encode(), mine.encode())
        page.write_bytes(text.replace(b"\n", b"\r\n") if "Windows" in what else text)
        if listed == "copies_left":
            noted = json.loads(listing.read_text(encoding="utf-8"))
            noted["skills"][1]["copy_of"]["digest"] = "sha256:another"
            listing.write_text(json.dumps(noted), encoding="utf-8")
        before, unread = page.read_bytes(), ["copies_left", "unreachable"]
        for when, script, env, wanted, lines in (
            (", with nothing newer published,", then, offline, unread if listed == "copies_left" else [], (mine,)),
            (", with no connection,", now, offline, unread, (mine,)),
            ("", now, online, [listed], (mine, *holds)),
        ):
            said = run(script, copy, "update", env=env)[1]
            found = [key for key in said if key.startswith("copies_") or key == "unreachable"]
            has = page.read_text(encoding="utf-8").splitlines()
            same(f"a copy {what}{when} is listed under", found, wanted)
            same(f"a copy {what}{when} lacks", [line for line in lines if line not in has], [])
            if script is then or env is offline or listed == "copies_left":
                same(f"a copy {what}{when} is as it was", page.read_bytes() == before, True)
    # One that says the same as Centered's, as after they took Centered's way: no change of theirs was taken in.
    copy, page = made("the-same")
    page.write_bytes(page.read_bytes().replace(b"\n", b"\r\n"))
    gone = run(now, copy, "update", env=online)[1].get("copies_dropped", [])
    same("the change taken in from a copy that holds none, as git hands it over on Windows",
         [entry["change_is_in"] for entry in gone], [False])
    # One with a file in its folder that git is told to leave out, such as a key: it is in no history, so it stays.
    copy, page = made("left-out")
    page.write_bytes(page.read_bytes().replace(kept.encode(), named.encode()))
    (copy / ".gitignore").write_text("*.local\n", encoding="utf-8")
    keep(copy)
    (page.parent / "key.local").write_text("theirs", encoding="utf-8")
    found = [key for key in run(now, copy, "update", env=online)[1] if key.startswith("copies_")]
    same("a copy with a file that git leaves out, and whether the file is still there",
         (found, (page.parent / "key.local").is_file()), (["copies_in_step"], True))


def check_pages(base: Path) -> None:
    """Each set of pages, with the words that say what is wrong with it, or none."""
    catalog = load(TOP / "scripts" / "build_catalog.py")
    taken = [f"sha256:{'cd' * 32}"]
    for name, version, pages, wrong in (
        ("no-page", "1.0.0", {}, ["1.0.0 has no"]),
        ("one-of-two", "2.4.0", {"2.0.0": "2026-12-08"}, ["1.0.0 has no"]),
        ("both", "2.4.0", {"1.0.0": "2026-12-08", "2.0.0": "2026-12-08"}, []),
        ("minor", "0.4.0", {"0.3.0": "2026-12-01"}, []),
        ("not-yet", "0.4.0", {"0.5.0": "2026-12-01"}, ["after the skill's own"]),
        ("no-day", "0.4.0", {"0.3.0": None}, ["does not begin with the day"]),
        ("backwards", "2.0.0", {"1.0.0": "2026-12-08", "2.0.0": "2026-12-01"}, ["published before"]),
        ("in-order", "10.0.0", {f"{n}.0.0": f"2026-12-{n:02d}" for n in range(1, 11)}, []),
        ("of-an-offer", "0.1.0", {"cd" * 6: None}, []),
        ("of-nothing", "0.1.0", {"ef" * 6: None}, ["by no version, and by no offer"]),
        ("people", "1.6.1", {}, []),
        ("people", "2.0.0", {}, ["2.0.0 has no"]),
    ):
        for number, day in pages.items():
            page(base / "pages" / name, number, day)
        found = catalog.move_problems(base / "pages", [{"name": name, "path": name, "version": version, "taken_in": taken}])
        if len(found) != len(wrong) or not all(words in said for words, said in zip(wrong, found)):
            faults.append(f"the pages of {name} {version}: {found}, and not {wrong}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check that an instance is handed what each version it missed asks of it.")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        now, earlier = plugin_with(base / "plugin", NOW), plugin_with(base / "earlier", EARLIER)
        check_versions_behind(base, now)
        check_coming_back(base, now)
        check_not_here(base, now, earlier)
        check_two_apps(base, now, earlier)
        check_older(base, now, earlier)
        check_quiet(base, now)
        check_copies(base)
        check_pages(base)
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("Every version that asks something of an instance reaches it, each in its order, and once.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
