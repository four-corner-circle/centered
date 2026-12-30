---
name: quartz
description: "Connects the pieces a person publishes to Quartz, the tool that makes their site, whose settings, quartz.config.yaml, are in the repository with those pieces: the two settings that keep everything else off the site, how a piece reaches it and comes back, and how its page is found. Use whenever they mention Quartz or a site made with it, ask to put a piece on that site or take it down, want a site for their writing and name Quartz, or ask why a piece is not there yet. How the site is set up, where it is hosted and how it looks are left to the people who make Quartz."
license: CC-BY-NC-SA-4.0 for instructions, MPL-2.0 for scripts. See LICENSE.md in four-corner-circle/centered.
metadata:
  version: "0.1.3"
  centered-type: shared
  centered-enhances: writing-publishing
---

# Quartz

Quartz makes a site from a folder of plain text files. Here that folder is
a repository of its own, where `writing-repository` keeps the pieces that
are to go out, and the site holds only the ones they have published. It
is never the repository their records are in. Read `writing-publishing`
first: a yes for each piece, the one look, and the line `publish: true`
all stand.

It begins when they say that they use Quartz, or want to, or when the
repository has its settings in it, `quartz.config.yaml`, and never before.
What they write in makes no difference to it.

## The two settings

Left to itself, Quartz puts every page and every picture in the folder on
the site. Two settings of its own, in the site's `quartz.config.yaml`, keep
off it whatever they have not published:

```yaml
configuration:
  publishAssets: referenced
plugins:
  - source: "@quartz-community/explicit-publish"
    enabled: true
```

- **See that both are on** before a piece goes out, and again before you
  save a change to that file.
- **A new site** has them from the start. Its file begins with
  `extends: default`, so that the rest stays as Quartz has it, but for one
  thing: Quartz counts who visits, so it gets `analytics: null` as well,
  unless they ask for that. Its address goes in as `baseUrl` once there is
  one.
- **A site that is up without them** shows everything there already, which
  may be meant. Before you change anything, say so, name what is on it that
  they never said yes to, and ask once: should everything be on the site, or
  only what they say? Turning them on takes every page without the line off
  it, so the pages that are to stay get the line in the same change. When
  everything is meant to be there, note that on the folder's `about.md`.

## The site itself

Set one up only when they ask for one, as Quartz's own pages say, and add
nothing of your own. Four things to keep to:

- **Their folders stay as they are.** The repository holds the writing
  they keep there, and no copy of Quartz. Quartz's page on its GitHub
  Action makes a site from one like that.
- **Their repository stays private.** GitHub makes a site from a private
  repository only on a paid plan. Without one, use another of the places on
  Quartz's page about hosting, and let the action hand it the finished pages
  and nothing else. A place that is connected to the repository itself can
  read every draft in it: say so, if they would rather have that. Never
  suggest making the repository public instead.
- **Never run `npx quartz sync` where their writing is.** It saves
  everything in the folder and pushes over what is there. Save as
  `writing-repository` says, the site's own files too.
- **The front page is `index.md`**, and it needs the line as well. Without
  it the site's address opens on nothing.

## A piece goes out, and comes back

Putting the line on its file and saving it is all there is to do, and
taking the line off brings it back. The site makes itself again each time,
which takes a few minutes. Then look at the page, when you can reach it,
and note its address as `page`, as `writing-publishing` says.

The lines of a poem break on the site where they break in its file. Only
spaces at the start of a line are lost: say so once, the first time a piece
that has them goes out.

When it is not there: is the line on its file, was the file sent, and did
the site's last build end well? Quartz's page on troubleshooting says what
the words of a build mean.

## What it leaves out

How the site looks, its name and address, comments, and who visits it.
Those are theirs, and on Quartz's own pages.

## From its makers

| What | Where | Read at |
|---|---|---|
| Quartz's own pages: setting up a site, hosting it, its settings | https://quartz.jzhao.xyz | |
| Quartz itself, with the same pages in its `docs` folder | https://github.com/jackyzha0/quartz | 5.6.0 |
