# How main is protected

Every copy of Centered takes its skills from the `main` branch of this
repository. What reaches `main` reaches every copy that keeps itself up
to date, so GitHub is set to guard it. This page says what guards it and
how a maintainer switches each part on.

## What runs on every change

Two workflows run on every pull request and on every push to `main`,
and a third on every pull request. None has any secrets. The first two
have read-only access. The third may also write a comment on a pull
request, and runs nothing from the change.

| Check | What it refuses | Where it lives |
|---|---|---|
| **Nothing from a personal copy** | Records that are not samples, the pages and folders only a personal copy has, and a person's own skills. It always runs the check as it stands on `main`. | [`personal-files.yml`](../.github/workflows/personal-files.yml), [`check_personal_files.py`](../scripts/check_personal_files.py) |
| **Skills and catalog** | A catalog that does not match the skills, a skill that is not a valid Agent Skill, a `SKILL.md` of 500 lines or more, a person called a "user", and Python with errors. | [`checks.yml`](../.github/workflows/checks.yml) |
| **Contributor agreement** | A pull request from someone who has not yet agreed to the [contributor agreement](contributor-agreement.md). A person agrees once, by ticking a line in the description of their first pull request. Each later one passes without a tick and gets a short comment reminding them that the agreement covers it too. It always runs as it stands on `main`. The pull request where they ticked the line, with GitHub's own record of who ticked it and when, is the record of agreement. | [`agreement.yml`](../.github/workflows/agreement.yml), [`check_agreement.py`](../scripts/check_agreement.py), [the template](../.github/pull_request_template.md) |

You can run the same things before you send a change:

```bash
python3 scripts/check_personal_files.py
```

```bash
uv run scripts/build_catalog.py --check
```

## Who must review

[`.github/CODEOWNERS`](../.github/CODEOWNERS) names who must review a
change. It lists the five skills that keep a copy private and in step,
the pages every copy reads first, the licences and terms, and the checks
themselves.

## The rules on main

[`.github/rulesets/protect-main.json`](../.github/rulesets/protect-main.json)
holds the rules:

- `main` cannot be deleted or force-pushed;
- a change arrives by pull request, with one approving review, from an
  owner where the owners list names one, given after the last push;
- both checks above must pass, on a branch that is up to date with `main`;
- owners of the organization may bypass the rules.

GitHub does not read that file by itself. A maintainer switches it on
once: **Settings**, **Rules**, **Rulesets**, **New ruleset**, **Import a
ruleset**, choose the file, and save. GitHub enforces rulesets on a
public repository, and on a private one only on a paid plan.

## Settings a maintainer checks by hand

These live in GitHub's settings and not in a file:

- **Actions, General, "Approval for running fork pull request
  workflows"**: require approval for first-time contributors.
- **Actions, General, "Workflow permissions"**: read repository contents
  only.
- **Code security**: secret scanning and push protection on.

Actions used in the workflows are pinned to an exact commit, and the
tools they install to an exact version.

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).

