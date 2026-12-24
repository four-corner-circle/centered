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
"""Roll dice with a real random source. Prints JSON.

Usage: dice.py [EXPR ...] [--advantage | --disadvantage]
EXPR is dice notation such as d20, 2d6, 3d6+2, 1d8+1d4-1, d100, d% or coin.
Each EXPR is rolled separately. With none, one d6 is rolled.

--advantage and --disadvantage are for one d20, with or without a modifier:
d20, d20+5, d20-1, or no EXPR at all, which means a d20. Two d20s are rolled,
the higher or the lower is kept, and the modifier is added to the one kept.

What cannot be read, or does not fit, is refused: no roll is printed, one
line on standard error says why, and the exit code is 2.
"""
import json
import re
import secrets
import sys

TERM = re.compile(r"([+-]?)(\d*)d(\d+|%)|([+-]?)(\d+)")


def roll(n, sides):
    return [secrets.randbelow(sides) + 1 for _ in range(n)]


def read_expr(expr):
    """What EXPR names: its dice, each as (sign, how many, sides), and its modifier. A coin has no dice."""
    text = re.sub(r"\s*([+-])\s*", r"\1", expr.strip().lower())  # spaces only around a sign
    if text in ("coin", "flip"):
        return [], 0
    pos, dice, mod = 0, [], 0
    for m in TERM.finditer(text):
        if m.start() != pos or (pos and not (m.group(1) or m.group(4))):  # a later term needs its sign
            raise ValueError(f"can't read {expr!r}")
        pos = m.end()
        if m.group(3):
            sign = -1 if m.group(1) == "-" else 1
            n = int(m.group(2) or 1)
            sides = 100 if m.group(3) == "%" else int(m.group(3))
            if not (1 <= n <= 100 and 2 <= sides <= 1000):
                raise ValueError(f"{expr!r} is out of range (1-100 dice, 2-1000 sides)")
            dice.append((sign, n, sides))
        else:
            mod += int(m.group(4) + m.group(5))
    if pos != len(text) or not dice:
        raise ValueError(f"can't read {expr!r}")
    return dice, mod


def roll_expr(expr):
    named, mod = read_expr(expr)
    if not named:
        return {"expr": expr, "coin": secrets.choice(["heads", "tails"])}
    dice = [{"die": f"d{sides}", "sign": sign, "rolls": roll(n, sides)} for sign, n, sides in named]
    total = sum(d["sign"] * sum(d["rolls"]) for d in dice) + mod
    return {"expr": expr, "dice": dice, "modifier": mod, "total": total}


def roll_twice(exprs, mode):
    """Advantage or disadvantage: one d20 rolled twice, the higher or the lower kept."""
    expr = " ".join(exprs) if exprs else "d20"
    named, mod = read_expr(expr) if len(exprs) < 2 else ([], 0)
    if named != [(1, 1, 20)]:
        raise ValueError(f"{mode} is for one d20, with or without a modifier such as d20+5, not for {expr!r}")
    pair = roll(2, 20)
    keep = max(pair) if mode == "advantage" else min(pair)
    return {"expr": expr, mode: True, "rolls": pair, "kept": keep, "modifier": mod, "total": keep + mod}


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
        if "--advantage" in argv and "--disadvantage" in argv:
            raise ValueError("advantage and disadvantage were both asked for: name one of them, or neither")
        if mode:
            print(json.dumps(roll_twice(exprs, mode)))
            return 0
        results = [roll_expr(e) for e in (exprs or ["d6"])]
    except ValueError as e:
        print(f"dice: {e}", file=sys.stderr)
        return 2
    print(json.dumps(results[0] if len(results) == 1 else results))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
