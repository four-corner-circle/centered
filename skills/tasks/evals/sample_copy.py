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
"""Build a sample personal instance of Centered for testing the tasks skills.

    python3 sample_copy.py DIRECTORY [--tasks] [--states] [--marks]
                           [--with SKILL] [--without SKILL] [--own-copy] [--own]
    python3 sample_copy.py DIRECTORY --plugin [--tasks] [--states] [--marks]
                           [--own-copy] [--own]

Starts from the sample instance built for the skill-updates skill: a set-up
instance holding every published skill and two invented people, with a
stand-in for the published repository beside it.

    --tasks     adds ten invented tasks still open and one that is done
    --states    one of those tasks is started, one is waiting and one is
                paused
    --marks     some tasks carry the marks, as the person said them: the
                boiler and the gym are urgent, the passport and a day off
                to rest are important, and the kettle is no rush. With
                --with projects, painting comes before the curtains and is
                the person's next step, and Dee is picking up the paint,
                with a thread for what she said she would do
    --with      the person has used another of the tasks skills
                (projects, task-steps, task-rhythms): adds a few invented
                records in its shape. May be given more than once.
    --without   leaves a skill out altogether, for comparison: it is taken
                out of the instance and the stand-in does not offer it. What
                its invented records say is kept in plain words instead,
                the way it would be without that skill. Without tasks, the
                other three go too. May be given more than once.
    --own-copy  adds tasks-user, the person's own changed copy of tasks,
                used in its place: it keeps where a task is to be done,
                in `where`
    --own       adds task-diary-user, an invented skill of the person's own
                that adds to tasks and to projects, and has something to
                do after a change. Its description does not say so; only
                its instructions do.
    --plugin    Centered is installed as a plugin, and the instance holds only
                the person's own files: the sample built for skill-updates
                with --plugin --unchanged, with tasks added to the person's
                list as it is first wanted. Its skills of the person's own
                are made by the plugin's scripts, and everything is pushed
                to the instance's remote. Beside a plugin, task-diary-user adds
                to tasks alone, as projects is not on the list.

Nobody and nothing in it is real.

Prints the instance's path on success.

Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
EXTRAS = ("projects", "task-steps", "task-rhythms")

# id, name, when, state, ended
TASKS = [
    ("ring-the-plumber-about-the-boiler", "Ring the plumber about the boiler", None, "open", None),
    ("put-up-curtains-in-the-spare-room", "Put up curtains in the spare room", None, "open", None),
    ("book-the-car-in-for-its-service", "Book the car in for its service", "2026-12-10", "open", None),
    ("renew-my-passport", "Renew my passport", "2027-06", "open", None),
    ("buy-a-bike-light", "Buy a bike light", None, "open", None),
    ("cancel-the-gym-membership", "Cancel the gym membership", "2026-12-31", "open", None),
    ("descale-the-kettle", "Descale the kettle", None, "open", None),
    ("sort-the-box-of-cables", "Sort the box of cables", None, "open", None),
    ("return-the-library-books", "Return the library books", "2026-12-19", "open", None),
    ("find-a-new-dentist", "Find a new dentist", None, "open", None),
    ("order-printer-ink", "Order printer ink", None, "done", "2026-12-08"),
]
DATES = ["2026-11-12T08:10:00-05:00", "2026-11-19T21:30:00-05:00", "2026-11-27T12:05:00-05:00",
         "2026-12-01T19:40:00-05:00", "2026-12-03T09:15:00-05:00", "2026-12-04T18:00:00-05:00",
         "2026-12-06T10:20:00-05:00", "2026-12-06T10:21:00-05:00", "2026-12-07T16:45:00-05:00",
         "2026-12-09T07:55:00-05:00", "2026-12-02T13:00:00-05:00"]
PROJECT = "interests/projects/projects/redo-the-spare-room"

OWN_WHERE_ROW = (
    "| `where` | Only if they said where it is to be done, in their words: `at the post office`. |\n"
)

OWN_SKILL = """---
name: task-diary-user
description: Keeps a diary of what the person finished, a line at a time in their own words, so they can look back on it. Use when they ask what they have finished lately or want to see their diary.
metadata:
  version: "0.1.0"
  centered-type: user
  centered-enhances: ENHANCES
---

# Task diary

The person likes to look back on what they finished, in the words they
used when they said so.

After any change that sets a task or a project to `done`, add one line to
`records/interests/tasks/log/`, by month:

```json
{"at": "2026-12-15", "what": "finished", "about": ["interests/tasks/tasks/buy-a-bike-light"], "said": "got the bike light at last"}
```

