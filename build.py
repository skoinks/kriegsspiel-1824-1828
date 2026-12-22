"""Build the rulebook from source/.

Usage: python build.py
Needs Python 3.8 or later and no packages.

Reads   source/front-matter.md, source/rules/*.md, source/notes/*.md
Writes  RULEBOOK.md, NOTES.md, rulebook/*.md, kriegsspiel-rulebook.html
Never edit the written files by hand: change source/ and run this again.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source"
HTML_NAME = "kriegsspiel-rulebook.html"

BOOK_TITLE = "Kriegsspiel 1824/1828: a corrected translation"
BOOK_INTRO = (
    "**Instructions for representing military manoeuvres with the apparatus of the war game**, "
    "by B. von Reisswitz (Berlin 1824), **with the Supplement of 1828**. "
    "New English translation from the German, with clear errors corrected.")

# File name in source/rules/ -> title of the chapter page
CHAPTERS = [
    ("01-preface-and-introduction", "Preface and Introduction"),
    ("02-part-1-description", "Part I: Description"),
    ("03-chapter-1-preparation", "Part II, Chapter 1: Preparation and course of the game"),
    ("04-chapter-2-placing-the-troops", "Part II, Chapter 2: Placing of the troops"),
    ("05-chapter-3-movement", "Part II, Chapter 3: Movement of the troops"),
    ("06-chapter-4-fire", "Part II, Chapter 4: Rules for combat"),
    ("07-chapter-4-close-combat", "Part II, Chapter 4 (continued): Close combat"),
    ("08-chapters-5-and-6-bridges-and-water", "Part II, Chapters 5 and 6: Bridges, fords and ferrying"),
    ("09-supplement-1828-movement-dice-cavalry",
     "Part III, Supplement of 1828: movement, dice, cavalry against cavalry (I to V)"),
    ("10-supplement-1828-combined-arms",
     "Part III, Supplement of 1828: cavalry, infantry and artillery (VI to XI)"),
    ("11-supplement-1828-dice-plate", "Part III, Supplement of 1828: the plate of the dice"),
    ("appendix-a-optional-variants", "Appendix A: Optional historical variants"),
]
VARIANTS = "appendix-a-optional-variants"

# 1824 section -> places in the 1828 Supplement that change it: (text, start of the heading there)
MARCH = [("Section I, to §34-§41", "To §34 to §41")]
DICE = ("the new dice (Section III)", "III. ")
CHANGED_1828 = {
    5: [("Section III", "III. "), " (the dice are replaced)"],
    **{n: MARCH for n in range(34, 42)},
    43: [("Section I, to §43", "To §43"), ", and ", DICE],
    44: [("Section II, to §44", "To §44")],
    45: [DICE], 46: [DICE], 47: [DICE],
    53: [("Section VIII", "VIII. ")],
    54: [("Section II, to §54", "To §54"), ", and ", ("Section IV", "IV. "), " (exception throw)"],
    55: [("Section VII", "VII. ")],
    58: [("Section VII", "VII. "), " and ", ("Section X", "X. ")],
    62: [("Section II, to §62", "To §62"), ", ", ("Section VIII", "VIII. "), " and ", ("Section X", "X. ")],
    64: [("Section VI", "VI. ")],
    65: [("Section VI", "VI. "), ", ", ("Section VII", "VII. "), ", ", ("Section IX", "IX. "), " and ",
         ("Section XI", "XI. ")],
    66: [("Section VIII", "VIII. ")],
}

HEADING = re.compile(r"(#{1,6}) (.+)")
MARK = re.compile(r"\[(N-(?:ED|\d+[ab]?)-\d+)\](?!\()")
SECTION = re.compile(r"(?<![\w§])§(\d{1,2})\b")
SUPPLEMENT = re.compile(r"\bSection ([IVX]+)\b")
PROTECTED = re.compile(r"(`[^`]*`|\[[^\[\]]*\]\([^()\s]*\))")


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").strip() + "\n"


def strip_comments(text):
    """Page markers of the originals stay in the source only."""
    text = re.sub(r"^[ \t]*<!--.*?-->[ \t]*\n", "", text, flags=re.M)
    text = re.sub(r"<!--.*?--> ?", "", text)
    text = re.sub(r"[ \t]+$", "", text, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", text)


def slug(text):
    """The anchor that GitHub gives a heading."""
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def headings(text):
    """List of (level, text, anchor) with GitHub's numbering of repeated anchors."""
    seen, out = {}, []
    for line in text.split("\n"):
        m = HEADING.match(line)
        if m:
            s = slug(m.group(2))
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.append((len(m.group(1)), m.group(2), f"{s}-{n}" if n else s))
    return out


