# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2026 Four-Corner Circle
# SPDX-License-Identifier: MPL-2.0
#
# /// script
# requires-python = ">=3.9"
# dependencies = ["markdown-it-py==4.4.0", "mdit-py-plugins==0.8.0"]
# ///
"""Build the GitHub Pages site for Centered from its Markdown pages.

    uv run scripts/build_pages.py [--out _site] [--fonts]
    uv run scripts/build_pages.py --source ../another --repo ADDRESS --name NAME --description SENTENCE

The site is the pages in docs/ and LICENSE.md, each turned into one HTML
page with the same plain look, light or dark as the reader's device
prefers. docs/index.md is the front page, for the people who use what
the repository holds. README.md is for whoever looks at the repository
itself and stays on GitHub, except that it is the front page where there
is no docs/index.md. Nothing is kept in the
repository for it but the Markdown, the logo and this script: the HTML
is built each time and never committed.

The 4C² logo in docs/images/ is copied into the site. Its mark stands in
the name at the top of every page, between 4C² and the rest, black on a
light page and white on a dark one, and its icons are the site's own. A page shows no HTML written into it: a <picture>
block, such as the logo at the top of a README.md, is left out, since the
header carries the logo, and any other HTML is shown as text.

A link to another of those pages goes to its HTML page. A link to any
other file or folder in the repository goes to it on GitHub, so the
skills, the sample records and the pages an assistant reads are always
seen as they are kept.

--fonts fetches the three typefaces once, at build time, and serves them
from the site, so a reader's browser asks no one else for them. Without
it, or if fetching fails, the page uses the reader's own system fonts.

--source builds the site of another repository with the same look, as
the plugin for Obsidian builds its own, from that repository's front
page, its LICENSE.md and the pages in its docs/ where it has them. --repo, --name and --description say whose site it is, and
have to be given with it. Each --nav NAME=TARGET adds an entry to its
menu: a page of the site, or a full address. The logo is still the one
kept here, and Centered's own menu is left out. A page with no title of
its own is headed by the site's name.

Exit codes: 0 built, 2 a page could not be read or an option could not
be understood.
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import sys
import urllib.request
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from markdown_it import MarkdownIt
from markdown_it.token import Token
from mdit_py_plugins.anchors import anchors_plugin

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/four-corner-circle/centered"
GROUP = "4C²"  # a site's name begins with it, and in the header the mark stands between it and the rest
SITE_NAME = f"{GROUP} Centered"
DESCRIPTION = ("Executive-function support for neurodivergent people: your AI assistant remembers the tasks, people, "
               "plans and interests, privately, in files that stay yours.")
IMAGES = "docs/images"
MARK = {"light": f"{IMAGES}/4cc-logo-black-512.png", "dark": f"{IMAGES}/4cc-logo-white-512.png"}
ICON_SIZES = (16, 32, 48, 192)
TOUCH_ICON = f"{IMAGES}/4cc-favicon-light-180.png"
PICTURE = re.compile(r"^<picture>\n.*?^</picture>[ \t]*\n", re.MULTILINE | re.DOTALL)
ELSEWHERE = re.compile(r"[a-z][a-z0-9+.-]*:", re.IGNORECASE)  # how a full address begins

FONTS = "https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;700&family=Source+Sans+3:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@400;600&display=swap"
FONT_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

NAV = (
    ("Get started", "index.html#get-started"),
    ("The method", "docs/the-method.html"),
    ("Privacy", "docs/privacy.html"),
    ("How to help", "docs/how-to-help.html"),
)

STYLE = """
:root{--light:#faf8f8;--lightgray:#e5e5e5;--gray:#727272;--darkgray:#4e4e4e;--dark:#2b2b2b;
--secondary:#284b63;--tertiary:#587971;--highlight:#8f9fa926;
--title:"Schibsted Grotesk",system-ui,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
--body:"Source Sans 3","Source Sans Pro",system-ui,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
--code:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,monospace;color-scheme:light}
:root[data-theme=dark]{--light:#161618;--lightgray:#393639;--gray:#7f7f7f;--darkgray:#d4d4d4;--dark:#ebebec;
--secondary:#7b97aa;--tertiary:#84a59d;color-scheme:dark}
*{box-sizing:border-box}
html{background:var(--light);color:var(--darkgray);font:106.25%/1.6 var(--body);-webkit-text-size-adjust:100%}
body{margin:0;overflow-wrap:break-word}
.skip{position:absolute;left:-999rem}.skip:focus{left:.5rem;top:.5rem;background:var(--light);padding:.25rem .75rem}
.wrap{max-width:46rem;margin:0 auto;padding:1.5rem 1.25rem 4rem}
header{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1.25rem;padding-bottom:1rem;border-bottom:1px solid var(--lightgray);margin-bottom:2rem}
header .name{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem;font:700 1.15rem var(--title);color:var(--dark);text-decoration:none;margin-right:auto}
header .mark{display:block;width:2.25rem;height:2.25rem}
header .mark.dark,:root[data-theme=dark] header .mark.light{display:none}
:root[data-theme=dark] header .mark.dark{display:block}
header nav{display:flex;flex-wrap:wrap;gap:.25rem 1rem}
header nav a{color:var(--darkgray);text-decoration:none;font-size:.95rem}
header nav a:hover,header nav a[aria-current]{color:var(--secondary)}
button.theme{background:none;border:1px solid var(--lightgray);border-radius:6px;color:var(--darkgray);font:inherit;font-size:.85rem;padding:.15rem .6rem;cursor:pointer}
button.theme:hover{border-color:var(--gray)}
h1,h2,h3,h4{font-family:var(--title);color:var(--dark);line-height:1.25;margin:2rem 0 .75rem}
h1{font-size:2rem;margin-top:0}h2{font-size:1.4rem}h3{font-size:1.15rem}
a{color:var(--secondary);text-underline-offset:.15em}
a:hover{color:var(--tertiary)}
strong{color:var(--dark)}
code{font:.88em var(--code);background:var(--highlight);padding:.1em .3em;border-radius:4px}
pre{font-family:monospace,monospace;background:var(--highlight);padding:.85rem 1rem;border-radius:6px;overflow-x:auto}
pre code{background:none;padding:0}
blockquote{margin:1rem 0;padding:.25rem 1rem;border-left:3px solid var(--secondary);color:var(--dark)}
.table{overflow-x:auto;margin:1rem 0}
table{border-collapse:collapse;font-size:.95rem}
th,td{border:1px solid var(--lightgray);padding:.45rem .6rem;text-align:left;vertical-align:top}
th{font-family:var(--title);color:var(--dark)}
hr{border:0;border-top:1px solid var(--lightgray);margin:2.5rem 0 1rem}
footer{color:var(--gray);font-size:.85rem}
@media (max-width:40rem){header nav{order:3;width:100%}}
:focus-visible{outline:2px solid var(--secondary);outline-offset:2px}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
"""

THEME = """
(function(){var r=document.documentElement,k="centered-theme",s=null;
try{s=localStorage.getItem(k)}catch(e){}
var d=s?s==="dark":matchMedia("(prefers-color-scheme: dark)").matches;r.dataset.theme=d?"dark":"light";
window.toggleTheme=function(){var n=r.dataset.theme==="dark"?"light":"dark";r.dataset.theme=n;
try{localStorage.setItem(k,n)}catch(e){}label()};
function label(){var b=document.querySelector("button.theme");if(b){var dark=r.dataset.theme==="dark";
b.textContent=dark?"Light":"Dark";b.setAttribute("aria-label",dark?"Switch to light":"Switch to dark")}}
document.addEventListener("DOMContentLoaded",label)})();
"""


@dataclass(frozen=True)
class Site:
    """Whose site is built: Centered's own, or another repository's with the same look."""
    source: Path
    repo: str
    name: str
    description: str
    nav: tuple


def published(site: Site) -> dict[str, str]:
    """Each Markdown page that becomes a page of the site, and where it goes."""
    front = "docs/index.md" if (site.source / "docs/index.md").is_file() else "README.md"
    pages = {front: "index.html"}
    if (site.source / "LICENSE.md").is_file():
        pages["LICENSE.md"] = "LICENSE.html"
    for page in sorted((site.source / "docs").glob("*.md")):
        pages.setdefault(f"docs/{page.name}", f"docs/{page.stem}.html")
    return pages


def relative(from_page: str, to_page: str) -> str:
    """A link from one built page to another, relative to the first."""
    depth = len(PurePosixPath(from_page).parent.parts)
    return "../" * depth + to_page


def rewrite(href: str, source: str, pages: dict[str, str], site: Site) -> str:
    """Where a link in a page should point once it is on the site."""
    if ELSEWHERE.match(href) or href.startswith(("#", "//")):
        return href
    path, _, anchor = href.partition("#")
    anchor = f"#{anchor}" if anchor else ""
    target = PurePosixPath(source).parent / path
    parts: list[str] = []
    for part in target.parts:
        if part == "..":
            if parts:
                parts.pop()
        elif part != ".":
            parts.append(part)
    target_path = "/".join(parts)
    if target_path in pages:
        return relative(pages[source], pages[target_path]) + anchor
    if target_path.startswith(f"{IMAGES}/") and (ROOT / target_path).is_file():
        return relative(pages[source], target_path)
    kind = "tree" if (site.source / target_path).is_dir() or not target_path else "blob"
    return f"{site.repo}/{kind}/main/{target_path}{anchor}".replace("/main/#", "/main#")


def boxed(tokens: list[Token]) -> list[Token]:
    """Each table in a box of its own, which scrolls sideways so that the table stays a table. The box can be
    reached with the keyboard, and is named after the heading before it."""
    out: list[Token] = []
    names: list[str] = []
    heading = ""
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            words = tokens[index + 1].children or []
            heading = "".join(child.content for child in words if child.type in ("text", "code_inline"))
        if token.type == "table_open":
            names.append(f"Table: {heading}" if heading else "Table")
            count = names.count(names[-1])  # two tables under one heading are told apart by a number
            name = html.escape(names[-1] if count == 1 else f"{names[-1]}, {count}")
            out.append(Token("html_block", "", 0, content=f'<div class="table" role="region" aria-label="{name}" tabindex="0">\n'))
        if token.type == "th_open" and not tokens[index + 1].content:  # an empty corner cell is no heading
            token.tag = tokens[index + 2].tag = "td"
            token.type, tokens[index + 2].type = "td_open", "td_close"
        out.append(token)
        if token.type == "table_close":
            out.append(Token("html_block", "", 0, content="</div>\n"))
    return out


def render(source: str, pages: dict[str, str], md: MarkdownIt, fonts: bool, site: Site) -> str:
    text = PICTURE.sub("", (site.source / source).read_text(encoding="utf-8"))
    tokens = md.parse(text)
    title = None
    for index, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag == "h1":
            title = tokens[index + 1].content
            break
    for token in tokens:
        for child in token.children or []:
            key = {"link_open": "href", "image": "src"}.get(child.type)
            if key and child.attrGet(key):
                child.attrSet(key, rewrite(str(child.attrGet(key)), source, pages, site))
    body = md.renderer.render(boxed(tokens), md.options, {})
    body = body.replace("<pre>", '<pre tabindex="0">')  # it scrolls sideways, so the keyboard has to reach it
    name = html.escape(site.name)
    if title is None:  # a page with no title of its own is headed by the site's name
        title, body = site.name, f"<h1>{name}</h1>\n{body}"
    here = pages[source]
    nav = "".join(
        f'<a href="{html.escape(target if ELSEWHERE.match(target) else relative(here, target))}"'
        f'{" aria-current=page" if target.split("#")[0] == here and "#" not in target else ""}>{html.escape(entry)}</a>'
        for entry, target in site.nav
    ) + f'<a href="{html.escape(site.repo)}">GitHub</a>'
    page_title = site.name if here == "index.html" else f"{title} · {site.name}"
    font_link = f'<link rel="stylesheet" href="{relative(here, "fonts/fonts.css")}">' if fonts else ""
    icons = "\n".join(
        f'<link rel="icon" type="image/png" sizes="{size}x{size}" '
        f'href="{relative(here, f"{IMAGES}/4cc-favicon-{scheme}-{size}.png")}" media="(prefers-color-scheme: {scheme})">'
        for scheme in ("light", "dark") for size in ICON_SIZES
    ) + f'\n<link rel="apple-touch-icon" sizes="180x180" href="{relative(here, TOUCH_ICON)}">'
    marks = "".join(
        f'<img class="mark {scheme}" src="{relative(here, path)}" alt="" width="36" height="36">'
        for scheme, path in MARK.items()
    )
    rest = site.name.removeprefix(f"{GROUP} ")
    shown = f"{marks}{name}" if rest == site.name else f"{GROUP} {marks}{html.escape(rest)}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(page_title)}</title>
<meta name="description" content="{html.escape(site.description)}">
{icons}
<script>{THEME}</script>
{font_link}
<style>{STYLE}</style>
</head>
<body>
<div class="wrap">
<a class="skip" href="#main-text">Skip to the main text</a>
<header>
<a class="name" href="{relative(here, "index.html")}" aria-label="{name}">{shown}</a>
<nav aria-label="Pages">{nav}</nav>
<button class="theme" type="button" onclick="toggleTheme()">Dark</button>
</header>
<main id="main-text">
{body}</main>
<footer><a href="{html.escape(site.repo)}/blob/main/{source}">This page on GitHub</a></footer>
</div>
</body>
</html>
"""


def fetch_fonts(out: Path) -> bool:
    """Fetch the typefaces into the site. False, and nothing kept, if any part fails."""
    folder = out / "fonts"
    try:
        request = urllib.request.Request(FONTS, headers={"User-Agent": FONT_AGENT})
        css = urllib.request.urlopen(request, timeout=30).read().decode("utf-8")
        folder.mkdir(parents=True, exist_ok=True)
        for number, url in enumerate(sorted(set(re.findall(r"url\((https://[^)]+)\)", css)))):
            name = f"{number}.woff2"
            (folder / name).write_bytes(urllib.request.urlopen(url, timeout=30).read())
            css = css.replace(url, name)
        (folder / "fonts.css").write_text(css, encoding="utf-8")
        return True
    except (OSError, ValueError) as error:
        print(f"Fonts not fetched ({error}); the site uses system fonts.", file=sys.stderr)
        shutil.rmtree(folder, ignore_errors=True)
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "_site")
    parser.add_argument("--fonts", action="store_true", help="fetch the typefaces into the site")
    parser.add_argument("--source", type=Path, default=ROOT,
                        help="another repository, whose site is built with this look in place of Centered's own")
    parser.add_argument("--repo", help="that repository's address on GitHub")
    parser.add_argument("--name", help="that site's name")
    parser.add_argument("--description", help="one sentence about it, for search engines")
    parser.add_argument("--nav", action="append", default=[], metavar="NAME=TARGET",
                        help="an entry of its menu, a page of the site or a full address; it may be given again")
    args = parser.parse_args()

    source = args.source.resolve()
    menu = tuple(tuple(part.strip() for part in entry.partition("=")[::2]) for entry in args.nav)
    if not all(entry and target for entry, target in menu):
        parser.error("--nav takes NAME=TARGET")
    if source != ROOT and not (args.repo and args.name and args.description):
        parser.error("--source needs --repo, --name and --description, which say whose site it is")
    site = Site(source, (args.repo or REPO).rstrip("/"), args.name or SITE_NAME, args.description or DESCRIPTION,
                menu or (NAV if source == ROOT else ()))

    md = MarkdownIt("commonmark", {"html": False, "typographer": False}).enable(["table", "strikethrough"])
    md.use(anchors_plugin, min_level=1, max_level=4)

    out = args.out.resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    fonts = fetch_fonts(out) if args.fonts else False
    shutil.copytree(ROOT / IMAGES, out / IMAGES)
    pages = published(site)
    for source, target in pages.items():
        try:
            page = render(source, pages, md, fonts, site)
        except (OSError, UnicodeDecodeError) as error:
            print(f"{source}: {error}", file=sys.stderr)
            return 2
        (out / target).parent.mkdir(parents=True, exist_ok=True)
        (out / target).write_text(page, encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built {len(pages)} page{'' if len(pages) == 1 else 's'} in {out}{' with fonts' if fonts else ''}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
