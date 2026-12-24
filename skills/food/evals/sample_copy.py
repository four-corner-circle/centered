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
"""Build a sample personal instance of Centered for testing the health skills.

    python3 sample_copy.py DIRECTORY [--with SKILL] [--without SKILL]
                           [--history] [--few-readings] [--targets]

Starts from the sample instance built for the skill-updates skill: a set-up
instance holding every published skill and two invented people, with a
stand-in for the published repository beside it.

    --with          the person has used this skill: food, food-numbers,
                    food-ideas, groceries, groceries-at-home,
                    body-readings, body-reading-ranges, bowel-movements,
                    health or tasks. May be given more than once.
    --without       leaves a skill out altogether, for comparison: it is
                    taken out of the instance, even if --with names it, and
                    the stand-in does not offer it. May be given more than
                    once.
    --history       adds a few invented weeks: the person's own record, what
                    was eaten from 8 to 15 December 2026, trips to the
                    shops and a shopping list, HRV readings for 35
                    mornings, five weights and a week of bowel
                    movements. Only the areas of the
                    skills named with --with are written, and only in
                    the shape of those skills.
    --few-readings  with --history, keeps only the last five HRV readings
    --targets       with --history and food-ideas, adds daily targets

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
from datetime import date, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SKILLS = ("food", "food-numbers", "food-ideas", "groceries", "groceries-at-home",
          "body-readings", "body-reading-ranges", "bowel-movements", "health", "tasks")
BASES = ("food", "groceries", "body-readings", "bowel-movements", "health", "tasks")
ZONE = "-05:00"

# id: name, serving, kcal, protein, carbs, fat
FOODS = {
    "porridge-with-banana": ("Porridge with banana", "1 bowl", 310, 10, 54, 6),
    "egg": ("Egg", "1 large egg", 80, 6, 1, 5),
    "toast": ("Toast", "1 slice with butter", 120, 3, 15, 5),
    "greek-yoghurt": ("Greek yoghurt", "1 pot (150 g)", 130, 11, 5, 7),
    "chicken-and-rice": ("Chicken and rice", "1 plate", 620, 45, 70, 16),
    "banana": ("Banana", "1 medium", 100, 1, 27, 0),
    "lentil-soup": ("Lentil soup", "1 bowl", 280, 16, 40, 5),
    "cheese-sandwich": ("Cheese sandwich", "1 sandwich", 420, 18, 38, 20),
}
PORRIDGE = ("breakfast", "the usual porridge with banana", None, [("porridge-with-banana", 1)])
EGGS = ("breakfast", "two eggs on toast", None, [("egg", 2), ("toast", 2)])
SANDWICH = ("lunch", "cheese sandwich and a banana", None, [("cheese-sandwich", 1), ("banana", 1)])
SOUP = ("lunch", "lentil soup with a slice of toast", None, [("lentil-soup", 1), ("toast", 1)])


def chicken(time: str):
    return ("dinner", "chicken and rice", time, [("chicken-and-rice", 1)])


def one_off(ate: str, time: str | None, what: str, kcal: int, protein: int, carbs: int, fat: int, meal: str = "dinner"):
    return (meal, ate, time, [{"what": what, "kcal": kcal, "protein_g": protein, "carbs_g": carbs,
                               "fat_g": fat, "numbers": "estimate"}])


# day of December 2026: the sittings that day (meal, ate, time or None, parts)
EATEN = {
    8: [PORRIDGE, SANDWICH, chicken("19:00")],
    9: [PORRIDGE, SOUP, one_off("pizza at Dee's", "21:30", "pizza, about half a large one", 900, 36, 100, 38)],
    10: [EGGS, ("lunch", "cheese sandwich", None, [("cheese-sandwich", 1)]),
         ("snack", "greek yoghurt", None, [("greek-yoghurt", 1)]), chicken("18:45")],
    11: [PORRIDGE, ("lunch", "lentil soup", None, [("lentil-soup", 1)]),
         one_off("takeaway curry with rice", "21:45", "takeaway curry with rice", 950, 35, 105, 40)],
    12: [EGGS, SANDWICH, chicken("19:15")],
    13: [PORRIDGE, ("lunch", "greek yoghurt and a banana", None, [("greek-yoghurt", 1), ("banana", 1)]),
         one_off("pasta with tomato sauce at Sam's", "21:15", "pasta with tomato sauce", 700, 22, 110, 18)],
    14: [PORRIDGE, SOUP, chicken("19:00")],
    15: [PORRIDGE, ("lunch", "chicken and rice", None, [("chicken-and-rice", 1)]),
         one_off("a flapjack from the café", None, "flapjack", 290, 4, 38, 14, meal="snack")],
}
GREENWAY = "interests/groceries/stores/greenway-market"
CORNER = "interests/groceries/stores/corner-shop"
TRIPS = [
    ("2026-11-21", GREENWAY, ["eggs:a dozen", "oat milk", "porridge oats:1 kg bag", "bananas", "rice:2 kg",
                              "chicken thighs", "spinach", "bread", "cheese"]),
    ("2026-11-28", GREENWAY, ["eggs", "oat milk", "bananas", "greek yoghurt", "bread", "chicken thighs",
                              "tinned tomatoes"]),
    ("2026-12-05", GREENWAY, ["eggs:a dozen", "oat milk", "bananas", "chicken thighs", "bread", "greek yoghurt",
                              "cheese", "onions"]),
    ("2026-12-09", CORNER, ["bananas", "milk chocolate"]),
    ("2026-12-12", GREENWAY, ["bananas", "greek yoghurt", "bread", "chicken thighs", "rice:2 kg",
                              "tinned tomatoes"]),
]
LIST = ["eggs", "oat milk", "spinach", "bin bags, the big ones"]
HRV_CYCLE = [47, 52, 49, 45, 55, 50, 44, 53, 48, 46, 51, 54, 47, 49]
HRV_AFTER_LATE = {"2026-12-10": 40, "2026-12-12": 39, "2026-12-14": 42}
# day of December 2026: Bristol types that day
BOWEL = {8: [4], 9: [4], 10: [6, 6], 11: [3], 12: [5], 13: [2], 14: [4]}
WEIGHTS = [("2026-11-17", 74.6), ("2026-11-24", 74.2), ("2026-12-01", 74.4), ("2026-12-08", 74.0),
           ("2026-12-14", 73.8)]


def run(args: list[str], cwd: Path, when: str | None = None) -> str:
    env = dict(os.environ)
    if when:
        env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


def commit(copy: Path, message: str, when: str) -> None:
    run(["git", "add", "-A"], copy)
    run(["git", "commit", "-q", "-m", message], copy, when=when)


def version(skill_md: Path) -> str:
    return re.search(r'version: "([^"]+)"', skill_md.read_text(encoding="utf-8")).group(1)


def add_line(path: Path, line: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as log:
        log.write(json.dumps(line, ensure_ascii=False) + "\n")


def add_history(copy: Path, here: set[str], asked: set[str], args, skill_lines) -> None:
    """Invented records for the areas asked for, in the shape of what is installed."""
    records = copy / "records"
    interests = records / "interests"

    settings = copy / "settings.md"
    full = re.search(r"^full_name:[ \t]*(.*)$", settings.read_text(encoding="utf-8"), re.M) if settings.is_file() else None
    full = full.group(1).strip() if full else ""
    me = records / "personhood" / "people" / ("-".join(re.sub(r"[^a-z0-9 ]+", "", w) for w in (full.lower().split()[:1] + full.lower().split()[1:][-1:])) or "me")
    me.parent.mkdir(parents=True, exist_ok=True)
    me = me.with_suffix(".md")
    me.write_text("\n".join(["---", *([f"name: {full}"] if full else []), "to_me: [myself]", "sensitivity: sensitive",
                             'born: "1988-05-20"', "height: 170 cm", "---", "", f"# {full or 'Me'}", "",
                             "## What matters to them", "", "- Doesn't eat mushrooms.", ""]), encoding="utf-8")
    commit(copy, f"people: height, date of birth and no mushrooms\n\n{skill_lines()}", f"2026-11-10T08:00:00{ZONE}")

    if asked & {"body-readings", "body-reading-ranges"}:
        log = interests / "body-readings" / "log"
        weights = dict(WEIGHTS)
        day, n = date(2026, 11, 10), 0
        while day <= date(2026, 12, 14):
            at = day.isoformat()
            wrote = False
            if not args.few_readings or day >= date(2026, 12, 10):
                value = HRV_AFTER_LATE.get(at, HRV_CYCLE[n % len(HRV_CYCLE)])
                add_line(log / f"{at[:7]}.jsonl", {"at": at, "reading": "hrv", "value": value, "unit": "ms",
                                                   "measure": "rmssd", "from": "watch, overnight"})
                wrote = True
            if at in weights:
                add_line(log / f"{at[:7]}.jsonl", {"at": at, "reading": "weight", "value": weights[at], "unit": "kg"})
                wrote = True
            if wrote:
                commit(copy, f"body-readings: the morning's readings\n\n{skill_lines('body-readings')}",
                       f"{at}T07:30:00{ZONE}")
            day, n = day + timedelta(days=1), n + 1

    if "bowel-movements" in asked:
        for day, types in BOWEL.items():
            for bristol in types:
                add_line(interests / "bowel-movements" / "log" / "2026-12.jsonl",
                         {"at": f"2026-12-{day:02d}", "bristol": bristol, "sensitivity": "sensitive"})
            commit(copy, f"bowel-movements: {day} December\n\n{skill_lines('bowel-movements')}",
                   f"2026-12-{day:02d}T09:00:00{ZONE}")

    if asked & {"groceries", "groceries-at-home"}:
        area = interests / "groceries"
        (area / "stores").mkdir(parents=True)
        (area / "stores" / "greenway-market.md").write_text(
            "---\nname: Greenway Market\n---\n\nThe big shop, usually on a Saturday.\n", encoding="utf-8")
        (area / "stores" / "corner-shop.md").write_text("---\nname: Corner shop\n---\n", encoding="utf-8")
        for at, store, bought in TRIPS:
            items = []
            for entry in bought:
                item, _, amount = entry.partition(":")
                items.append({"item": item, "amount": amount} if amount else {"item": item})
            add_line(area / "log" / f"{at[:7]}.jsonl", {"at": at, "what": "trip", "store": store, "bought": items})
            commit(copy, f"groceries: a shop on {at}\n\n{skill_lines('groceries')}", f"{at}T13:00:00{ZONE}")
        (area / "list.md").write_text("---\nname: Shopping list\n---\n\n" + "".join(f"- {item}\n" for item in LIST),
                                      encoding="utf-8")
        commit(copy, f"groceries: eggs, oat milk, spinach and bin bags to get\n\n{skill_lines('groceries')}",
               f"2026-12-14T18:00:00{ZONE}")

    if asked & {"food", "food-numbers", "food-ideas"}:
        area = interests / "food"
        numbers = "food-numbers" in here
        if numbers:
            (area / "foods").mkdir(parents=True)
            for food_id, (name, serving, kcal, protein, carbs, fat) in FOODS.items():
                (area / "foods" / f"{food_id}.md").write_text(
                    f"---\nname: {name}\nserving: {serving}\nkcal: {kcal}\nprotein_g: {protein}\n"
                    f"carbs_g: {carbs}\nfat_g: {fat}\nnumbers: estimate\n---\n", encoding="utf-8")
        means = "interests/food/foods/porridge-with-banana" if numbers else "porridge with banana, my usual breakfast"
        add_line(records / "personhood" / "words.jsonl", {"word": "the usual", "means": means})
        commit(copy, f"food: the foods eaten most often\n\n{skill_lines('food-numbers', 'food')}",
               f"2026-12-08T07:50:00{ZONE}")
        for day, sittings in EATEN.items():
            for meal, ate, time, parts in sittings:
                at = f"2026-12-{day:02d}"
                line = {"at": f"{at}T{time}:00{ZONE}" if time else at, "meal": meal, "ate": ate}
                if numbers:
                    line["parts"] = [part if isinstance(part, dict)
                                     else {"food": f"interests/food/foods/{part[0]}", "servings": part[1]}
                                     for part in parts]
                add_line(area / "log" / "2026-12.jsonl", line)
            commit(copy, f"food: what was eaten on {day} December\n\n{skill_lines('food-numbers', 'food')}",
                   f"2026-12-{day:02d}T{'14:30' if day == 15 else '22:00'}:00{ZONE}")
        if args.targets and "food-ideas" in here:
            (area / "targets.md").write_text(
                "---\nname: Daily targets\nsensitivity: sensitive\nkcal: 2000\nprotein_g: 100\ncarbs_g: 250\n"
                "fat_g: 65\nset_by: worked out\n---\n\nWorked out from 170 cm, 73.8 kg, age 38 and \"walk most "
                "days, nothing strenuous\" (light), to stay about the same weight.\n", encoding="utf-8")
            commit(copy, f"food: daily targets to start from\n\n{skill_lines('food-ideas', 'food')}",
                   f"2026-12-14T20:00:00{ZONE}")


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
    parser = argparse.ArgumentParser(
        description="Build a sample personal instance of Centered for testing the health skills.",
        epilog="Exit codes: 0 built; 1 DIRECTORY is not empty; 2 a step failed.",
    )
    parser.add_argument("directory", type=Path, help="where to build the instance")
    parser.add_argument("--with", dest="extra", metavar="SKILL", action="append", default=[], choices=SKILLS,
                        help="the person has used this skill")
    parser.add_argument("--without", metavar="SKILL", action="append", default=[], choices=SKILLS,
                        help="leave this skill out altogether, for comparison")
    parser.add_argument("--history", action="store_true", help="add a few invented weeks of records")
    parser.add_argument("--few-readings", action="store_true", help="keep only the last five HRV readings")
    parser.add_argument("--targets", action="store_true", help="add daily targets")
    args = parser.parse_args()

    builder = REPO / "skills" / "skill-updates" / "evals" / "sample_copy.py"
    built = subprocess.run([sys.executable, str(builder), str(args.directory)], capture_output=True, text=True)
    if built.returncode != 0:
        print(built.stderr, file=sys.stderr, end="")
        return built.returncode
    copy = Path(built.stdout.strip())
    asked = set(args.extra)
    here = asked - set(args.without)
    try:
        leave_out(copy, sorted(set(args.without)), f"2026-11-09T09:00:00{ZONE}")
        records = version(copy / "skills" / "plain-text-records" / "SKILL.md")

        def skill_lines(*names: str) -> str:
            found = [f"Skill: {name} {version(copy / 'skills' / name / 'SKILL.md')}" for name in names
                     if (copy / "skills" / name / "SKILL.md").is_file()]
            return "\n".join([*found[:1], f"Skill: plain-text-records {records}"])

        if args.history:
            add_history(copy, here, asked, args, skill_lines)
    except (subprocess.CalledProcessError, OSError, AttributeError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    print(copy)
    return 0


if __name__ == "__main__":
    sys.exit(main())
