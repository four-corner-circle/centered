# Setting it up

This is done at the end of setup, as `centered-setup` describes, and again
the first time the instance is used on another platform that can do it. The
person is told first, and then the task is made in the same turn: some apps
ask them about it, and that question then comes right after the words that
explain it.

Set it up only when all of these hold:

- The platform has a way to run a prompt on a schedule with no person
  present.
- A run started that way can open this instance and commit to it.
- Centered is there in such a run. In a run on this computer, it is. In
  the cloud, it is when the plugin is in the account the person signs in
  to the app with, and not when it was only added on a computer: a
  conversation that is itself in the cloud, and had Centered as it
  began, shows that it is there. When you cannot tell, take it that it
  is not.
- `settings.md` does not have `checkup: off`, and its `checkup_on`
  list does not already name this platform.

Create one scheduled task:

| | |
|---|---|
| Name | `Centered checkup` |
| When | At the rhythm in `settings.md`, which is once a day unless the person chose another. At a quiet hour in their own time, such as between three and five in the morning, at a minute that is not on the hour. |
| Where | This instance. |
| Prompt | `Read AGENTS.md in this repository, or the Centered plugin's where this repository has none, then follow the system-checkup skill for a scheduled run.` |
| Notifying the person | Off, or only when the run has something to say, if the platform offers the choice. |

Where the platform starts each run fresh, as a session in the cloud
with nothing checked out, a run cannot tell which repository is the
instance or which branch to use. Give the task this prompt in place of the
one above:

`Work in the private repository OWNER/NAME on its main branch only, and write nowhere else. Read AGENTS.md there, or the Centered plugin's where that repository has none, then follow the system-checkup skill for a scheduled run. If Centered is not there, change nothing and say so.`

Fill in OWNER/NAME from the instance's own remote when you set the schedule
up, and never from anywhere else. An instance kept only on this machine
cannot be reached by a platform that starts fresh, so no such schedule
is set for it.

Leave everything else as the platform gives it. Then note it in
`settings.md` and commit that by itself:

```
checkup: daily
checkup_on: example-desktop-app
```

Change a line with `python3 ../centered-setup/scripts/setup_instance.py set checkup daily`, or by hand, leaving the rest of the page as it is.

```
instance: a checkup every day on example-desktop-app

Skill: system-checkup 0.38.0

<their full name>, assisted by <your name>
```

`checkup` is `daily`, `weekly`, `monthly` or `off`. `checkup_on` lists
the platforms that hold a scheduled task for this instance, by the names used
in `catalogs/native.json`. Where that file is not there yet, as at setup, give
the name that `native-skill-discovery` will: the one the platform goes by, in
lowercase with hyphens.

At setup, `home` and `hand-over` of `centered-setup` print the words. Anywhere
else, say this at the end of a reply, once, before you make the task:

> I'll look over your records by myself every night, so that it all stays in
> good order. If your app asks you about that, please click "Approve".

**Where they refuse it**, set nothing, and say only "That's fine, I'll do it
while we talk instead." Keep it as an offer that rests, as "An offer is the
exception" in `system-checkup` says, in
`records/personhood/questions/a-look-every-night.md`: while that page is there,
it is set up only on their yes.

Where any of this does not hold, write nothing and say nothing. A
checkup still happens about once a month, while they talk, unless
`checkup` is `off`. When Centered is what would be missing, and the
person asked for the checkup or is making the task themself, say in a
sentence what it takes: its plugin in their own account in that app,
where the app can keep one there.
