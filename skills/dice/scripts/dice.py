#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
"""Roll dice with a real random source. Prints JSON.

Usage: dice.py [EXPR ...] [--advantage | --disadvantage]
EXPR is dice notation such as d20, 2d6, 3d6+2, 1d8+1d4-1, d100, d% or coin.
Each EXPR is rolled separately. With none, one d6 is rolled.
"""
import json
import re
import secrets
import sys

TERM = re.compile(r"([+-]?)(\d*)d(\d+|%)|([+-]?)(\d+)")


def roll(n, sides):
    return [secrets.randbelow(sides) + 1 for _ in range(n)]


def roll_expr(expr):
    text = expr.lower().replace(" ", "")
    if text in ("coin", "flip"):
        return {"expr": expr, "coin": secrets.choice(["heads", "tails"])}
    pos, dice, mod = 0, [], 0
    for m in TERM.finditer(text):
        if m.start() != pos:
            raise ValueError(f"can't read {expr!r}")
        pos = m.end()
        if m.group(3):
            sign = -1 if m.group(1) == "-" else 1
            n = int(m.group(2) or 1)
            sides = 100 if m.group(3) == "%" else int(m.group(3))
            if not (1 <= n <= 100 and 2 <= sides <= 1000):
                raise ValueError(f"{expr!r} is out of range (1-100 dice, 2-1000 sides)")
            dice.append({"die": f"d{sides}", "sign": sign, "rolls": roll(n, sides)})
        else:
            mod += int(m.group(4) + m.group(5))
    if pos != len(text) or not dice:
        raise ValueError(f"can't read {expr!r}")
    total = sum(d["sign"] * sum(d["rolls"]) for d in dice) + mod
    return {"expr": expr, "dice": dice, "modifier": mod, "total": total}


def main(argv):
    mode = None
    exprs = []
    for a in argv:
        if a in ("--advantage", "--disadvantage"):
            mode = a[2:]
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            exprs.append(a)
    try:
        if mode:
            pair = roll(2, 20)
            keep = max(pair) if mode == "advantage" else min(pair)
            print(json.dumps({"expr": "d20", mode: True, "rolls": pair, "kept": keep, "total": keep}))
            return 0
        results = [roll_expr(e) for e in (exprs or ["d6"])]
    except ValueError as e:
        print(json.dumps({"error": str(e)}))
        return 2
    print(json.dumps(results[0] if len(results) == 1 else results))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
