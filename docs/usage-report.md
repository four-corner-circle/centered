# What a usage report looks like

When you set up your instance, Centered asks whether a short summary may go
back to the people who make it. The answer is "off" unless you say
otherwise, and you can change it whenever you like by saying so.

This page shows exactly the kind of report that would be made if you say
yes, so that you can decide. The one below is invented.

```json
{
  "report_version": "2",
  "state": "ready",
  "period": {
    "from": "2026-11",
    "to": "2026-12"
  },
  "installed": [
    {"name": "everyday-capture", "type": "core", "version": "0.4.1"},
    {"name": "first-circle", "type": "method", "version": "0.3.1"},
    {"name": "people", "type": "core", "version": "0.2.0"},
    {"name": "plain-text-records", "type": "core", "version": "0.11.0"},
    {"name": "system-checkup", "type": "core", "version": "0.6.0"},
    {"name": "tasks", "type": "interest", "version": "0.2.6"}
  ],
  "used": [
    {"name": "everyday-capture", "version": "0.4.1", "commits": 14},
    {"name": "people", "version": "0.2.0", "commits": 9},
    {"name": "tasks", "version": "0.2.6", "commits": 21}
  ],
  "user_skills": {
    "installed": 1,
    "commits": 3
  },
  "faults": [
    {"skill": "people", "kind": "guessed detail", "count": 1},
    {"skill": "user skill", "kind": "wrong fields", "count": 2}
  ],
  "native": {
    "appeared": [
      {"name": "reminders", "kind": "skill"}
    ],
    "gone": [],
    "changed": [
      {"name": "web_search", "kind": "tool"}
    ]
  },
  "changed_for_themselves": {
    "overridden": [],
    "enhanced": ["everyday-capture"]
  },
  "notes": [
    "tasks: nowhere to put a task that repeats"
  ]
}
```

## What each part says

| Part | In plain words |
|---|---|
| `period` | The first and last month it covers. Never a day or a time. |
| `installed` | The skills that come with Centered that your instance uses, with their versions. |
| `used` | How many times each of those skills shaped a change to your instance. A number, and nothing about what the change was. |
| `user_skills` | How many skills of your own you have, and how many changes they shaped. Two numbers. Never their names or what they do. |
| `faults` | What the routine checkup had to put right: which skill, and what kind of slip. A fault in a skill of your own is listed only as "user skill". It also counts the changes that do not say which skill shaped them, as "no skill line": a number and nothing else. |
| `native` | Skills, tools, connectors and plug-ins that came with your assistant's app, never ones you added, that appeared, went or changed, by name. The name of the assistant or app you use is left out. |
| `changed_for_themselves` | Which of Centered's skills you have changed or added to for yourself. The names of Centered's skills only. |
| `notes` | At most three short sentences from your assistant, each about a skill. Never about you. |

## What is never in one

- Anything from your records.
- Your name, anyone else's name, or any of your own words.
- What any change to your instance said.
- The name or contents of a skill of your own.
- The name of the assistant or app you use, or anything you connected to
  it.
- A file path, a day or a time.
- Anything that says whose instance it is. Reports cannot be tied to you or
  to each other, and that is on purpose.

## Where it goes

Nowhere yet. Centered is in pre-release, and there is no place to send a
report so far. If you say yes, a report is made about once a month and
kept in your instance, in `reports/improvement/`, where you can read it. When
there is a place to send them, each one sent stays in your instance as your
record of exactly what went.

To see what yours would hold right now, ask your assistant: "show me what
a usage report would say."

---

© 2026 Four-Corner Circle. This page is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