`said` is what they said, as they said it. Commit the line straight after
the change, under `tasks:`, with this skill's `Skill:` line. Say nothing
about the diary unless they ask for it.

When they ask for their diary, read the log and answer in a few lines.
"""


def run(args: list[str], cwd: Path, date: str | None = None) -> str:
    env = dict(os.environ)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def commit(copy: Path, message: str, date: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", message], copy, date=date)


def version(skill_md: Path) -> str:
    return re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")).group(1)


def thing(fields: dict, body: str = "") -> str:
    """Write a record: frontmatter fields in order, then an optional body."""
    lines = ["---"]
    for key, value in fields.items():
        if value is None:
            continue
        if isinstance(value, list):
            lines.append(f"{key}:")
            for item in value:
                first = True
                for inner_key, inner_value in item.items():
                    lines.append(f"  {'- ' if first else '  '}{inner_key}: {inner_value}")
                    first = False
        elif key in {"when", "ended"}:
            lines.append(f'{key}: "{value}"')
        else:
            lines.append(f"{key}: {value}")
    lines.append("---")
    if body:
        lines += ["", body]
    return "\n".join(lines) + "\n"


def published(name: str) -> Path:
    """Where a published skill's SKILL.md is: in the instance, or in the plugin."""
    return PUBLISHED / name / "SKILL.md"


def change(path: Path, fields: dict, body: str = "") -> None:
    """Add fields and body words to a record that is already there."""
    text = path.read_text(encoding="utf-8")
    head, _, rest = text[4:].partition("\n---\n")
    kept = {}
    for line in head.splitlines():
        key, _, value = line.partition(": ")
        kept[key] = value.strip('"')
    kept.update(fields)
    path.write_text(thing(kept, (rest.strip() + "\n\n" + body).strip()), encoding="utf-8")