def shift(text, by):
    return re.sub(r"^(#{1,6})(?= )", lambda m: "#" * (len(m.group(1)) + by), text, flags=re.M)


def as_page(text, title):
    """Give a chapter a single top heading."""
    levels = [h[0] for h in headings(text)]
    top = min(levels)
    if levels[0] == top and levels.count(top) == 1:
        return shift(text, 1 - top)
    return f"# {title}\n\n" + shift(text, 2 - top)


def add_1828_notes(name, text):
    if "supplement" in name or name == VARIANTS:
        return text
    out = []
    for line in text.split("\n"):
        out.append(line)
        m = re.match(r"#+ §(\d+)\b", line)
        if m and int(m.group(1)) in CHANGED_1828:
            parts = [p if isinstance(p, str) else f"[{p[0]}](1828:{p[1].strip().replace(' ', '_')})"
                     for p in CHANGED_1828[int(m.group(1))]]
            out += ["", "> *Changed in 1828: see Part III, " + "".join(parts) + ".*"]
    return "\n".join(out)


class Targets:
    """Where §s, Supplement sections, notes and open points are, as link targets."""

    def __init__(self, pages, notes_page, notes_text):
        # pages: list of (page, text); page is "" when everything is in one file
        self.sections, self.supplement, self.notes = {}, {}, {}
        for page, text in pages:
            for _, title, anchor in headings(text):
                url = f"{page}#{anchor}"
                m = re.match(r"§(\d+)\b(?: and §(\d+))?", title)
                if m:
                    for n in m.groups():
                        if n:
                            self.sections[int(n)] = url
                m = re.match(r"([IVX]+\.) |(To §\d+(?: to §\d+)?)$", title)
                if m:
                    self.supplement[(m.group(1) or m.group(2)).replace(" ", "_")] = url
        for _, title, anchor in headings(notes_text):
            m = re.match(r"(N-[\w-]+): ", title)
            if m:
                self.notes[m.group(1)] = f"{notes_page}#{anchor}"
            if title.startswith("Open points"):
                self.open_points = f"{notes_page}#{anchor}"

    def link(self, text, from_page="", supplement=True):
        def url(u):
            return u[len(from_page):] if from_page and u.startswith(from_page + "#") else u

        def plain(s):
            pieces = PROTECTED.split(s)
            for i in range(0, len(pieces), 2):
                pieces[i] = MARK.sub(lambda m: f"[[{m.group(1)}]]({url(self.notes[m.group(1)])})", pieces[i])
                pieces[i] = SECTION.sub(
                    lambda m: f"[{m.group(0)}]({url(self.sections[int(m.group(1))])})", pieces[i])
                if supplement:
                    pieces[i] = SUPPLEMENT.sub(
                        lambda m: f"[{m.group(0)}]({url(self.supplement[m.group(1) + '.'])})", pieces[i])
            return "".join(pieces)

        out = []
        for line in text.split("\n"):
            if not HEADING.match(line) and not line.startswith("- [N-"):
                line = line.replace("(OPENPOINTS)", f"({url(self.open_points)})")
                line = re.sub(r"\(1828:([^)]+)\)", lambda m: f"({url(self.supplement[m.group(1)])})", line)
                line = plain(line)
            out.append(line)
        return "\n".join(out)


def contents(heads, page="", deepest=4):
    """Nested contents list from the output of headings()."""
    items = [h for h in heads if h[0] <= deepest]
    out, open_levels = [], []
    for level, title, anchor in items:
        while open_levels and open_levels[-1] >= level:
            open_levels.pop()
        open_levels.append(level)
        out.append("  " * (len(open_levels) - 1) + f"- [{title}]({page}#{anchor})")
    return "\n".join(out)


