#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the guide: a static website and a PDF, from the Markdown chapters.

Usage: build.py [--no-pdf]
Output: dist/site/ (website, guide and stickers PDF included), dist/print.html and dist/stickers.html.
"""
import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
THEMES = ROOT / "themes"
DIST = ROOT / "dist"
SITE = DIST / "site"
NOTE_TITLES = {"NOTE": "À savoir", "TIP": "Astuce", "IMPORTANT": "Important", "WARNING": "Attention", "CAUTION": "Danger"}
WINDOWS_BROWSERS = (
    "/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    "/mnt/c/Program Files/Google/Chrome/Application/chrome.exe",
)


missing_photos = set()


class BuildError(Exception):
    """A problem in the sources or the environment, reported without a traceback."""


def figure(src, alt, caption):
    """Return a figure; SVG files are inlined, pins come from docs/annotations/<name>.yml.

    A missing photo or screenshot gives a placeholder, replaced as soon as the file exists.
    """
    path = DOCS / src
    if not path.is_file():
        if path.suffix == ".svg":
            raise BuildError(f"missing image: docs/{src}")
        missing_photos.add(src)
        return (f'<figure><div class="placeholder" role="img" aria-label="Photo à venir : {alt}">'
                f"<strong>Photo à venir</strong><span>{alt}</span></div></figure>")
    if path.suffix == ".svg":
        picture = re.sub(r"^\s*<\?xml.*?\?>", "", path.read_text("utf-8"), flags=re.S).strip()
    else:
        picture = f'<img src="{src}" alt="{alt}">'
    marks = []
    sidecar = DOCS / "annotations" / f"{path.stem}.yml"
    if sidecar.is_file():
        data = yaml.safe_load(sidecar.read_text("utf-8")) or {}
        for x, y, w, h in data.get("zones", []):
            marks.append(f'<span class="zone" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"></span>')
        for number, (x, y) in enumerate(data.get("pins", []), 1):
            marks.append(f'<span class="pin" style="left:{x}%;top:{y}%">{number}</span>')
    legend = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure><div class="frame">{picture}{"".join(marks)}</div>{legend}</figure>'


def include(match):
    """Return a file of the repository root; a line that is only a link becomes a list item."""
    path = ROOT / match[1]
    if not path.is_file():
        raise BuildError(f"missing included file: {match[1]}")
    return re.sub(r"^(?=\[)", "- ", path.read_text("utf-8").strip(), flags=re.M)


def render(source):
    """Convert one chapter to HTML, with figures and GitHub-style alerts."""
    source = re.sub(r"<!-- include: ([\w.-]+) -->", include, source)
    source = source.replace("« ", "«\u00a0").replace(" »", "\u00a0»")  # never break a line inside French quotes
    body = markdown.markdown(source, extensions=["tables", "attr_list", "sane_lists", "md_in_html"])

    def to_figure(match):
        attrs = dict(re.findall(r'(\w+)="([^"]*)"', match[1]))
        if "://" in attrs["src"]:
            raise BuildError(f"remote image, store it in docs/images instead: {attrs['src']}")
        return figure(attrs["src"], attrs.get("alt", ""), attrs.get("title", ""))

    def to_note(match):
        kind = match[1]
        return (f'<div class="note note-{kind.lower()}"><p class="note-title">{NOTE_TITLES[kind]}</p>'
                f"<p>{match[2]}</div>")

    body = re.sub(r"<p><img ([^>]*?)/?></p>", to_figure, body)
    # attr_list puts the class written after a list on its last item: move it to the list itself.
    body = re.sub(r'<ol>((?:(?!</?ol>).)*)<li class="steps">', r'<ol class="steps">\1<li>', body, flags=re.S)
    body = re.sub(r"<blockquote>\s*<p>\[!(\w+)\]\s*(.*?)</blockquote>", to_note, body, flags=re.S)
    return re.sub(r"<table>.*?</table>", r'<div class="scroll">\g<0></div>', body, flags=re.S)


def load_chapters():
    chapters = []
    for path in sorted(DOCS.glob("[0-9][0-9]-*.md")):
        source = path.read_text("utf-8")
        title = re.search(r"^# (.+)$", source, re.M)
        if not title:
            raise BuildError(f"no level 1 title in {path.name}")
        chapters.append({"file": path.name, "slug": path.stem, "title": title[1].strip(), "body": render(source)})
    if not chapters:
        raise BuildError("no chapter found in docs/")
    return chapters


def link_chapters(chapters, target):
    """Rewrite links between chapters, and refuse links to missing ones."""
    names = {c["file"]: c for c in chapters}

    def rewrite(match):
        if match[1] not in names:
            raise BuildError(f"link to a missing chapter: {match[1]}")
        return f'href="{target(names[match[1]])}"'

    return [{**c, "body": re.sub(r'href="([^":/#]+\.md)"', rewrite, c["body"])} for c in chapters]


def page(title, body, css):
    return (f'<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{html.escape(title)}</title>\n'
            f'<link rel="stylesheet" href="{css}">\n</head>\n<body>\n{body}\n</body>\n</html>\n')


def legal(config):
    return (f'{html.escape(config["author"])}. Contenu sous licence '
            '<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr">CC BY-SA 4.0</a>. '
            f'Rédigé pour Bambu Studio {config["studio_version"]}. Guide indépendant, non affilié à Bambu Lab.')


def copy_assets(target):
    shutil.copytree(THEMES, target, dirs_exist_ok=True)
    shutil.copytree(DOCS / "images", target / "images", dirs_exist_ok=True)


def build_site(chapters, config, with_pdf):
    def url(chapter):
        return "index.html" if chapter is chapters[0] else f'{chapter["slug"]}.html'

    urls = {c["file"]: url(c) for c in chapters}
    copy_assets(SITE)
    pdf_link = f'<a href="{config["pdf_name"]}">Télécharger le PDF</a>' if with_pdf else ""
    linked = link_chapters(chapters, lambda c: urls[c["file"]])
    for i, chapter in enumerate(linked):
        menu = "".join(f'<li><a href="{urls[c["file"]]}"{" aria-current=page" if c is chapter else ""}>{c["title"]}</a></li>'
                       for c in linked)
        before = f'<a href="{urls[linked[i - 1]["file"]]}">Précédent : {linked[i - 1]["title"]}</a>' if i else "<span></span>"
        after = f'<a href="{urls[linked[i + 1]["file"]]}">Suivant : {linked[i + 1]["title"]}</a>' if i + 1 < len(linked) else ""
        body = (f'<header class="topbar"><strong>{config["title"]}</strong>{pdf_link}</header>\n'
                f'<div class="layout"><nav class="menu" aria-label="Chapitres"><ol>{menu}</ol></nav>\n'
                f'<main><article class="chapter">{chapter["body"]}</article><div class="pager">{before}{after}</div></main></div>\n'
                f'<footer class="site-footer">{legal(config)}</footer>')
        (SITE / urls[chapter["file"]]).write_text(page(f'{chapter["title"]} - {config["title"]}', body, "atelier.css"), "utf-8")


def build_print(chapters, config):
    linked = link_chapters(chapters, lambda c: f'#{c["slug"]}')
    articles = [f'<article class="chapter" id="{c["slug"]}">{c["body"]}</article>' for c in linked]
    articles.append(f'<p class="legal">{legal(config)}</p>')
    target = DIST / "print.html"
    target.write_text(page(config["title"], "\n".join(articles), "site/atelier.css").replace('src="images/', 'src="site/images/'), "utf-8")
    return target


def build_stickers():
    """Lay out docs/images/sticker-*.svg on A4 sheets, two A5 stickers per sheet."""
    stickers = [figure(f"images/{path.name}", "", "") for path in sorted((DOCS / "images").glob("sticker-*.svg"))]
    target = DIST / "stickers.html"
    target.write_text(page("Autocollants P1S", "\n".join(stickers), "site/stickers.css"), "utf-8")
    return target, (len(stickers) + 1) // 2


def find_browser():
    """Find a Chromium-based browser: BROWSER_BIN, then Linux, then Windows through WSL."""
    if os.environ.get("BROWSER_BIN"):
        return os.environ["BROWSER_BIN"]
    for name in ("google-chrome", "chromium", "chromium-browser"):
        if shutil.which(name):
            return shutil.which(name)
    for path in WINDOWS_BROWSERS:
        if Path(path).is_file():
            return path
    raise BuildError("no Chrome, Chromium or Edge found: set BROWSER_BIN, or use --no-pdf")


def windows_path(path):
    return subprocess.run(["wslpath", "-w", str(path)], check=True, capture_output=True, text=True).stdout.strip()


def build_pdf(source, target, max_pages):
    browser = find_browser()
    on_windows = browser.endswith(".exe")
    base = None
    if on_windows:
        temp = subprocess.run(["/mnt/c/Windows/System32/cmd.exe", "/c", "echo %TEMP%"], check=True, capture_output=True,
                              text=True, cwd="/mnt/c").stdout.strip()
        base = subprocess.run(["wslpath", "-u", temp], check=True, capture_output=True, text=True).stdout.strip()
    with tempfile.TemporaryDirectory(dir=base, ignore_cleanup_errors=True) as work:
        output = Path(work) / "guide.pdf"
        native = windows_path if on_windows else str
        url = "file:" + windows_path(source).replace("\\", "/") if on_windows else source.as_uri()
        command = [browser, "--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={native(Path(work) / 'profile')}",
                   "--no-pdf-header-footer", f"--print-to-pdf={native(Path(work)) + (chr(92) if on_windows else '/')}guide.pdf", url]
        if os.environ.get("CI"):
            command.insert(1, "--no-sandbox")
        result = subprocess.run(command, capture_output=True, text=True, errors="replace", timeout=120)
        if not output.is_file():
            raise BuildError(f"the browser produced no PDF:\n{result.stderr[-1500:]}")
        data = output.read_bytes()
    # Constant dates: the PDF only changes when its content does. Same length, so offsets stay valid.
    data = re.sub(rb"(/(?:CreationDate|ModDate) \(D:)\d{14}", rb"\g<1>20000101000000", data)
    target.write_bytes(data)
    pages = len(re.findall(rb"/Type\s*/Page\b", data))
    if pages > max_pages:
        raise BuildError(f"the PDF has {pages} pages, the limit is {max_pages}")
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--no-pdf", action="store_true", help="build the website only")
    args = parser.parse_args()
    config = yaml.safe_load((DOCS / "guide.yml").read_text("utf-8"))
    chapters = load_chapters()
    shutil.rmtree(DIST, ignore_errors=True)
    SITE.mkdir(parents=True)
    build_site(chapters, config, with_pdf=not args.no_pdf)
    source = build_print(chapters, config)
    print(f"Website: {SITE.relative_to(ROOT)}/index.html ({len(chapters)} chapter(s))")
    for src in sorted(missing_photos):
        print(f"Placeholder used, missing photo: docs/{src}")
    if not args.no_pdf:
        target = SITE / config["pdf_name"]
        pages = build_pdf(source, target, config["max_pages"])
        print(f"PDF: {target.relative_to(ROOT)} ({pages} page(s))")
        source, sheets = build_stickers()
        target = SITE / config["stickers_pdf_name"]
        print(f"Stickers: {target.relative_to(ROOT)} ({build_pdf(source, target, sheets)} page(s))")


if __name__ == "__main__":
    try:
        main()
    except BuildError as error:
        sys.exit(f"Error: {error}")
