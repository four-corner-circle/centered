# An instance set up before this was asked

An instance set up before acceptance was part of setup has no note of it:
`look` prints `"accepted": false`, and `skill-updates` prints
`not_accepted`. Once, at a quiet moment when the person is here, say the
short version of the terms, as `assets/interview.json` holds it under
`terms`, `say`. Say that this is new since they set up, and ask whether
they accept.

- **"I agree", or a yes that is plainly about this:** run `setup_instance.py accept` and commit (`instance: note that the
  terms were accepted`). Say nothing more.
- **No:** say that you will keep nothing new, and stop writing records.
  Their instance is theirs and stays as it is. Do not ask again unless they
  bring it up.
- **No answer:** carry on as before, and ask once more in a later
  conversation, and then not again.

A scheduled run never asks and never accepts.

Someone who said no, or gave no answer, here or when the terms changed,
may come to agree. Run `setup_instance.py accept --again`. Where their
preference beside `plain-text-records` has the line that has you keep
nothing new, take it out. Commit that with the same message as above. The
checkup and the usage reports start again only when they ask for them.
Someone may come to say no as well: do what step 4 of
[the page on the changed terms](moves/0.47.0.md) says for a no.