def notes_source(rule_pages):
    """The corrections and notes with an index, and under each note the places where its mark stands."""
    text = "\n".join(read(f) for f in sorted((SRC / "notes").glob("*.md")))
    where = {}
    for page, body in rule_pages:
        heads = iter(headings(body))
        current = None
        for line in body.split("\n"):
            if HEADING.match(line):
                current = next(heads)
            for m in MARK.finditer(line):
                spot = (current[1], f"{page}#{current[2]}")
                if spot not in where.setdefault(m.group(1), []):
                    where[m.group(1)].append(spot)
    changed, kept = [], []

    def add_places(m):
        ident, title, body = m.group(1), m.group(2), m.group(3).rstrip()
        if "-ED-" not in ident:
            done = re.search(r"^- This edition: (.+)", body, re.M)
            as_is = not done or re.match(r"Kept|Nothing|Read as Fig\. 33", done.group(1))
            (kept if as_is else changed).append((ident, title))
        if ident in where:
            body += "\n- In the text: " + "; ".join(f"[{t}]({u})" for t, u in where[ident]) + "."
        return f"### {ident}: {title}\n{body}\n\n"

    text = re.sub(r"^### (N-[\w-]+): (.+)\n([\s\S]+?)(?=^#|\Z)", add_places, text, flags=re.M)
    anchors = {h[1]: h[2] for h in headings("# Corrections and notes\n## Index of the notes\n" + text)}

    def index(items):
        return "\n".join(f"- [{i}](#{anchors[f'{i}: {t}']}): {t}" for i, t in items)

    head = f"""# Corrections and notes

Every change this edition makes to the German originals is listed here, part by part. A note that says "Kept as written" flags a doubtful point without changing it.

Page numbers are those of the originals. "Canvas" is the number of the page image in the online viewer of the Bavarian State Library (BSB). "1846 edition" is the army's own later revision of the rules; it is used only to settle points. The README lists all these books with their library identifiers.

## Index of the notes

**Text changed**

{index(changed)}

**Kept as written, and flagged**

{index(kept)}

"""
    return head + text.strip() + "\n", where


# --- a small Markdown reader for the HTML version (only what this book uses) ---

