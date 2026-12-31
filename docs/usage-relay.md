# The program that takes usage reports in

If you say yes to [usage reports](usage-report.md), each one goes to
`https://fourcornercircle.com/usage-report`. This page shows the whole
program that answers there, so that anyone can check what it does.

- **It takes in a report and nothing else.** What is sent has to have
  exactly the shape of a report: names shaped like a skill's, versions,
  a month and numbers. A sentence or an address as it is written, or one
  part more than there should be, and it is refused. It cannot tell
  whose skill a name is: that is seen to before and after, as below.
- **It keeps nothing about who sent it.** Not from where, and not at
  what time. Only the day a report came can be told, from the day by
  which it will be gone.
- **It hands what is waiting to nobody but us.** The reports go to a job in a
  private repository of ours, and GitHub vouches for that job each time.
  There is no key that could be lost.
- **They do not stay.** The job has each report deleted once it is added to
  the totals of its month. One that no job asked for is gone within 30 days.

What makes the names in a report the names of 4C² Centered's skills, and never
anyone's own, comes before this: your assistant makes it with
[`usage_report.py`](../skills/improvement-reports/scripts/usage_report.py),
which knows only the skills 4C² Centered publishes. The job adds the reports
up with [`usage_totals.py`](../scripts/usage_totals.py), which drops any name
that is not one of them.

