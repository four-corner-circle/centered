# For the assistant

This repository is one person's own, and private. It holds their instance of
Centered in the hidden folder `.centered`: their records, their settings
and any skills of their own. Centered itself, with its skills and the
page that says how to work here, is not in this repository.

Find Centered before anything else, whatever the person opened with:

1. If the words handed over as this conversation began name Centered's
   folder, go by them. They say what this page says, and more.
2. If not, ask git where Centered is on this machine, from anywhere in
   this repository:

   ```bash
   git config --get centered.home
   ```

   Read `AGENTS.md` in the folder it names, and follow it.
3. If that prints nothing, or names a folder that is not there, Centered
   has not been used from this place yet, or has moved. Your app may
   carry it as a plugin: a Centered skill that your app loads for you is
   in `skills/` inside Centered's folder. Or the person keeps a clone of
   Centered's repository on this machine, and can say where it is. Read
   `AGENTS.md` in Centered's folder and follow it. If Centered cannot be
   found, say so in a sentence, name
   [centered.fourcornercircle.com](https://centered.fourcornercircle.com),
   which says how to get it, and keep nothing the person tells you until
   it is found.

Whatever else this repository holds, beside `.centered`, is the
person's own: leave it as it is unless they ask, or one of Centered's
skills keeps it there for them, as it does what they write.

<!-- Centered writes this page and keeps it current: a change made here is replaced. -->
