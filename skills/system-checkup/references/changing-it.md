# Changing it

- **"Check once a week instead."** Change the scheduled task, set
  `checkup` to match, commit (`instance: a checkup every week`), and confirm
  in a few words.
- **"Stop checking by yourself."** Remove the scheduled task, set
  `checkup` to `off`, take this platform out of `checkup_on`, commit, and
  confirm in a few words. Do not ask why. It is not set up again unless
  they ask, and the look about once a month, while they talk, stops too.
- **"Leave my dream diary alone when you check."** What they want left
  out, done another way or done as well is a line in the checkup's
  preference, `system-checkup-user-pref`, in their words, as
  [standing instructions](../../centered-setup/references/standing-instructions.md)
  says. Follow it from then on, and confirm in a few words. The one thing
  never left out is the look at whether the instance is still safe.
- **"Check things every day"**, where the platform cannot: say in a
  sentence that this app has no way to run things by itself, and that
  you look things over while they talk anyway. Where `checkup` is `off`,
  empty that line first, so that you do.

A scheduled task can be changed only from the platform that holds it.
One held elsewhere stays in `checkup_on` until a conversation there, and
keeps its own pace until then. Where they ended the checkup, its next run
finds `checkup: off` and looks at nothing. It takes its own scheduled
task away where the platform lets a run do that, takes the platform out
of `checkup_on`, commits (`instance: no checkup by itself any more`),
sends that on and ends.
