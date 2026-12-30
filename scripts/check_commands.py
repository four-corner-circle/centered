#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
"""Check the commands an instance holds so that each skill can be called by its
name, in instances made up for the purpose.

    check_commands.py [--validator PATH] [--github]

An instance is the hidden folder .centered at the top of a person's repository,
and its commands are kept beside it, at the top of that repository, where
an app looks for them: each is listed by its path from the top of the instance,
so each begins with "../". Something of the person's own beside the instance,
whatever it is named, is left as it is.
Only the interest and shared skills on an instance's list have a command, and
the person's own skills: the app lists the plugin's core and method skills
itself. So it is where the list still notes a clone, from when one could
stand in the plugin's place: an update takes away a core skill's command
written then, leaves the note in the list, and the option that wrote it is
no longer taken. A copy of the person's own answers to the name of the
skill it stands in for, when that one has a command. A preference has none,
and nor has a skill meant to stand in for one of the skills that are only
ever used as published. Every file reads as YAML at its top and leads to the
skill's SKILL.md, and every skill written for the other apps is a valid Agent
Skill: with --validator, by the agentskills command from skills-ref. Writing
them again changes nothing, a skill that goes takes its command with it, and
a file by the same name that Centered did not write is left as it is.
Where the plugin as it is installed lacks the page of an interest skill on
the list, the command that skill already has is left exactly as it is,
whether the commands are written again or a skill of the person's own is
registered. An interest skill whose page the plugin lacks cannot be added
there, and nothing is written; one whose page it carries is added.
The list of what else is published stays short enough to be shown whole: an
assistant's tool may show it 30,000 characters and no more. A list of skills
that names no plugin, from an instance that held Centered's skills itself, is
refused in one line, and nothing is written.

Exit codes: 0 when all is well, 1 when something is not.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TOP = Path(__file__).resolve().parent.parent
SKILLS = TOP / "skills"
SHOWN = 25_000  # characters, with room to grow under what a tool shows
C = ".centered"  # the one folder, at the top of a person's repository, that holds their instance
faults: list[str] = []

# The person's own skills in the made-up instances, by what each says at its top.
OWN = {
    "tasks-user": "description: Their own way of keeping tasks.\nmetadata:\n  centered-type: user\n"
                  "  centered-overrides: tasks\n",
    "people-user": "description: \"Their own way of keeping people: who they are.\"\nmetadata:\n"
                   "  centered-type: user\n  centered-overrides: people\n",
    "tasks-user-pref": "description: How they like tasks kept.\nmetadata:\n  centered-type: user\n"
                       "  centered-enhances: tasks\n",
    "outbox-user": "description: Their own way of sending things.\nmetadata:\n  centered-type: user\n"
                   "  centered-overrides: outbox\n",
    "sourdough-bakes-user": "description: >\n  Keeps each bake\n  and what changed. Use it for bakes.\nmetadata:\n"
                            "  centered-type: user\n",
}


def fault(text: str) -> None:
    faults.append(text)


def load(path: Path):
    spec = importlib.util.spec_from_file_location("centered_skill_sync", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["centered_skill_sync"] = module
    spec.loader.exec_module(module)
    return module


def top_of(text: str) -> dict:
    """The frontmatter of a file, read as YAML, or as simple lines without PyYAML."""
    found = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not found:
        return {}
    try:
        import yaml
    except ImportError:
        said: dict = {}
        for line in found.group(1).splitlines():
            key, _, value = line.strip().partition(":")
            value = value.strip()
            said[key] = json.loads(value) if value.startswith('"') else value
        return {**said, "metadata": {"centered-command": said.get("centered-command")}}
    try:
        said = yaml.safe_load(found.group(1))
    except yaml.YAMLError as error:
        return {"error": str(error)}
    return said if isinstance(said, dict) else {}


def make(base: Path, catalog: dict, plugin: bool = True, shape: str = "beside") -> Path:
    """An instance made up for the purpose, beside the plugin: its list holds the
    plugin's core and method skills and the tasks skill, and it holds the
    person's own skills above. Without plugin, its list names none, as one
    from an instance that held Centered's skills itself."""
    copy = base / (shape if plugin else "names-no-plugin") / C
    published = [entry for entry in catalog["skills"]
                 if entry["type"] in ("core", "method") or entry["name"] == "tasks"]
    for name, top in OWN.items():
        (copy / "skills" / name).mkdir(parents=True)
        (copy / "skills" / name / "SKILL.md").write_text(f"---\nname: {name}\n{top}---\n\n# {name}\n", encoding="utf-8")
    manifest = {
        "manifest_version": "1",
        **({"plugin": {"name": "centered", "source": catalog.get("repository")}} if plugin else {}),
        "skills": sorted([{key: entry[key] for key in ("name", "type", "version", "digest")} for entry in published]
                         + [{"name": name, "type": "user", "version": "0.1.0", "source": "local"} for name in OWN],
                         key=lambda entry: entry["name"]),
    }
    (copy / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    # Beside the instance, a folder of the person's own that only shares a name with one of the instance's.
    (copy.parent / "skills" / "tasks").mkdir(parents=True)
    (copy.parent / "skills" / "tasks" / "SKILL.md").write_text(THEIRS, encoding="utf-8")
    return copy


THEIRS = "# How I learnt to juggle\n"  # a page of the person's own, beside the instance


def files_in(copy: Path) -> set[str]:
    """Every file in the repository an instance is in, by its path from the top of
    the instance, but for the instance's skills and its list of them, and the
    person's own page beside it."""
    top = copy.parent
    found = {path.relative_to(top).as_posix() for path in top.rglob("*") if path.is_file()}
    return {name[len(C) + 1:] if name.startswith(f"{C}/") else f"../{name}" for name in found
            if not name.startswith((f"{C}/skills/", f"{C}/manifest.json")) and name != "skills/tasks/SKILL.md"}


def check_copy(sync, copy: Path, expected: dict[str, str], validator: str | None) -> None:
    shape, top = copy.parent.name, copy.parent
    manifest = json.loads((copy / "manifest.json").read_text(encoding="utf-8"))
    wanted = {name: command["skill"] for name, command in sync.commands_wanted(copy, manifest).items()}
    if wanted != expected:
        missing = sorted(set(expected) - set(wanted))
        extra = sorted(set(wanted) - set(expected))
        wrong = sorted(name for name in set(expected) & set(wanted) if expected[name] != wanted[name])
        fault(f"{shape}: the commands are not the skills they should be (missing {missing}, more than wanted "
              f"{extra}, leading elsewhere {wrong})")
    done = sync.write_commands(copy, manifest)
    files = ({f"../{sync.COMMANDS}/{name}.md" for name in wanted}
             | {f"../{sync.POINTERS}/{name}/SKILL.md" for name in wanted} | {f"../{sync.TOP_PAGE}"})
    if set(done["written"]) != files or done["removed"] or done["left"]:
        fault(f"{shape}: writing the commands did not write exactly one command and one skill for each, and the "
              "page that leads an assistant to Centered")
    if files_in(copy) != files:
        fault(f"{shape}: writing the commands wrote something else as well: "
              f"{sorted(files_in(copy) - files)[:5]}")
    for name, skill in wanted.items():
        command = (top / sync.COMMANDS / f"{name}.md").read_text(encoding="utf-8")
        said = top_of(command)
        if not isinstance(said.get("description"), str) or not said["description"].strip():
            fault(f"{shape}: the command {name} has no description that reads as YAML ({said.get('error', '')})")
        if (said.get("metadata") or {}).get(sync.COMMAND_MARK) != skill:
            fault(f"{shape}: the command {name} does not say that Centered wrote it, leading to {skill}")
        # A skill of the person's own is in the instance, named from the top of the repository; any other, in the plugin.
        page = f"{C}/skills/{skill}/SKILL.md" if skill in OWN else f"skills/{skill}/SKILL.md"
        if f"`{page}`" not in command or (skill in OWN) != ("from the top of this repository" in command):
            fault(f"{shape}: the command {name} does not lead to {page}")
        folder = top / sync.POINTERS / name
        said = top_of((folder / "SKILL.md").read_text(encoding="utf-8"))
        if said.get("name") != name or not isinstance(said.get("description"), str) \
                or not 0 < len(said["description"]) <= 1024:
            fault(f"{shape}: the skill written for {name} has no name of its own or no description of the right length")
        if validator:
            checked = subprocess.run([validator, "validate", str(folder)], capture_output=True, text=True)
            if checked.returncode != 0:
                fault(f"{shape}: the skill written for {name} is not a valid Agent Skill: "
                      f"{(checked.stdout + checked.stderr).strip()[:300]}")
    again = sync.write_commands(copy, manifest)
    if any(again.values()):
        fault(f"{shape}: writing the commands a second time changed something: {sync.what_changed(again)}")

    # The page at the top that leads an assistant to Centered is the one setup keeps for it. It says that
    # Centered wrote it, so one that was changed is written again. One that does not say so is the person's
    # own, and is left as it is. So is one whose name is spelled in other letters: no second page goes beside it.
    page, leads = top / sync.TOP_PAGE, sync.TOP_PAGE_FROM.read_text(encoding="utf-8")
    if page.read_text(encoding="utf-8") != leads or not sync.written_by_centered(page) \
            or "git config --get centered.home" not in leads:
        fault(f"{shape}: the page at the top is not the one that leads an assistant to Centered")
    page.write_text(leads.replace("one person's own", "nobody's"), encoding="utf-8")
    again = sync.write_commands(copy, manifest)
    if again["written"] != [f"../{sync.TOP_PAGE}"] or page.read_text(encoding="utf-8") != leads:
        fault(f"{shape}: the page at the top, changed, was not written again: {sync.what_changed(again)}")
    own = "# How we work here\n"
    for spelled in (sync.TOP_PAGE, sync.TOP_PAGE.lower()):
        page.unlink()
        (top / spelled).write_text(own, encoding="utf-8")
        left = sync.write_commands(copy, manifest)
        there = sorted(path.name for path in top.iterdir() if path.name.lower() == sync.TOP_PAGE.lower())
        if left["left"] != [f"../{sync.TOP_PAGE}"] or left["written"] or there != [spelled] \
                or (top / spelled).read_text(encoding="utf-8") != own:
            fault(f"{shape}: a page of the person's own at the top, {spelled}, was not left as it was: "
                  f"{sync.what_changed(left)} {there}")
        (top / spelled).unlink()
        sync.write_commands(copy, manifest)
    # In a folder that is in no repository, nothing says whether it ever had a page for the person: none is written.
    if (top / sync.WELCOME).exists():
        fault(f"{shape}: the page a person sees first was written where git could not say there never was one")

    # A file by a wanted name that Centered did not write stays as it is, and
    # so do files of other apps' that no skill here is named for.
    name = sorted(wanted)[0]
    theirs = top / sync.POINTERS / name / "SKILL.md"
    theirs.write_text(f"---\nname: {name}\ndescription: A skill from another app.\n---\n\nTheirs.\n", encoding="utf-8")
    others = [top / sync.POINTERS / "knitting" / "SKILL.md", top / sync.COMMANDS / "knitting.md"]
    for path in others:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("---\nname: knitting\ndescription: A skill from another app.\n---\n\nTheirs.\n",
                        encoding="utf-8")
    left = sync.write_commands(copy, manifest)
    if left["left"] != [f"../{theirs.relative_to(top).as_posix()}"] or left["removed"] \
            or any("Theirs." not in path.read_text(encoding="utf-8") for path in [theirs, *others]):
        fault(f"{shape}: a file of another app's in the folders Centered writes to was not left as it was")
    for path in others:
        path.unlink(missing_ok=True)
    if (top / sync.POINTERS / "knitting").is_dir():
        (top / sync.POINTERS / "knitting").rmdir()
    # A skill that goes takes its command with it, and leaves no empty folder.
    manifest["skills"] = [entry for entry in manifest["skills"] if entry["name"] != "sourdough-bakes-user"]
    gone = sync.write_commands(copy, manifest)
    expected_gone = sorted([f"../{sync.COMMANDS}/sourdough-bakes-user.md",
                            f"../{sync.POINTERS}/sourdough-bakes-user/SKILL.md"])
    if sorted(gone["removed"]) != expected_gone or (top / sync.POINTERS / "sourdough-bakes-user").exists():
        fault(f"{shape}: the command for a skill that went was not taken away whole")
    if (top / "skills" / "tasks" / "SKILL.md").read_text(encoding="utf-8") != THEIRS:
        fault(f"{shape}: a page of the person's own, beside the instance, was changed")


def run(script: Path, copy: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(script), *args], cwd=copy, capture_output=True, text=True)