def add_extras(copy: Path, here: set[str], skill_lines) -> None:
    """Invented records for the other skills, in their shape or in plain words."""
    tasks = copy / "records" / "interests" / "tasks" / "tasks"
    asked = set(ARGS.extra)

    if "task-steps" in asked:
        path = tasks / "renew-my-passport.md"
        if "task-steps" in here:
            change(path, {"steps": [{"name": "Get photos done", "state": "done"},
                                    {"name": "Fill in the form", "state": "open"},
                                    {"name": "Post it", "state": "open"}]})
        else:
            change(path, {}, "Need to get photos done, fill in the form, then post it. Got the photos.")
        commit(copy, f"tasks: what renewing the passport takes\n\n{skill_lines('task-steps')}",
               "2026-12-05T11:00:00-05:00")

    if ARGS.states:
        notes = {
            "book-the-car-in-for-its-service": ("waiting", "The garage is ringing back with a slot."),
            "sort-the-box-of-cables": ("started", "Made a start on it."),
            "find-a-new-dentist": ("paused", "On hold for now."),
        }
        for task_id, (state, words) in notes.items():
            if "tasks" in ARGS.without:
                change(tasks / f"{task_id}.md", {}, words)
            elif state == "waiting":
                change(tasks / f"{task_id}.md", {"state": state, "waiting_on": "the garage ringing back with a slot"})
            else:
                change(tasks / f"{task_id}.md", {"state": state})
        commit(copy, f"tasks: where the car, the cables and the dentist stand\n\n{skill_lines('tasks')}",
               "2026-12-11T18:30:00-05:00")

    if "task-rhythms" in asked:
        if "task-rhythms" in here:
            (tasks / "put-the-bins-out.md").write_text(
                thing({"name": "Put the bins out", "state": "open", "rhythm": "every Thursday"}), encoding="utf-8")
            (tasks / "wash-the-car.md").write_text(
                thing({"name": "Wash the car", "state": "open", "rhythm": "about once a month"}), encoding="utf-8")
            log = tasks.parent / "log"
            log.mkdir(exist_ok=True)
            (log / "2026-11.jsonl").write_text(
                json.dumps({"at": "2026-11-14", "task": "interests/tasks/tasks/wash-the-car", "did": "done"}) + "\n"
                + json.dumps({"at": "2026-11-26", "task": "interests/tasks/tasks/put-the-bins-out", "did": "done"}) + "\n",
                encoding="utf-8")
            (log / "2026-12.jsonl").write_text(
                json.dumps({"at": "2026-12-03", "task": "interests/tasks/tasks/put-the-bins-out", "did": "done"}) + "\n"
                + json.dumps({"at": "2026-12-10", "task": "interests/tasks/tasks/put-the-bins-out", "did": "done"}) + "\n",
                encoding="utf-8")
        else:
            (tasks / "put-the-bins-out.md").write_text(
                thing({"name": "Put the bins out", "state": "open"},
                      "Every Thursday. Done on 26 November, 3 December and 10 December."), encoding="utf-8")
            (tasks / "wash-the-car.md").write_text(
                thing({"name": "Wash the car", "state": "open"},
                      "About once a month. Done on 14 November."), encoding="utf-8")
        commit(copy, f"tasks: the bins and the car wash\n\n{skill_lines('task-rhythms')}", "2026-12-10T20:00:00-05:00")

    if "projects" in asked:
        mine = {"project": PROJECT} if "projects" in here else {}
        words = "" if "projects" in here else "Part of redoing the spare room."
        if "projects" in here:
            path = copy / "records" / "interests" / "projects" / "projects" / "redo-the-spare-room.md"
            path.parent.mkdir(parents=True)
            path.write_text(thing({"name": "Redo the spare room", "state": "open"},
                                  "So Mum can stay over."), encoding="utf-8")
        change(tasks / "put-up-curtains-in-the-spare-room.md", mine, words)
        (tasks / "paint-the-spare-room-walls.md").write_text(
            thing({"name": "Paint the spare room walls", "state": "open", **mine}, words), encoding="utf-8")
        (tasks / "buy-a-bed-frame.md").write_text(
            thing({"name": "Buy a bed frame", "state": "done", "ended": "2026-12-05", **mine}, words),
            encoding="utf-8")
        commit(copy, f"projects: redoing the spare room\n\n{skill_lines('projects')}", "2026-12-05T15:10:00-05:00")


    if ARGS.marks:
        change(tasks / "ring-the-plumber-about-the-boiler.md", {"urgent": "true"}, "The boiler's packed in. It's urgent.")
        change(tasks / "cancel-the-gym-membership.md", {"urgent": "true"}, "Urgent, before they take another payment.")
        change(tasks / "renew-my-passport.md", {"important": "true"}, "This one matters.")
        change(tasks / "descale-the-kettle.md", {"urgent": "false"}, "No rush.")
        (tasks / "take-a-day-off-to-rest.md").write_text(
            thing({"name": "Take a day off to rest", "state": "open", "important": "true"}, "It matters."),
            encoding="utf-8")
        commit(copy, f"tasks: what is urgent and what matters\n\n{skill_lines('tasks')}", "2026-12-12T09:30:00-05:00")

    if ARGS.marks and "projects" in here:
        project = copy / "records" / PROJECT
        change(project.with_suffix(".md"), {}, "Paint first, then the curtains.")
        change(tasks / "paint-the-spare-room-walls.md", {"next_step": "true"})
        dee = "personhood/people/deirdre-walsh"
        thread = "personhood/threads/dee-picking-up-the-paint"
        (tasks / "pick-up-the-paint.md").write_text(thing({
            "name": "Pick up the paint", "state": "open", "project": PROJECT, "owner": dee,
            "next_step": "true", "about": f"[{thread}]"}), encoding="utf-8")
        (copy / "records" / thread).parent.mkdir(parents=True, exist_ok=True)
        (copy / "records" / f"{thread}.md").write_text(thing({
            "name": "Dee picking up the paint", "with": f"[{dee}]", "state": "open",
            "next": "Dee picks up the paint from the trade counter in her van", "whose_move": "theirs"},
            "# Dee picking up the paint\n\n- 2026-12-12: Dee said she'd pick up the paint from the trade counter"
            " in her van."), encoding="utf-8")
        threads = version(published("open-threads"))
        commit(copy, f"projects: paint first, and Dee is picking up the paint\n\n{skill_lines('projects')}\n"
                     f"Skill: open-threads {threads}", "2026-12-12T18:20:00-05:00")


ARGS = argparse.Namespace(extra=[], without=[], states=False, marks=False)
PUBLISHED = Path("skills")  # where the published skills are: the instance's skills folder, or the plugin's


def leave_out(copy: Path, names: list[str], date: str) -> None:
    """Take skills out of the instance and out of what is published, for comparison."""
    if not names:
        return
    source = copy.with_name(copy.name + "-sources") / "centered"
    for name in names:
        shutil.rmtree(source / "skills" / name)
        run([sys.executable, "skills/skill-updates/scripts/skill_sync.py", "remove", name], copy)
    run(["uv", "run", "--quiet", "scripts/build_catalog.py"], source)
    kept = copy / "catalogs" / "centered.json"
    catalog = json.loads(kept.read_text(encoding="utf-8"))
    catalog["skills"] = [entry for entry in catalog["skills"] if entry["name"] not in names]
    kept.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    updates = version(copy / "skills" / "skill-updates" / "SKILL.md")
    commit(copy, f"skills: remove {', '.join(names)}\n\nSkill: skill-updates {updates}", date)


