---
name: dice
description: Rolls dice fairly when the person asks, using a real random number from a small script instead of making one up. Use whenever they say roll, toss or throw dice or a die, name dice in the usual way (d20, 2d6, 3d6+2, d100, percentile), ask for a coin flip, or say things like "roll for it", "give me a number from one to six" or "roll with advantage".
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.0"
  centered-type: shared
---

# Dice

Never pick a number yourself. A number an assistant "rolls" in its head
is not random, and people can tell. Run the script and say what it says:

```bash
python3 scripts/dice.py 2d6+3
python3 scripts/dice.py d20 d20      # two separate rolls
python3 scripts/dice.py d20 --advantage
python3 scripts/dice.py coin
```

| They say | Pass |
|---|---|
| "a d20", "roll twenty" | `d20` |
| "two six-sided dice", "2d6" | `2d6` |
| "3d6 plus 2" | `3d6+2` |
| "percentile", "d100", "d%" | `d100` |
| "with advantage" / "with disadvantage" | add `--advantage` / `--disadvantage` (d20 only) |
| "flip a coin", "heads or tails" | `coin` |
| "a number from 1 to N" | `dN` |

With no dice named, roll one d6.

The script prints JSON: each die, any modifier, and the total. Reply in
a line: the total first, then the dice in brackets when there was more
than one, such as "14 (6, 5, +3)". For advantage or disadvantage, give
both d20s and say which one counts.

Rolls are not kept. If the person is playing a game that another skill
keeps, such as a role-playing campaign, that skill decides whether a
roll is worth noting.