def check_clone_noted(sync, copy: Path, expected: dict[str, str]) -> None:
    """An instance whose list still notes a clone, from when one could stand in
    the plugin's place, and which holds a core skill's command as it was
    written then. An update leaves it the commands every instance has and
    takes that one away, the note is still in the list, and the option that
    wrote it is no longer taken."""
    shape, top = copy.parent.name, copy.parent
    script, listing = SKILLS / "skill-updates" / "scripts" / "skill_sync.py", copy / "manifest.json"
    manifest = json.loads(listing.read_text(encoding="utf-8"))
    manifest["plugin"]["clone"] = True
    # An earlier version of one skill, so that the update has something to note and writes the list again.
    people = next(entry for entry in manifest["skills"] if entry["name"] == "people")
    people.update(version="0.0.1", digest="sha256:earlier")
    listing.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    old = [top / sync.COMMANDS / "people.md", top / sync.POINTERS / "people" / "SKILL.md"]
    for path in old:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"---\nname: people\ndescription: Keeps people.\nmetadata:\n  {sync.COMMAND_MARK}: \"people\"\n"
                        "---\n\nUse Centered's `people` skill now.\n", encoding="utf-8")
    done = run(script, copy, "update")
    said = json.loads(done.stdout or "{}")
    files = ({f"../{sync.COMMANDS}/{name}.md" for name in expected}
             | {f"../{sync.POINTERS}/{name}/SKILL.md" for name in expected} | {f"../{sync.TOP_PAGE}"})
    if done.returncode != 0 or [each.get("name") for each in said.get("updated", [])] != ["people"]:
        fault(f"{shape}: the update did not note the one newer skill: {done.returncode} {done.stderr.strip()[:160]}")
    if files_in(copy) != files or sorted(said.get("commands", {}).get("removed", [])) != sorted(
            f"../{path.relative_to(top).as_posix()}" for path in old):
        fault(f"{shape}: after an update, the commands are not those every instance has, with the core skill's "
              f"taken away: {sorted(files_in(copy) ^ files)[:5]} {said.get('commands')}")
    now = json.loads(listing.read_text(encoding="utf-8"))
    if now["plugin"].get("clone") is not True or now["skills"] == manifest["skills"]:
        fault(f"{shape}: after an update that wrote the list again, the note of a clone is not in it as it was")
    held = listing.read_bytes()
    for option in ("--clone", "--no-clone"):
        for action in ("update", "commands"):
            done = run(script, copy, action, option)
            if done.returncode != 2 or done.stdout.strip() or listing.read_bytes() != held or files_in(copy) != files:
                fault(f"{shape}: {action} {option} was taken, or changed something: {done.returncode}")


