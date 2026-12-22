"""Check the repository. Run after build.py; prints what is wrong, or "all checks passed".

Usage: python check.py
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

import build

ROOT = build.ROOT
problems = []


def bad(where, what):
    problems.append(f"{where}: {what}")


def text_files():
    for f in sorted(ROOT.rglob("*")):
        if f.is_file() and f.suffix in (".md", ".html", ".py") and ".git" not in f.relative_to(ROOT).parts:
            yield f, f.relative_to(ROOT).as_posix(), f.read_bytes().decode("utf-8")


class Page(HTMLParser):
    """Tag balance, ids, links and the number of cells in every table row."""
    VOID = {"meta", "br", "hr", "img", "link", "input"}

    def __init__(self, name):
        super().__init__()
        self.name, self.stack, self.ids, self.links, self.rows = name, [], [], [], []
        self.tables = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if "href" in attrs:
            self.links.append(attrs["href"])
        if "src" in attrs or tag in ("link", "script", "img", "iframe"):
            bad(self.name, f"outside resource: <{tag}>")
        if tag == "table":
            self.tables += 1
            self.rows = []
        if tag == "tr":
            self.rows.append(0)
        if tag in ("td", "th"):
            self.rows[-1] += 1
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            bad(self.name, f"tags do not match at line {self.getpos()[0]}: </{tag}>")
        if tag == "table" and len(set(self.rows)) != 1:
            bad(self.name, f"table with uneven rows ends at line {self.getpos()[0]}")


# 1. the generated files are up to date
for name, text in build.build().items():
    f = ROOT / name
    if not f.exists() or f.read_bytes() != text.encode("utf-8"):
        bad(name, "differs from what build.py makes; run build.py")

# 2. text: dashes, tables, links
files = list(text_files())
anchors = {name: {h[2] for h in build.headings(text)} for _, name, text in files if name.endswith(".md")}
links = 0
for f, name, text in files:
    for n, line in enumerate(text.split("\n"), 1):
        if re.search("[\u2010-\u2015\u2212]", line):
            bad(f"{name}:{n}", "a dash that is not a plain hyphen")
        if re.search(r"\b[A-Za-z]:[\\/](?!/)|file://", line) and name != "check.py":
            bad(f"{name}:{n}", "a path on somebody's computer")
    if name.endswith(".md"):
        width = None
        for n, line in enumerate(text.split("\n"), 1):
            if line.startswith("|"):
                cells = len(build.cells(line))
                if width not in (None, cells):
                    bad(f"{name}:{n}", f"table row has {cells} cells, not {width}")
                width = cells
            else:
                width = None
        if name.startswith("source/"):
            continue  # links are made by build.py
        plain = re.sub(r"`[^`]*`", "", text)
        for target in re.findall(r"\]\(([^()\s]+)\)", plain):
            links += 1
            if re.match(r"https?://", target):
                continue
            path, _, anchor = target.partition("#")
            full = (f.parent / unquote(path)).resolve() if path else f.resolve()
            if not full.exists() or ROOT not in [full, *full.parents]:
                bad(name, f"link to a missing file: {target}")
            elif anchor and unquote(anchor) not in anchors.get(full.relative_to(ROOT).as_posix(), ()):
                bad(name, f"link to a missing heading: {target}")

# 3. every mark has a note, and every note has a mark (N-ED notes are general and need none)
rules = "\n".join(build.strip_comments(build.read(f)) for f in sorted((build.SRC / "rules").glob("*.md")))
notes = "\n".join(build.read(f) for f in sorted((build.SRC / "notes").glob("*.md")))
marks = set(build.MARK.findall(rules))
defined = re.findall(r"^### (N-[\w-]+): ", notes, re.M)
for m in sorted(marks - set(defined)):
    bad("rules", f"{m} has no note")
for m in defined:
    if defined.count(m) > 1:
        bad("notes", f"{m} is defined twice")
    if m not in marks and "-ED-" not in m:
        bad("notes", f"{m} has no mark in the rules")
if set(re.findall(r"^#+ .*?§(\d+)", rules, re.M)) | {"21"} != {str(n) for n in range(1, 79)}:
    bad("rules", "the § headings are not 1 to 78")

# 4. the HTML file
page = Page(build.HTML_NAME)
source = (ROOT / build.HTML_NAME).read_text(encoding="utf-8")
page.feed(source)
if page.stack:
    bad(page.name, f"tags left open: {page.stack}")
if re.search(r"url\(|@import", source):
    bad(page.name, "the style sheet loads something from outside")
if len(page.ids) != len(set(page.ids)):
    bad(page.name, "an id is used twice")
for target in page.links:
    if not target.startswith("#") and not re.match(r"https?://", target):
        bad(page.name, f"link that leaves the file: {target}")
    elif target.startswith("#") and target[1:] not in page.ids:
        bad(page.name, f"link to a missing place: {target}")

print(f"{len(files)} files, {links} Markdown links, {len(page.links)} HTML links, "
      f"{page.tables} HTML tables, {len(marks)} marks, {len(defined)} notes")
print("\n".join(problems) if problems else "all checks passed")
sys.exit(bool(problems))