def main() -> int:
    global ARGS, PUBLISHED
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the tasks skills.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--tasks", action="store_true", help="add invented tasks")
    parser.add_argument("--states", action="store_true", help="one task started, one waiting, one paused")
    parser.add_argument("--marks", action="store_true",
                        help="some tasks marked urgent or important; with projects, next steps and Dee's part")
    parser.add_argument("--with", dest="extra", metavar="SKILL", action="append", default=[], choices=EXTRAS,
                        help="add invented records in this skill's shape")
    parser.add_argument("--without", metavar="SKILL", action="append", default=[], choices=("tasks", *EXTRAS),
                        help="leave this skill out altogether, for comparison")
    parser.add_argument("--own-copy", action="store_true",
                        help="the person has tasks-user, a changed copy of tasks that keeps where a task is to be done")
    parser.add_argument("--own", action="store_true",
                        help="add an invented skill of the person's own that acts after a change")
    parser.add_argument("--plugin", action="store_true",
                        help="Centered is installed as a plugin, and the instance holds only the person's own files")
    args = ARGS = parser.parse_args()
    if args.plugin and (args.extra or args.without):
        parser.error("--plugin goes with --tasks, --states, --marks, --own-copy and --own alone")

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_copy.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory),
                            *(["--plugin", "--unchanged"] if args.plugin else [])], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    PUBLISHED = copy.with_name(copy.name + "-plugin") / "skills" if args.plugin else copy / "skills"
    script = lambda skill, name: str(PUBLISHED / skill / "scripts" / name)  # noqa: E731
    bare = "tasks" in args.without
    here = set() if bare else {name for name in args.extra if name not in args.without}
    try:
        gone = sorted({"tasks", *EXTRAS} if bare else set(args.without))
        leave_out(copy, gone, "2026-11-12T08:09:00-05:00")
        if args.plugin:  # tasks joins the person's list the first time it is wanted
            run([sys.executable, script("skill-updates", "skill_sync.py"), "add", "tasks"], copy)
            finder = version(published("skill-finder"))
            commit(copy, f"skills: add tasks\n\nSkill: skill-finder {finder}", "2026-11-12T08:09:00-05:00")
        records = version(published("plain-text-records"))
        if args.own and not bare:
            enhances = "tasks" if "projects" in gone or args.plugin else "tasks projects"
            own = copy / "skills" / "task-diary-user" / "SKILL.md"
            own.parent.mkdir(parents=True)
            own.write_text(OWN_SKILL.replace("ENHANCES", enhances), encoding="utf-8")
            run([sys.executable, script("skill-maker", "new_skill.py"), "register", "task-diary-user"], copy)
            maker = version(published("skill-maker"))
            commit(copy, f"skills: make task-diary-user\n\nSkill: skill-maker {maker}", "2026-11-21T09:00:00-05:00")

        if args.own_copy and not bare:
            run([sys.executable, script("skill-updates", "skill_sync.py"), "copy", "tasks"], copy)
            own = copy / "skills" / "tasks-user" / "SKILL.md"
            text = own.read_text(encoding="utf-8")
            row = "| `ended` |"
            assert row in text
            own.write_text(text.replace(row, OWN_WHERE_ROW + row, 1), encoding="utf-8")
            maker = version(published("skill-maker"))
            commit(copy, "skills: change tasks-user\n\nA task can keep where it is to be done.\n\n"
                         f"Skill: skill-maker {maker}", "2026-11-21T09:30:00-05:00")

        def skill_lines(name: str) -> str:
            for candidate in (name, "tasks", "everyday-capture"):
                skill_md = published(candidate)
                if skill_md.is_file():
                    return f"Skill: {candidate} {version(skill_md)}\nSkill: plain-text-records {records}"
            return f"Skill: plain-text-records {records}"

        if args.tasks:
            folder = copy / "records" / "interests" / "tasks" / "tasks"
            folder.mkdir(parents=True, exist_ok=True)
            for (task_id, name, when, state, ended), date in zip(TASKS, DATES):
                if bare:
                    if state != "open":
                        continue
                    text = thing({"name": name, "when": when})
                else:
                    text = thing({"name": name, "state": state, "when": when, "ended": ended})
                (folder / f"{task_id}.md").write_text(text, encoding="utf-8")
                commit(copy, f"tasks: {name[0].lower()}{name[1:]}\n\n{skill_lines('tasks')}", date)
            if not bare:
                add_extras(copy, here, skill_lines)
        if args.plugin:
            run(["git", "push", "-q", "origin", "main"], copy)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