def inline(s):
    stash = []

    def put(x):
        stash.append(x)
        return f"\0{len(stash) - 1}\0"

    s = re.sub(r"\\([\\`*_\[\]().|])", lambda m: put(html.escape(m.group(1))), s)
    s = re.sub(r"`([^`]*)`", lambda m: put(f"<code>{html.escape(m.group(1))}</code>"), s)
    s = html.escape(s, quote=False)

    def a(m):
        cls = ' class="mark"' if m.group(1).startswith("[N-") else ""
        return put(f'<a{cls} href="{html.escape(m.group(2))}">') + m.group(1) + put("</a>")

    s = re.sub(r"\[((?:[^\[\]]|\[[^\[\]]*\])+)\]\(([^()\s]+)\)", a, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    while "\0" in s:
        s = re.sub("\0(\\d+)\0", lambda m: stash[int(m.group(1))], s)
    return s


LIST = re.compile(r"(-|\d+[.)])( +)(?=\S)")


def cells(row):
    return [c.strip() for c in row.strip()[1:-1].split("|")]


def table(rows):
    head, body = cells(rows[0]), [cells(r) for r in rows[2:]]
    size = " wide" if len(head) > 9 else ""
    if size and len(body) > 20:
        size += " long"  # may run over a page end in print
    out = [f'<div class="table{size}"><table>', "<thead><tr>"]
    out += [f'<th scope="col">{inline(c)}</th>' if c else "<td></td>" for c in head]
    out.append("</tr></thead>\n<tbody>")
    for r in body:
        if len(r) != len(head):
            raise ValueError(f"table row with {len(r)} cells instead of {len(head)}: {r}")
        group = ' class="group"' if r[0].startswith("**") and not any(r[1:]) else ""
        out.append(f"<tr{group}>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def to_html(lines, anchors, tight=False):
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif HEADING.match(line):
            m = HEADING.match(line)
            n = len(m.group(1))
            out.append(f'<h{n} id="{next(anchors)}">{inline(m.group(2))}</h{n}>')
            i += 1
        elif line.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            out.append(table(lines[i:j]))
            i = j
        elif line.startswith(">"):
            j = i
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            out.append("<blockquote>" + to_html([x[1:].lstrip() for x in lines[i:j]], anchors) + "</blockquote>")
            i = j
        elif LIST.match(line):
            kind = LIST.match(line).group(1)[-1]
            start = LIST.match(line).group(1)[:-1]
            items, loose, blank = [], False, False
            while i < len(lines):
                m = LIST.match(lines[i])
                if m and m.group(1)[-1] == kind:
                    width = m.end()
                    loose = loose or (blank and bool(items))
                    items.append([lines[i][width:]])
                elif not lines[i].strip():
                    blank = True
                    items[-1].append("")
                    i += 1
                    continue
                elif lines[i].startswith(" " * width):
                    loose = loose or (blank and not LIST.match(lines[i][width:]))
                    items[-1].append(lines[i][width:])
                elif blank:
                    break
                else:
                    raise ValueError(f"line inside a list is not indented: {lines[i]}")
                blank = False
                i += 1
            tag = "ul" if kind == "-" else "ol"
            attr = f' start="{start}"' if start not in ("", "1") else ""
            out.append(f"<{tag}{attr}>")
            out += [f"<li>{to_html(x, anchors, not loose)}</li>" for x in items]
            out.append(f"</{tag}>")
        else:
            j = i + 1
            while j < len(lines) and lines[j].strip() and not re.match(r"[|>#]|- ", lines[j]):
                j += 1
            text = "\n".join(x.strip() for x in lines[i:j])
            text = "<br>\n".join(inline(p) for p in text.split("\\\n"))
            out.append(text if tight else f"<p>{text}</p>")
            i = j
    return "\n".join(out)


CSS = """
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin: 0 auto; padding: 2rem 1.2rem 4rem; max-width: 50rem; background: #fff; color: #1c1a17;
  font: 1.05rem/1.55 Georgia, "Times New Roman", serif; }
h1, h2, h3, h4, h5 { line-height: 1.25; break-after: avoid; break-inside: avoid; }
h1 { font-size: 2.1rem; margin: 2rem 0 1rem; }
h2 { font-size: 1.6rem; margin: 3.5rem 0 1rem; padding-bottom: .3rem; border-bottom: 2px solid #1c1a17; }
h3 { font-size: 1.28rem; margin: 2.4rem 0 .8rem; }
h4 { font-size: 1.08rem; margin: 1.9rem 0 .5rem; }
h5 { font-size: 1rem; margin: 1.5rem 0 .5rem; font-style: italic; }
p, li { orphans: 2; widows: 2; }
a { color: #1f4e79; text-decoration-thickness: 1px; text-underline-offset: 2px; }
a.mark { font-size: .78em; white-space: nowrap; text-decoration: none; color: #8a3b12; }
code { font-size: .88em; }
blockquote { margin: .6rem 0 1rem; padding: .1rem 0 .1rem .9rem; border-left: 3px solid #b9b2a5; }
blockquote p { margin: .3rem 0; }
nav ul { list-style: none; padding-left: 1.1rem; margin: .15rem 0; }
nav > ul { padding-left: 0; }
nav > ul > li { margin-top: .7rem; }
.table { overflow-x: auto; margin: 1rem 0 1.4rem; }
table { border-collapse: collapse; font: .84rem/1.3 "Segoe UI", Helvetica, Arial, sans-serif;
  font-variant-numeric: tabular-nums; }
th, td { border: 1px solid #bdb6a9; padding: .28rem .5rem; text-align: left; vertical-align: top; }
thead th, thead td { background: #efebe3; }
tr.group td { background: #f7f5f0; border-left-color: transparent; border-right-color: transparent; }
.wide table { font-size: .74rem; }
.wide th, .wide td { padding: .22rem .35rem; }
.notes h4 { margin-top: 1.8rem; }
@page { margin: 17mm 16mm; }
@media print {
  body { max-width: none; padding: 0; font-size: 10.5pt; line-height: 1.42; }
  h1 { font-size: 22pt; } h2 { font-size: 16pt; margin-top: 0; break-before: page; }
  h3 { font-size: 13pt; } h4 { font-size: 11pt; } h5 { font-size: 10.5pt; }
  h2.first { break-before: auto; margin-top: 2rem; }
  a, a.mark { color: inherit; text-decoration: none; }
  .table { overflow: visible; } .table:not(.long) { break-inside: avoid; }
  p:has(+ .table:not(.long)) { break-after: avoid; }
  table { font-size: 8.3pt; } .wide table { font-size: 7pt; }
  .wide th, .wide td { padding: .15rem .22rem; }
  thead { display: table-header-group; } tr { break-inside: avoid; }
}
"""


def build():
    """Return {relative path: text} of everything that is generated."""
    rules = [(n, add_1828_notes(n, strip_comments(read(SRC / "rules" / f"{n}.md")))) for n, _ in CHAPTERS]
    titles = dict(CHAPTERS)
    out = {}

    # chapters
    pages = [(f"{n}.md", as_page(t, titles[n])) for n, t in rules]
    from_root = [(f"rulebook/{p}", t) for p, t in pages]
    notes, _ = notes_source(from_root)
    targets = Targets(pages, "../NOTES.md", notes)
    names = [title for _, title in CHAPTERS]
    for i, (page, text) in enumerate(pages):
        nav = []
        if i:
            nav.append(f"[Previous: {names[i - 1]}]({pages[i - 1][0]})")
        nav.append("[Contents](README.md)")
        if i + 1 < len(pages):
            nav.append(f"[Next: {names[i + 1]}]({pages[i + 1][0]})")
        nav = " | ".join(nav)
        out[f"rulebook/{page}"] = f"{nav}\n\n{targets.link(text, page).strip()}\n\n---\n\n{nav}\n"
    toc = [f"# {BOOK_TITLE}: contents", "", BOOK_INTRO, "",
           "The same text in one file: [RULEBOOK.md](../RULEBOOK.md). "
           f"For printing: [{HTML_NAME}](../{HTML_NAME}). "
           "What was changed and why: [NOTES.md](../NOTES.md).", ""]
    toc += [targets.link(read(SRC / "front-matter.md")).strip(), ""]
    for (page, text), (name, _) in zip(pages, rules):
        if name == VARIANTS:
            toc += ["## Not part of the original rules", ""]
        elif name.startswith("01"):
            toc += ["## The rules", ""]
        inner = headings(text)[1:]
        while [h[0] for h in inner].count(min(h[0] for h in inner)) == 1:
            inner.remove(min(inner))
        toc.append(f"- [{titles[name]}]({page})")
        toc += [f"  - [{t}]({page}#{a})" for n, t, a in inner if n == min(h[0] for h in inner)]
        if name == CHAPTERS[-2][0]:
            toc.append("")
    out["rulebook/README.md"] = "\n".join(toc) + "\n"

    # corrections and notes
    out["NOTES.md"] = Targets(from_root, "NOTES.md", notes).link(notes, "NOTES.md", False)

    # complete file
    body = "\n".join(t for _, t in rules)
    front = f"# {BOOK_TITLE}\n\n{BOOK_INTRO}\n\n{read(SRC / 'front-matter.md')}\n## Contents\n\n@TOC@\n\n"
    skip = len(headings(front))
    whole = front + body
    listed = contents(headings(whole)[skip:])
    whole = Targets([("", whole)], "NOTES.md", notes).link(whole).replace("@TOC@", listed)
    out["RULEBOOK.md"] = whole.strip() + "\n"

    # HTML: complete file with the corrections and notes behind it
    book = front + body + "\n"
    notes_h, _ = notes_source([("", book)])
    notes_h = shift(notes_h, 1)
    both = book + notes_h
    targets = Targets([("", both)], "", both)
    index_fix = {h[2]: b[2] for h, b in zip(headings(notes_h), headings(both)[len(headings(book)):])}
    notes_h = re.sub(r"\(#(n-[^)]+)\)", lambda m: f"(#{index_fix.get(m.group(1), m.group(1))})", notes_h)
    anchors = iter([h[2] for h in headings(both)])
    main = to_html(targets.link(book).split("\n"), anchors)
    tail = to_html(targets.link(notes_h, supplement=False).split("\n"), anchors)
    listed = contents(headings(both)[skip:len(headings(book)) + 1])
    nav = to_html(listed.split("\n"), iter(()))
    main = main.replace("<p>@TOC@</p>", f"<nav>\n{nav}\n</nav>")
    main = main.replace("<h2 id=\"how-to-use", "<h2 class=\"first\" id=\"how-to-use")
    out[HTML_NAME] = (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{html.escape(BOOK_TITLE)}</title>\n<style>{CSS}</style>\n</head>\n<body>\n"
        f'<main>\n{main}\n</main>\n<section class="notes">\n{tail}\n</section>\n</body>\n</html>\n')
    return out


def main():
    files = build()
    (ROOT / "rulebook").mkdir(exist_ok=True)
    for old in (ROOT / "rulebook").glob("*.md"):
        if f"rulebook/{old.name}" not in files:
            old.unlink()
    for name, text in files.items():
        (ROOT / name).write_bytes(text.encode("utf-8"))
    print(f"{len(files)} files written; RULEBOOK.md has {len(files['RULEBOOK.md'].split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
