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
"""Work out daily targets to start from: calories, protein, carbohydrate, fat.

    python3 targets.py --height-cm N --weight-kg N --born DATE
                       --sex female|male|neither
                       --activity little|light|moderate|high
                       [--aim same|lose|gain] --on DATE [--json]

Uses the Mifflin-St Jeor equation for the energy a body uses at rest,
multiplied by a factor for how active the person is. Nothing is read from
the records and nothing is written: every figure is passed in.

    --sex       which form of the equation to use. "neither" uses the
                midpoint of the two forms.
    --activity  little: mostly sitting. light: on their feet or walking
                most days, or light exercise one to three days a week.
                moderate: exercise three to five days a week. high: hard
                exercise most days, or a physical job.
    --aim       same (default) keeps the weight where it is. lose takes
                15 percent off, gain adds 10 percent. The result is never
                below the energy used at rest.
    --on        today's date for the person, used to work out their age.

Calories are rounded to the nearest 50. Protein is 20 percent of them,
carbohydrate 50 percent and fat 30 percent, in grams rounded to the
nearest 5. These are a starting point for the person to change, from a
general formula. Nobody set them for this person. What was passed in about
their body is not printed again.

Exit codes: 0 printed; 2 a value could not be used.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date

FORM = {"male": 5.0, "female": -161.0, "neither": -78.0}
FACTOR = {"little": 1.2, "light": 1.375, "moderate": 1.55, "high": 1.725}
AIM = {"same": 1.0, "lose": 0.85, "gain": 1.10}


def nearest(value: float, step: int) -> int:
    return int(round(value / step) * step)


def main() -> int:
    parser = argparse.ArgumentParser(description="Work out daily targets to start from.")
    parser.add_argument("--height-cm", type=float, required=True)
    parser.add_argument("--weight-kg", type=float, required=True)
    parser.add_argument("--born", required=True, help="date of birth, YYYY-MM-DD, or a year")
    parser.add_argument("--sex", choices=sorted(FORM), required=True)
    parser.add_argument("--activity", choices=list(FACTOR), required=True)
    parser.add_argument("--aim", choices=list(AIM), default="same")
    parser.add_argument("--on", required=True, help="today's date for the person, YYYY-MM-DD")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()

    try:
        today = date.fromisoformat(args.on)
        born = date.fromisoformat(args.born if len(args.born) > 4 else f"{args.born}-07-01")
    except ValueError as error:
        print(f"Could not read a date: {error}", file=sys.stderr)
        return 2
    age = today.year - born.year - ((today.month, today.day) < (born.month, born.day))
    # Centered is not meant for anyone under 18.
    if not (18 <= age <= 110 and 100 <= args.height_cm <= 250 and 30 <= args.weight_kg <= 350):
        print("One of age, height or weight is outside what this equation is meant for.", file=sys.stderr)
        return 2

    rest = 10 * args.weight_kg + 6.25 * args.height_cm - 5 * age + FORM[args.sex]
    used = rest * FACTOR[args.activity]
    aimed = max(used * AIM[args.aim], rest)
    kcal = nearest(aimed, 50)
    result = {
        "age": age,
        "at_rest_kcal": round(rest),
        "used_in_a_day_kcal": round(used),
        "kcal": kcal,
        "protein_g": nearest(kcal * 0.20 / 4, 5),
        "carbs_g": nearest(kcal * 0.50 / 4, 5),
        "fat_g": nearest(kcal * 0.30 / 9, 5),
        "how": (f"Mifflin-St Jeor at age {age}: about {round(rest)} kcal at rest, times {FACTOR[args.activity]} for "
                f"'{args.activity}' activity is about {round(used)} kcal a day, aim '{args.aim}'."),
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(result["how"])
        print(f"Targets: kcal {result['kcal']}, protein_g {result['protein_g']}, "
              f"carbs_g {result['carbs_g']}, fat_g {result['fat_g']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
