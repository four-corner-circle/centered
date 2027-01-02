# Licensing

Copyright © 2026 Four-Corner Circle (4C²).

4C² Centered is published under two licenses. Which one applies depends on the
file.

| What | License | SPDX identifier |
|---|---|---|
| Code: every `.py` file, every file inside a `scripts/` folder, and every file under `.github/` but its Markdown | [Mozilla Public License 2.0](LICENSES/MPL-2.0.md) | `MPL-2.0` |
| Everything else, but for the 4C² logo and the license texts: skill instructions (`SKILL.md` and the files a skill keeps in `references/`, `assets/` and `evals/`), documentation, and data files | [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](LICENSES/CC-BY-NC-SA-4.0.md) | `CC-BY-NC-SA-4.0` |

Put simply: every Python file is MPL 2.0, and so is everything inside a
`scripts/` folder, whatever kind of file it is. Of the rest, every Markdown
file is CC BY-NC-SA 4.0. So are files of any other kind, such as JSON, JSON
Lines and YAML, unless they are under `.github/`. Those are code, and
MPL 2.0. The 4C² logo and the license texts are under neither license: see
[What the licenses do not cover](#what-the-licenses-do-not-cover).

**A skill's instructions are under CC BY-NC-SA 4.0 even though an assistant
acts on them much as a computer runs a program.** A `SKILL.md` and the
files it points to are written work, and the non-commercial term applies
to them however they are used: read by a person, loaded by an assistant,
or built into another product. Only the scripts a skill carries are under
MPL 2.0.

**Using your own copy is not commercial use.** Keeping your own life in
your own instance, including your own work, is what 4C² Centered is for.
Selling 4C² Centered or its skills, offering them as a service to
others, or building them into a product is commercial use, and needs
permission.

If a file states a different license inside it, that statement wins for that
file.

This page is a summary to help you find your way. The license texts in
[`LICENSES/`](LICENSES/) are what govern.

## What you may do

**With the code (MPL 2.0)** you may use, change and share it, including
commercially. If you share a changed version of an MPL file, you share that
file's source under MPL 2.0 as well.

**With everything else (CC BY-NC-SA 4.0)** you may copy, adapt and share it,
as long as you:

- **give credit** (see [How to give credit](#how-to-give-credit)),
- **share what you adapt under the same license**, and
- **do not use it for commercial purposes without permission.**

## Commercial use

The non-commercial term covers the skill instructions and the documentation.
You may not use them commercially **without permission**. Selling them,
selling a renamed or reworded copy of them, or shipping them inside a paid
product or service are all commercial use.

Permission is something we are glad to talk about. If you see a commercial
opportunity for 4C² Centered, such as a product, a service or an
integration, please write to **charles@fourcornercircle.com**.

The non-commercial term does not apply to the code. Nothing here adds any
restriction to the files under MPL 2.0.

4C² reserves the right to sell or license 4C² Centered, whole or
in part, under other terms. That includes what people contribute:
[the terms](docs/at-your-own-risk.md#what-you-send-to-us) and the
[contributor agreement](docs/contributor-agreement.md) say what a
contributor agrees to. Contributions are given freely, and contributing
does not come with a share of anything 4C² Centered earns.

## Open source and source-available

The code is open source. MPL 2.0 is approved by the
[Open Source Initiative](https://opensource.org/license/mpl-2-0).

The skill instructions and documentation are source-available: you can read,
use and adapt them, but the non-commercial term means they are not "open
source" as the Open Source Initiative defines it.

## How to give credit

When you share or adapt material under CC BY-NC-SA 4.0, include:

- the title and creator: *4C² Centered* by 4C²,
- the source: <https://github.com/four-corner-circle/centered>,
- the license: CC BY-NC-SA 4.0, with a link to
  <https://creativecommons.org/licenses/by-nc-sa/4.0/>,
- any notice that came with it, such as one on copyright or on
  warranties, and
- a note of what you changed, if you changed anything, beside any note of
  changes made before yours.

For example:

> Adapted from *4C² Centered* by 4C²
> (<https://github.com/four-corner-circle/centered>), licensed under
> [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
> Changes: shortened the instructions.

## How files are marked

**Python files** start with the notice MPL 2.0 asks for:

```python
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
```

**The YAML files under `.github/`** start with the same notice, and
`CODEOWNERS` there names MPL 2.0 in a line of its own.

**Skills** name both licenses in the `license` field of their `SKILL.md`, so
the terms travel with the skill wherever it is installed:

```yaml
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
```

**Documentation pages** end with a short license line.

**JSON and JSON Lines files** cannot hold a notice. The table at the top of
this page is their notice.

**The logo images** are the only files here that are not text, and carry
no notice. They are our own, as the next section says.

## What the licenses do not cover

- **Your own data.** When you use an instance of 4C² Centered, the
  records you create in it are yours. These licenses do not apply to
  them.
- **Names.** Neither license gives any right to use our full name, given
  at the top of this page, or the names "4C²", "4CC", "The 4C² Method",
  "4C² System", "Centered", "4C² Centered" or "4C² Centered for Obsidian"
  to present your own work as ours or as endorsed by us.
- **The 4C² logo.** The logo images in `docs/images/`, and the plugin's
  icon, `.claude-plugin/icon.png`, are our own. All
  rights in them are reserved, and neither license covers them. They come
  with 4C² Centered to show where it is from, and you may keep them,
  unchanged, in your own copy and in a change you offer to us. Any other
  use needs permission, including with a changed version of 4C² Centered
  that you share.
- **The license texts.** The texts in `LICENSES/` belong to the Mozilla
  Foundation and to Creative Commons, and are reproduced unchanged.