The program runs beside our website, on
[Cloudflare Pages](https://developers.cloudflare.com/pages/functions/),
and the reports wait in a store there.
When it changes, this page changes too.

```js
// This Source Code Form is subject to the terms of the Mozilla Public
// License, v. 2.0. If a copy of the MPL was not distributed with this
// file, You can obtain one at https://mozilla.org/MPL/2.0/.
//
// Copyright (c) 2026 Four-Corner Circle
// SPDX-License-Identifier: MPL-2.0
//
// Takes in the usage reports that instances of Centered send for people who
// said yes to them. PAGE says what a report holds and what becomes of it.
//
//   POST    an instance sends a report. It is kept only if it has exactly the
//           published shape: names of skills, versions, months and numbers.
//   GET     hands the waiting reports to a job of our own on GitHub, which
//           adds them to the totals of their month. Anyone else is sent to PAGE.
//   DELETE  the same job names the reports it has added, and they are gone.
//
// Who sent a report, from where, and at what time is neither looked at nor
// kept. A report that no job asks for is gone within 30 days all the same.

const PAGE = "https://centered.fourcornercircle.com/docs/usage-report.html"
const LONGEST = 32 * 1024 // characters in one report
const DAY = 24 * 60 * 60 // seconds

// Who may read the reports: a job in a private repository of ours. GitHub signs a token that says so.
const GITHUB = "https://token.actions.githubusercontent.com"
const OUR_JOB = {
  iss: GITHUB,
  aud: "https://fourcornercircle.com/usage-report",
  repository_owner_id: "366112120", // 4C²
  repository_visibility: "private",
  ref: "refs/heads/main",
}

const like = (pattern) => (value) => typeof value === "string" && pattern.test(value)
const oneOf = (words) => (value) => words.includes(value)
const number = (value) => Number.isInteger(value) && value >= 0 && value < 1_000_000
const month = like(/^20\d\d-(0[1-9]|1[0-2])$/)
const version = like(/^\d{1,4}\.\d{1,4}\.\d{1,4}$/)
const name = like(/^(?=.{1,64}$)[a-z0-9]+(-[a-z0-9]+)*$/)
const type = oneOf(["core", "method", "interest", "shared"])
const skill = (value) => name(value) || value === "user skill" || value === "not known"
const kind = oneOf([
  "bad state",
  "broken link",
  "guessed detail",
  "no name",
  "no skill line",
  "recorded twice",
  "stored count",
  "uncommitted",
  "unmarked sensitive",
  "unreadable",
  "word in the wrong place",
  "wrong fields",
])
const REPORT = {
  report_version: oneOf(["3"]),
  month,
  installed: [{ name, type, version }],
  used: [{ name, version, commits: number }],
  user_skills: { installed: number, commits: number },
  faults: [{ skill, kind, count: number }],
  changed_for_themselves: { overridden: [name], enhanced: [name] },
}

/** Whether a value has exactly this shape: every part of it, and nothing more. */
function fits(value, shape) {
  if (typeof shape === "function") return shape(value)
  if (Array.isArray(value) !== Array.isArray(shape)) return false
  if (Array.isArray(shape)) return value.every((each) => fits(each, shape[0]))
  if (value === null || typeof value !== "object") return false
  const parts = Object.keys(shape)
  return (
    Object.keys(value).length === parts.length &&
    parts.every((part) => Object.hasOwn(value, part) && fits(value[part], shape[part]))
  )
}

/** What was sent, or undefined where it is too long, or not JSON. */
async function read(request) {
  if (request.headers.get("content-type") !== "application/json") return undefined
  if (Number(request.headers.get("content-length")) > LONGEST) return undefined
  const text = await request.text()
  try {
    return text.length > LONGEST ? undefined : JSON.parse(text)
  } catch {
    return undefined
  }
}

/** Whether GitHub vouches that this comes from our own job, and for this address. */
async function isOurJob(request) {
  const signed = { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }
  const bytes = (part) =>
    Uint8Array.from(atob(part.replaceAll("-", "+").replaceAll("_", "/")), (each) =>
      each.charCodeAt(0),
    )
  const says = (part) => JSON.parse(new TextDecoder().decode(bytes(part)))
  try {
    const [head, body, signature] = request.headers.get("authorization").split(" ")[1].split(".")
    const { keys } = await (await fetch(`${GITHUB}/.well-known/jwks`)).json()
    const jwk = keys.find((each) => each.kid === says(head).kid)
    const key = await crypto.subtle.importKey("jwk", jwk, signed, false, ["verify"])
    const whole = new TextEncoder().encode(`${head}.${body}`)
    if (!(await crypto.subtle.verify(signed, key, bytes(signature), whole))) return false
    const claims = says(body)
    const ours = Object.keys(OUR_JOB).every((claim) => claims[claim] === OUR_JOB[claim])
    return ours && claims.exp > Date.now() / 1000
  } catch {
    return false
  }
}

const say = (status, words) =>
  new Response(`${words}\n`, { status, headers: { "content-type": "text/plain; charset=utf-8" } })

export async function onRequestPost({ request, env }) {
  const report = await read(request)
  if (!fits(report, REPORT)) return say(400, `Not kept: it is not a usage report. See ${PAGE}`)
  // Every report of a day goes on the same day, so that this says nothing about when one came.
  const expiration = (Math.floor(Date.now() / 1000 / DAY) + 30) * DAY
  await env.USAGE_REPORTS.put(crypto.randomUUID(), JSON.stringify(report), { expiration })
  return say(202, "Thank you. The report is here.")
}

export async function onRequestGet({ request, env }) {
  if (!(await isOurJob(request))) return Response.redirect(PAGE, 302)
  const { keys } = await env.USAGE_REPORTS.list({ limit: 900 })
  const waiting = {}
  for (let at = 0; at < keys.length; at += 100) {
    const some = keys.slice(at, at + 100).map((key) => key.name)
    for (const [id, report] of await env.USAGE_REPORTS.get(some, "json")) {
      if (report) waiting[id] = report
    }
  }
  return Response.json(waiting)
}

export async function onRequestDelete({ request, env }) {
  if (!(await isOurJob(request))) return say(403, "Only our own job may do this.")
  const added = await request.json()
  await Promise.all(added.map((id) => env.USAGE_REPORTS.delete(id)))
  return say(200, `${added.length} added up, and gone.`)
}

export const onRequest = () => Response.redirect(PAGE, 302)
```

---

The program above is under the Mozilla Public License 2.0, as its first
lines say. The rest of this page is © 2026 4C² and licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/); no
commercial use without permission. See [`LICENSE.md`](../LICENSE.md).
