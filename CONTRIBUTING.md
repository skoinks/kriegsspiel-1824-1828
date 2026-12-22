# Contributing

Corrections are welcome, above all from people who read German.

## Reporting a mistake

Open an issue with:

1. the place: § number, or section and item for the Supplement of 1828 (for example VII.40),
2. what this edition says,
3. what the German says, quoted, with the page number of the original. The [README](README.md#sources) links to the scans.

**A correction to the rules must cite the German original.** Another English translation, a memory of how a club plays it, or an opinion of what would play better is not enough. Please do not paste text from an English translation that is under copyright.

If the German itself looks wrong or can be read in two ways, say so. That becomes a note, not a silent change.

## What may be changed

- **Translation mistakes:** fixed in the text and named in the changelog. They need no note, because the original was right.
- **Errors in the original:** fixed only when the evidence is solid, and always with a note. Otherwise the text stays as printed and the note lists the possible readings.
- **Better game rules or better history:** only as an optional variant in Appendix A, with sources.

[TRANSLATION-GUIDE.md](TRANSLATION-GUIDE.md) has the editorial rules, the word list and the form of a note.

## Licence of contributions

What you contribute is published under the licence of this repository, [CC BY-SA 4.0](LICENSE). Send only what is your own work or free to use this way.

## Building the files

Edit only the files in `source/`. The rest is made from them:

| Edit this | To change this |
|---|---|
| `source/rules/*.md` | the rules and Appendix A |
| `source/notes/*.md` | `NOTES.md` |
| `source/front-matter.md` | "How to use this edition" |

Then run, with Python 3.8 or later and nothing else installed:

```
python build.py
python check.py
```

`build.py` writes `RULEBOOK.md`, `NOTES.md`, the chapters in `rulebook/` and `kriegsspiel-rulebook.html`. `check.py` looks for dead links, marks without a note, uneven tables and files that were edited by hand. Commit the source and the built files together.

Some conventions in the source:

- Comments such as `<!-- p.34 -->` give the page of the original. They do not appear in the built files.
- Write marks as `[N-03-6]` and section numbers as `§34`. The build turns them into links.
- A backslash at the end of a line makes a line break.
- Use plain hyphens only, no long dashes.
