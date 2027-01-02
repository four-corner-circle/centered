# What a usage report looks like

About a month after you set up your instance, 4C² Centered asks whether a
short summary may go back to the people who make it. Nothing goes unless
you say yes, and you can change your answer whenever you like by saying
so.

This page shows exactly the kind of report that would be sent if you say
yes, so that you can decide. The one below is invented.

```json
{
  "report_version": "3",
  "month": "2026-12",
  "installed": [
    {"name": "everyday-capture", "type": "core", "version": "0.6.2"},
    {"name": "first-circle", "type": "method", "version": "0.4.1"},
    {"name": "people", "type": "core", "version": "1.6.1"},
    {"name": "plain-text-records", "type": "core", "version": "2.5.3"},
    {"name": "system-checkup", "type": "core", "version": "0.32.2"},
    {"name": "tasks", "type": "interest", "version": "0.4.1"}
  ],
  "used": [
    {"name": "everyday-capture", "version": "0.6.1", "commits": 14},
    {"name": "people", "version": "1.6.1", "commits": 9},
    {"name": "tasks", "version": "0.4.1", "commits": 21}
  ],
  "user_skills": {
    "installed": 1,
    "commits": 3
  },
  "faults": [
    {"skill": "people", "kind": "guessed detail", "count": 1},
    {"skill": "user skill", "kind": "wrong fields", "count": 2}
  ],
  "changed_for_themselves": {
    "overridden": [],
    "enhanced": ["everyday-capture"]
  }
}
```

## What each part says

| Part | In plain words |
|---|---|
| `report_version` | Which shape of report this is, for the program that adds them up. |
| `month` | The month it is about. Never a day or a time. |
| `installed` | The skills that come with 4C² Centered that your instance uses, with their versions. |
| `used` | How many times each of those skills shaped a change to your instance. A number, and nothing about what the change was. |
| `user_skills` | How many skills of your own you have, and how many changes they shaped. Two numbers. Never their names or what they do. |
| `faults` | What the routine checkup had to put right: which skill, and what kind of slip. A fault in a skill of your own is listed only as "user skill". It also counts the changes that do not say which skill shaped them: the skill is then "not known" and the kind "no skill line", with a number and nothing else. |
| `changed_for_themselves` | Which of 4C² Centered's skills you have changed or added to for yourself. The names of 4C² Centered's skills only. |

## What is never in one

- Anything from your records.
- Your name, anyone else's name, or any of your own words.
- What any change to your instance said.
- The name or contents of a skill of your own.
- The name of the assistant you use or of its app, what it can do, or
  anything you connected to it. The list of skills does say what you
  keep track of, such as `groceries` or `health`, and names a tool that
  has a skill of its own, such as `obsidian`.
- A file path, a day or a time.
- Anything that says whose instance it is, or that marks two reports as
  coming from the same one. That is on purpose. Each report lists the
  skills its instance has, so two from one instance can look alike.

## What becomes of it

1. **It goes once a month.** When a month has ended, your assistant makes
   a report about it and sends it. It counts only from the day you said
   yes, and there is none for a month in which nothing happened.
2. **You keep a copy.** Each stays in your instance, in
   `reports/improvement/`, as your record of exactly what went. `state` in
   it says whether it has gone, and is not sent.
3. **It goes to our own website,** fourcornercircle.com, with no account
   and no name on it. A small program there takes it in, and
   [you can read all of that program](usage-relay.md). It refuses anything
   that does not have the shape shown above.
4. **It is added up, then deleted.** Usually within a day, its numbers
   are added to the totals of that month, and the report itself is gone.
   One that could not be added up is gone within 30 days all the same. Only
   the totals are kept: how many instances have a skill, how often it was
   used, and where it fell short. We may show a total in public, but never
   one that comes from fewer than ten instances.

Our website is served for us by Cloudflare, which keeps each report for
us while it waits, and sees the internet address it comes from, as it
does with any visit to a website. We do not look at that address, and
keep nothing about it.

Some apps let an assistant reach only certain places. There, a report
stays in your instance, and goes when you next use 4C² Centered
somewhere that lets it out, in the three months after the month it is
about. After that it is not sent.

To see what yours would hold right now, ask your assistant: "show me what
a usage report would say." To hold one back, or to stop, say so.

---

© 2026 4C². This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
