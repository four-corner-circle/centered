# For the assistant

This repository is one person's own, and private. It holds their instance of
Centered in the hidden folder `.centered`: their records, their settings
and any skills of their own. Centered itself, with its skills and the
page that says how to work here, is not in this repository.

Find Centered before anything else, whatever the person opened with:

1. If you have been given words in this conversation that name this
   repository's `.centered` folder, go by them. They say what this page
   says, and more.
2. If not, as when this repository was brought in after the conversation
   began, find Centered's folder. Ask git where it is on this machine,
   from anywhere in this repository:

   ```bash
   git config --get centered.home
   ```

   If that prints nothing, or names a folder that is not there, Centered
   has not been used from this place yet, or has moved. Your app may
   carry it as a plugin: a Centered skill that your app loads for you is
   in `skills/` inside Centered's folder.
3. Run this at the top of this repository, with Centered's folder in
   place of `CENTERED`, and go by what it prints. If it does not run,
   read `AGENTS.md` in Centered's folder and follow it.

   ```bash
   python3 "CENTERED/hooks/session_start.py" --here
   ```

4. If Centered cannot be found, keep nothing the person tells you until
   it is, and say so:

   > Centered isn't here, so I can't keep anything you tell me yet. If
   > you have it on another device, it may be on that one only. Shall I
   > tell you how to add it here?

   On their yes, say how this app adds a plugin from
   `four-corner-circle/centered` on GitHub, by the app's own help: to
   the account they sign in with, where the app can keep a plugin there,
   or else on this device. Then they start a new conversation here.
   Until then nothing is kept, even when they ask you to remember
   something: say so in a sentence. An app that takes no plugins cannot
   have Centered yet: say that in place of the question.
   [centered.fourcornercircle.com](https://centered.fourcornercircle.com)
   says more. Never go on with a copy you fetched yourself.

Whatever else this repository holds, beside `.centered`, is the
person's own: leave it as it is unless they ask, or one of Centered's
skills keeps it there for them, as it does what they write.

<!-- Centered writes this page and keeps it current: a change made here is replaced. -->