def check_names_no_plugin(base: Path, catalog: dict) -> None:
    """A list of skills that names no plugin is from an instance that held
    Centered's skills itself. Every action refuses it in one line, and
    writes nothing."""
    copy = make(base, catalog, plugin=False)
    top = copy.parent
    before = {path.relative_to(top).as_posix(): path.read_bytes() for path in top.rglob("*") if path.is_file()}
    for action in (["list"], ["check"], ["update"], ["commands"], ["add", "tasks"], ["remove", "tasks"]):
        done = run(SKILLS / "skill-updates" / "scripts" / "skill_sync.py", copy, *action)
        said = done.stderr.strip()
        after = {path.relative_to(top).as_posix(): path.read_bytes() for path in top.rglob("*") if path.is_file()}
        if done.returncode != 1 or done.stdout.strip() or after != before:
            fault(f"names no plugin: {' '.join(action)} was not refused with nothing written "
                  f"(exit code {done.returncode})")
        if len(said.splitlines()) != 1 or "names no plugin" not in said or "Nothing was changed" not in said:
            fault(f"names no plugin: {' '.join(action)} did not say so in one line: {said!r}")


def check_page_not_carried(sync, base: Path, catalog: dict) -> None:
    """An instance beside a plugin that, as it is installed, lacks the page of an
    interest skill on the instance's list: the command that skill already has is
    left exactly as it is. A skill whose page it lacks is not added. One whose
    page the app left out, and the plugin carries a second time, is added and
    read like any other."""
    entries = {entry["name"]: entry for entry in catalog["skills"]}
    listed, (new, lacking, carried) = "tasks", sorted(name for name, entry in entries.items()
                                                      if entry["type"] in sync.WHEN_WANTED and name != "tasks")[:3]
    plugin = base / "plugin" / "skills"
    for part in ("catalog.json", "skill-updates/scripts/skill_sync.py", "skill-maker/scripts/new_skill.py"):
        (plugin / part).parent.mkdir(parents=True, exist_ok=True)
        (plugin / part).write_bytes((SKILLS / part).read_bytes())
    copy = base / "page-not-carried" / C
    copy.mkdir(parents=True)
    top = copy.parent
    manifest = {"manifest_version": "1", "plugin": {"name": "centered", "source": catalog.get("repository")},
                "skills": [{key: entries[listed][key] for key in ("name", "type", "version", "digest")}]}
    # The command as it was written when the page could be read: here, from Centered's own folder.
    sync.write_commands(copy, manifest)
    manifest["skills"].insert(0, {key: entries[new][key] for key in ("name", "type", "version", "digest")})
    (copy / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    held = [top / sync.COMMANDS / f"{listed}.md", top / sync.POINTERS / listed / "SKILL.md"]
    before = [path.read_bytes() for path in held]
    if any(f"Centered's {listed} skill." in data.decode("utf-8") for data in before):
        fault(f"page not carried: the made-up command for {listed} does not hold the skill's own description")

    def unchanged(after: str) -> None:
        if [path.read_bytes() if path.is_file() else None for path in held] != before:
            fault(f"page not carried: {after} changed or removed the command of a skill whose page the plugin "
                  "does not carry")

    done = run(plugin / "skill-updates" / "scripts" / "skill_sync.py", copy, "commands")
    unchanged("writing the commands again")
    written = json.loads(done.stdout or "{}").get("commands", {}) if done.returncode == 0 else None
    if written != {"written": sorted([f"../{sync.COMMANDS}/{new}.md", f"../{sync.POINTERS}/{new}/SKILL.md"])}:
        fault(f"page not carried: writing the commands again did not write only the command {new} lacked: {written}")
    own = "dog-walks-user"
    (copy / "skills" / own).mkdir(parents=True)
    # Their own skill's page is in the instance, so its command follows what the page says, each time.
    for about in ("Keeps each walk with Wren. Use it for walks.", "Keeps each walk with Wren and Sol."):
        (copy / "skills" / own / "SKILL.md").write_text(
            f"---\nname: {own}\ndescription: {about}\nmetadata:\n"
            f"  version: \"0.1.0\"\n  centered-type: user\n---\n\n# {own}\n", encoding="utf-8")
        done = run(plugin / "skill-maker" / "scripts" / "new_skill.py", copy, "register", own)
        unchanged("registering a skill of the person's own")
        written = json.loads(done.stdout or "{}").get("commands", {}) if done.returncode == 0 else None
        if written != {"written": sorted([f"../{sync.COMMANDS}/{own}.md", f"../{sync.POINTERS}/{own}/SKILL.md"])}:
            fault("page not carried: registering a skill of the person's own did not write only its own command: "
                  f"{written}")

    # Adding a skill: refused where the plugin lacks its page, with nothing written, and done where it is there.
    # As the app installed it, the plugin holds only the evals of an interest skill whose page it lacks.
    for part in (f"{carried}/SKILL.md", f"{lacking}/evals/evals.json"):
        (plugin / part).parent.mkdir(parents=True)
        (plugin / part).write_bytes((SKILLS / part).read_bytes())
    listing, files = (copy / "manifest.json").read_bytes(), files_in(copy)
    done = run(plugin / "skill-updates" / "scripts" / "skill_sync.py", copy, "add", lacking)
    said = done.stderr.strip()
    if done.returncode != 5 or (copy / "manifest.json").read_bytes() != listing or files_in(copy) != files:
        fault(f"page not carried: adding {lacking}, whose page the plugin does not carry, was not refused with "
              f"nothing changed (exit code {done.returncode})")
    if len(said.splitlines()) != 1 or f"does not carry the instructions for {lacking}" not in said \
            or "Nothing was changed" not in said:
        fault(f"page not carried: adding {lacking} did not say in one line that it cannot be added here yet: {said!r}")
    done = run(plugin / "skill-updates" / "scripts" / "skill_sync.py", copy, "add", carried)
    names = [entry.get("name") for entry in json.loads((copy / "manifest.json").read_text(encoding="utf-8"))["skills"]]
    command = top / sync.COMMANDS / f"{carried}.md"
    if done.returncode != 0 or done.stderr.strip() or carried not in names or lacking in names \
            or not command.is_file() or f"`skills/{carried}/SKILL.md`" not in command.read_text(encoding="utf-8"):
        fault(f"page not carried: adding {carried}, whose page the plugin carries, did not add it with its command")

    # The page the app left out is in when-wanted/ too, word for word: the skill is added, its command says what it
    # is for and where to read it, and "read" is the page that is there. The one whose SKILL.md is there says so.
    again = base / "plugin" / sync.AGAIN / f"{lacking}.md"
    again.parent.mkdir(parents=True)
    again.write_bytes((SKILLS / lacking / "SKILL.md").read_bytes())
    said = json.loads(done.stdout or "{}").get("added", [{}])[0].get("read")
    if said != str(plugin / carried / "SKILL.md"):
        fault(f"page carried twice: adding {carried} did not say that its SKILL.md is the page to read: {said}")
    done = run(plugin / "skill-updates" / "scripts" / "skill_sync.py", copy, "add", lacking)
    added = json.loads(done.stdout or "{}").get("added", [{}])
    pages = [top / sync.COMMANDS / f"{lacking}.md", top / sync.POINTERS / lacking / "SKILL.md"]
    texts = [page.read_text(encoding="utf-8") if page.is_file() else "" for page in pages]
    about = sync.first_sentence(sync.said_at_top(SKILLS / lacking / "SKILL.md")["description"])
    if done.returncode != 0 or done.stderr.strip() or added[0].get("read") != str(again):
        fault(f"page carried twice: {lacking} was not added, or was not said to be read where its page is: "
              f"{done.returncode} {added} {done.stderr.strip()[:120]}")
    if not all(f"`skills/{lacking}/SKILL.md`" in text and f"`{sync.AGAIN}/{lacking}.md`" in text
               and about[:40] in text for text in texts):
        fault(f"page carried twice: the commands of {lacking} do not say what it is for and both places it can be read")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the commands an instance holds for its skills.")
    parser.add_argument("--validator", help="the agentskills command, to check each skill written for other apps")
    parser.add_argument("--github", action="store_true", help="also print each fault as a GitHub annotation")
    args = parser.parse_args()
    sync = load(SKILLS / "skill-updates" / "scripts" / "skill_sync.py")
    catalog = json.loads((SKILLS / "catalog.json").read_text(encoding="utf-8"))
    names = {entry["name"]: entry["type"] for entry in catalog["skills"]}
    if not {"tasks", "people", "outbox"} <= set(names) or names["tasks"] not in sync.WHEN_WANTED \
            or names["people"] not in ("core", "method"):
        fault("the made-up instances need tasks as an interest or shared skill, and people and outbox in the core")
    else:
        # The plugin's core and method skills are the app's to list: tasks, and theirs.
        beside = {"tasks": "tasks-user", "people-user": "people-user", "sourdough-bakes-user": "sourdough-bakes-user"}
        with tempfile.TemporaryDirectory() as base:
            copy = make(Path(base), catalog)
            check_copy(sync, copy, beside, args.validator)
            listed = run(SKILLS / "skill-updates" / "scripts" / "skill_sync.py", copy, "list").stdout
            if not 0 < len(listed) < SHOWN or not all(name in listed for name in names):
                fault(f"the list of skills is {len(listed)} characters, or lacks one")
            # A list that still notes a clone, from when one could stand in the plugin's place: the same commands.
            check_clone_noted(sync, make(Path(base), catalog, shape="a-clone-noted"), beside)
            check_names_no_plugin(Path(base), catalog)
            check_page_not_carried(sync, Path(base), catalog)
    for text in faults:
        print(f"::error::{text}" if args.github else text)
    if not faults:
        print("Each skill can be called by its name.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
