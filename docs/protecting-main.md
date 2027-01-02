# How main is protected

4C² Centered is worked on in the `main` branch of this repository, and
every release is made from it. What reaches `main` reaches everyone whose
app updates the plugin, with the next release, so GitHub is set to guard
it. This page says what guards it, how a release gets to everyone, and
how a maintainer switches each part on.

## What runs on every change

Two workflows run on every pull request that a person opens, and on
every push to `main`. Both have read-only access and no secrets.

| Check | What it refuses | Where it lives |
|---|---|---|
| **Nothing from a personal instance** | Records that are not samples, the pages and folders only a personal instance has, a person's own skills, and the commands an instance writes for its skills. It runs the check as it stands on `main`, unless the change is to this workflow itself: a person reads that one. | [`personal-files.yml`](../.github/workflows/personal-files.yml), [`check_personal_files.py`](../scripts/check_personal_files.py) |
| **Skills and catalog** | A catalog, or a plugin list of skills, that does not match the skills, a skill that is not a valid Agent Skill, a `SKILL.md` of 500 lines or more, a new major version of a skill that does not say what an instance already in use does about it, a file that is not plain text and not the 4C² logo, a `.gitattributes` that is missing or lets git change how lines end, a file so large, or so many files, that a plugin directory would hold the plugin back, a person called a "user", 4C², the method, the system or EF named wrongly, a name from before an instance was called one, a skill that has an assistant look in its platform's memory or in past chats, Python with errors, a plugin hook that does not do what it should, commands that do not call each skill in an instance by its name, an update that does not hand an instance what each version it missed asks of it, a setup that says other words than those that were settled on, writes before the person has agreed and answered, or sends anything before they have said yes, a setup that leaves its commit unmade or off the instance's main branch, a place that does not send what it saved to that branch or bring in what the others saved, a check on what arrives that holds back the wrong texts, a look through a pull request's files that misses a private detail or names a file with none, a check for personal files that passes one or names a file that is not, a scan for issues about the same thing that pairs the wrong ones or repeats what one says, a usage report that goes where the person did not say yes or holds more than its page shows, a page or a change to the site's builder that the site cannot be built with, plugin manifests that disagree, are not valid Agent Plugins, or link a directory listing to a page of the site that is not kept or to anywhere outside the site and this repository, and a plugin that Claude Code does not install with just the skills its marketplace names. | [`checks.yml`](../.github/workflows/checks.yml) |
| **The skills' tests can begin** | A skill's test that has nothing to begin with, because the made-up instance it names can no longer be made, and a made-up instance in good order that the checkup finds a fault in. | [`checks.yml`](../.github/workflows/checks.yml), [`check_test_prompts.py`](../scripts/check_test_prompts.py) |
| **The programs run on the oldest Python** | A program of a skill, or a hook of the plugin, that needs a newer Python than the oldest one the [README](../README.md#what-you-need) names: one that does not start there, or that fails one of the checks above that start it. A person's own computer may have that Python, and the machine that runs the other checks brings a much newer one. | [`checks.yml`](../.github/workflows/checks.yml) |

While a pull request is a draft, the catalog only has to build. Once it
is marked ready for review the catalog must match. That lets the version and the catalog be settled
last, so two pull requests do not collide on them.

You can run most of the same things before you send a change. The
workflow runs more, most of it with tools that it installs:
[`checks.yml`](../.github/workflows/checks.yml) has each command. Of
the ones below, `check_moves.py` needs PyYAML, `check_test_prompts.py`
and the last command need uv, and `check_usage.py` needs Node.js:

```bash
python3 scripts/check_personal_files.py
```

```bash
python3 scripts/check_files.py
```

```bash
python3 scripts/check_words.py
```

```bash
python3 scripts/check_hooks.py
```

```bash
python3 scripts/check_commands.py
```

```bash
python3 scripts/check_moves.py
```

```bash
python3 scripts/check_interview.py
```

```bash
python3 scripts/check_main_branch.py
```

```bash
python3 scripts/check_arriving.py
```

```bash
python3 scripts/check_related.py
```

```bash
python3 scripts/check_usage.py
```

```bash
python3 scripts/check_plugin.py
```

```bash
python3 scripts/check_test_prompts.py
```

```bash
uv run scripts/build_catalog.py --check
```

## What runs on everything that arrives

A third workflow, [`arriving.yml`](../.github/workflows/arriving.yml),
runs on every new or edited issue, comment on an issue or in a pull
request's conversation, and pull request description. It labels a new
issue or pull request and holds back any text that looks
like it has a phone number, an email address or a street address in it,
until a person has read it. It does not start on a review of a pull
request or on a review's comments on lines, and it passes by what a
program's account posts or changes. [`docs/issues.md`](issues.md#arriving-here)
says what a maintainer does next. It can write to issues and pull
requests and to nothing else, has no secrets, runs as it stands on
`main`, and never runs what arrived.

A fourth, [`submitted.yml`](../.github/workflows/submitted.yml), runs
on every new issue. When the issue offers a skill, a change to one, or
a set of skills from someone's instance, it puts the files on a branch
`submitted/issue-N` and opens a draft pull request. But for the one that
[moves a release](#when-a-release-is-published), it is the only workflow
that puts anything on the repository's branches, and it writes only that
one, only under `skills/NAME/`, and only plain-text files. It runs as it stands on `main`, has no
secrets, and never runs what arrived. To open the pull request itself
it needs "Allow GitHub Actions to create and approve pull requests"
switched on in the repository's Actions settings. Without it, the branch
is still made, and a comment on the issue gives the link that opens
one.

Two more tidy up after them. [`personal-files-label.yml`](../.github/workflows/personal-files-label.yml)
labels a pull request `holds personal files` while it, or any one of its
commits, carries anything from a personal instance. That includes one
from a fork, which cannot label itself. When a later commit took the
file out again, the check above passes, the label stays on, and a
maintainer decides. It also labels one `may hold private details` when
something in its files looks like an email address, a phone or account
number or a street address.
[`docs/issues.md`](issues.md#every-issue-and-pull-request) says what a
maintainer does about either.
[`check_private_details.py`](../scripts/check_private_details.py)
does that looking. It refuses nothing, because an invented example can
look real. Nothing of the change is put in a folder or run: the checks
from `main` have git fetch it, and read it from there. Once a day,
[`submitted-closed.yml`](../.github/workflows/submitted-closed.yml)
deletes each `submitted/issue-N` branch whose pull request has been
closed, merged or not, for a day or more, and touches no other branch.
The wait leaves room to close one and open it again to start its
checks.

One more, [`pages.yml`](../.github/workflows/pages.yml), builds the
GitHub Pages site from `docs/`, whose `index.md` is the front page, and
`LICENSE.md` on every push to `main`, with [`build_pages.py`](../scripts/build_pages.py). It
reads this repository's own pages and, while it builds, fetches the
site's three typefaces from Google Fonts, so that a reader's browser
asks no one else for them. It can write only to Pages. It
does nothing while the repository is private. The plugin for Obsidian
builds its own site with the same script, as it is on `main` here, so a
change to the script changes that site's look as well. **Skills and
catalog** builds both kinds of site before a change is merged, and
publishes neither.

Another, [`related.yml`](../.github/workflows/related.yml), looks once
a day, and each time an issue arrives, for issues that seem to be about
the same thing, and has each name the other in a comment.
[`docs/issues.md`](issues.md#issues-about-the-same-thing) says how it
tells and what a maintainer does next. It can write to issues and to
nothing else, and all it writes is that comment. It has no secrets,
runs as it stands on `main`, and never runs what an issue says.

A last one, [`still-starting.yml`](../.github/workflows/still-starting.yml),
makes sure once a day that `arriving.yml` and `personal-files-label.yml`
still run. It looks at each one's latest run on every event it has run
on lately, and fails, saying why, when either is switched off, when one
of those runs did not start or did not finish, or when either has not
run on the newest pull request a person opened. It reads only the lists
of workflows, runs and pull requests.

## When a release is published

One more workflow, [`release.yml`](../.github/workflows/release.yml),
keeps a branch named `release`. It holds the release that people's apps
are to have, and nothing that is still being worked on. When a release is
published, the workflow sets the branch to that release's tag. A
pre-release moves nothing until it is made a release.

**People's apps take the plugin from that branch,** and not from `main`:
the plugin's entry in
[`.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json)
says so. An app that has updates turned on then brings that version. The
notes on the release's page say what changed.

The workflow refuses a tag that does not have the form of `v1.0.0`, and
one whose commit is not part of `main`. It can write to the repository
and to nothing else, has no secrets, and never runs what the tag holds.
On top of the tag's commit it puts one of its own, which changes where
the entry says that the plugin is. Without that, an app would list every
skill there is, and not only the core and method skills.

- **A fix that cannot wait** goes out as a small release of its own.
- **Where a version does harm, everyone can be set back** to the release
  before: under **Actions**, choose **Release** and then **Run
  workflow**, and give the tag of that release. This takes back nothing
  that the newer version did in people's records, or brought into a copy
  of a skill that somebody changed for themself. So a release with the
  harm taken out follows as soon as it can.
- **Should GitHub not let the workflow move the branch,** a maintainer
  runs the same lines on their own computer.

The rules on `main` do not cover this branch. But for that, nobody pushes
to it by hand, and nobody deletes it: without it, no app that goes by that
entry can install the plugin.

Some things still reach people from `main`, with no release:

- **The marketplace file itself,** and with it the list of core and
  method skills. So a change that adds a skill of those kinds, or takes
  one away, is merged right before its release.
- **The website.** A page there can be ahead of the release that people
  have.
- **All of 4C² Centered, in an app that does not go by that entry** and
  takes the plugin straight from this repository.

## The contributor agreement

No check asks for it, so whoever merges looks. The
[agreement](contributor-agreement.md) is about what somebody offers for
4C² Centered: a change, a skill, or words of theirs for one of its pages
or skills. Nothing of theirs is merged before they have said yes to it.

- **What comes from an instance.** The person is asked there, before the
  first such thing is sent, and their answer is the line `contributing`
  in their `settings.md`, as the `outbox` skill describes. No offer goes
  through the outbox until it says `on`, so the pull request that a
  workflow makes of one has no box.
- **A pull request opened by hand.** The person ticks the box in its
  [template](../.github/pull_request_template.md), which has the date of
  the agreement beside it. When the agreement gets a new date, the box
  gets it too. A maintainer's own pull request does not need it.
- **Anything else.** A maintainer asks in a comment and waits for the
  yes. That goes for a pull request that came without the box, for exact
  words that somebody suggests in an issue or a comment, and for
  anything offered in the repository of 4C² Centered for Obsidian.

A question, a comment, and the report of a fault or an idea are not
under the agreement. Nor is a usage report, which goes by the line
`telemetry`.

## Who must review

[`.github/CODEOWNERS`](../.github/CODEOWNERS) names who must review a
change once there is more than one maintainer; until then it names who
is asked to look. It lists the five skills that keep an instance private and
in step, the plugin's manifests and hooks, the pages an assistant reads
first, the licences, the terms, the contributor agreement and the
privacy policy, the 4C² logo, and the checks themselves.

A change to one of the five skills, or to a hook, carries a short list
on its pull request:

- what it changes for a person;
- what was tried, and how that came out;
- how to take it back.

Whoever merges the change reads the list first. It stays there, for
anybody to see.

## The rules on main

[`.github/rulesets/protect-main.json`](../.github/rulesets/protect-main.json)
holds the rules:

- `main` cannot be deleted or force-pushed;
- a change arrives by pull request, and every conversation on it is
  resolved. While one person looks after 4C² Centered, no approving
  review is required: GitHub never lets the author of a pull request
  approve it, and that person opens most of them, so their merge is the
  review. When a second maintainer joins, set the required approvals
  back to one and require review from the owners list, so that every
  change is read by someone other than its author;
- a pull request is merged with a merge commit, never squashed or
  rebased, so every commit keeps its own message and names line;
- the first two checks above must pass, on a branch that is up to date
  with `main`. The other two are not required by these rules. The third
  bears on 4C² Centered's own tests and on nothing a person uses, so a
  red one there does not hold a change back by itself. The fourth bears
  on what runs on a person's own computer, so a red one there is put
  right before the change is merged, though no rule asks for it;
- owners of the organization may bypass the rules.

GitHub does not read that file by itself. A maintainer switches it on
once: **Settings**, **Rules**, **Rulesets**, **New ruleset**, **Import a
ruleset**, choose the file, and save. GitHub enforces rulesets on a
public repository, and on a private one only on a paid plan.

## The Actions policies

GitHub blocks `pull_request_target` on a public repository unless an
Actions policy allows it, so without one neither `arriving.yml` nor
`personal-files-label.yml` starts on a pull request. Each has a policy
of its own, which allows only the events that workflow starts on:

- [`arriving.json`](../.github/actions-policies/arriving.json): new and
  edited issues, comments and pull requests (`issues`, `issue_comment`
  and `pull_request_target`);
- [`personal-files-label.json`](../.github/actions-policies/personal-files-label.json):
  pull requests (`pull_request_target`).

A policy that names a workflow lets it start on the events it lists and
nothing else, so one that allowed only `pull_request_target` for
`arriving.yml` would stop it reading new issues and comments. When a workflow starts on something
new, allow that in its file and in the policy GitHub holds.

GitHub does not read these files by itself either. A maintainer imports
each once: **Settings**, **Policies** under **Actions**, import the
file, review it, and create the policy. Once a day,
`still-starting.yml` says if either has stopped starting.

## Settings a maintainer checks by hand

These live in GitHub's settings and not in a file:

- **Actions, General, "Approval for running fork pull request
  workflows"**: require approval for first-time contributors.
- **Actions, General, "Workflow permissions"**: read repository contents
  only, and "Allow GitHub Actions to create and approve pull requests"
  on, where `submitted.yml` is to open its pull requests itself.
- **Code security**: secret scanning and push protection on.

Two more do not guard `main`, and the pages for people rely on them:
"Private vulnerability reporting", which
[`SECURITY.md`](../SECURITY.md) sends reports through, with the short
form in [`VULNERABILITY_REPORT.yml`](../.github/VULNERABILITY_REPORT.yml),
and Discussions, where [`SUPPORT.md`](../SUPPORT.md) and
[`CONTRIBUTING.md`](../CONTRIBUTING.md) send questions. Both have to be
on.

Actions used in the workflows are pinned to an exact commit, and the
tools they install to an exact version.

### When somebody last looked

On 2 January 2027 these were on:

- the rules on `main`, and with them the first two checks;
- private vulnerability reporting;
- secret scanning and push protection;
- the updates GitHub offers when something the workflows use has a
  security fault.

Somebody looks again before each release, and changes the date here.
What only an owner of the organization can see, such as how its members
sign in and which apps have access, an owner looks at then as well.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
