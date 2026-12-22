# Kriegsspiel 1824/1828: a corrected translation

![Kriegsspiel 1824/1828, a corrected English translation of the Prussian war game. On the right, troop blocks drawn on Plate II of the book of 1824: three battalions with skirmishers in front, three with skirmishers between them, and eight squadrons in line.](images/cover.png)

An English translation of the Prussian war game of 1824, with the changes that Berlin officers published in 1828, made from the German originals. Clear errors in the originals are fixed, and every fix is marked in the text and explained.

> **Status:** version 0.1.0, the first one. The translation was made with the help of AI and has not been reviewed by a German-speaking expert, so expect mistakes and please [report them](#reporting-a-mistake). See also [How far it has been checked](#how-far-it-has-been-checked).

## What the game is

*Kriegsspiel* ("war game") was published in Berlin in 1824 by Lieutenant B. von Reisswitz of the Prussian Guard Artillery. Two sides move blocks that stand for battalions, squadrons and batteries on a map at a scale of 1:8000. Each move is two minutes of real time. The players do not see everything on the field: an umpire takes their written orders, shows each side only what it would see, and uses special dice to decide fire and close combat. The King of Prussia ordered its use in the regiments of the army.

In 1828 a group of officers in Berlin, after two winters of work, published a supplement that changed the combat rules and replaced the dice. This edition has both.

## How to start reading

- **On GitHub, chapter by chapter:** [contents page](rulebook/README.md).
- **Everything in one file:** [RULEBOOK.md](RULEBOOK.md).
- **To print, or to read offline:** download [kriegsspiel-rulebook.html](kriegsspiel-rulebook.html) and open it in a browser. It prints on A4 or Letter and includes the corrections and notes.

If you are new to the game, read the [Introduction](rulebook/01-preface-and-introduction.md#introduction) first. It is Reisswitz's own overview of a whole game, with no tables. Then read Parts I and II, and after that the Supplement of 1828 (Part III). Where the Supplement changes an older rule, the Supplement counts; a line under the older rule tells you where to look.

You will need your own map, blocks and dice. The faces of the dice are printed in the book as tables: [the five dice of 1824](rulebook/02-part-1-description.md#plate-iii-tab-iii-the-dice-figs-50-54) and [the seven dice of 1828](rulebook/11-supplement-1828-dice-plate.md#the-plate-of-the-dice).

## What is in this repository

| File or folder | What it is |
|---|---|
| [rulebook/](rulebook/README.md) | The rules, one file per chapter |
| [RULEBOOK.md](RULEBOOK.md) | The same rules in one file |
| [kriegsspiel-rulebook.html](kriegsspiel-rulebook.html) | The same rules, corrections and notes, for printing |
| [NOTES.md](NOTES.md) | Every change and every doubtful point, with the reason and the evidence |
| [Appendix A](rulebook/appendix-a-optional-variants.md) | Optional variants. Not part of the original rules |
| [CHANGELOG.md](CHANGELOG.md) | What changed between versions of this edition |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to report or correct a mistake, and how to build the files |
| [TRANSLATION-GUIDE.md](TRANSLATION-GUIDE.md) | Rules and word list for translators |
| [LICENSE](LICENSE) | The licence, CC BY-SA 4.0 |
| [source/](source) | The text the rulebook and the notes are built from |

## What was changed, and what was not

**Changed in the text.** Ten places, all listed at the top of the [corrections and notes](NOTES.md#index-of-the-notes): misprints, wrong cross-references, two table headings that were swapped, a missing unit, one overlapping range band and one points value that no other figure in the rules agrees with. The author's own list of printing errors is applied as well.

**Not changed.**

- Doubtful points are left as printed. They are marked, and the notes give the possible readings.
- The game is not modernised. Points, blocks, dice, moves and paces are Reisswitz's.
- Where period regulations or modern research suggest that a number is historically off (for example, musketry that kills far too fast), the correction is offered only as an optional variant in Appendix A.
- The 1824 rules are kept in full, also where 1828 replaces them.

**Left out.** The dedication, the original's own list of contents, and the drawings on the plates. The plates are described in words, and their tables and captions are given in full. The Introduction mentions a worked example of a manoeuvre; the copy used here does not contain one.

### How the marks work

A mark such as `[N-03-6]` stands wherever this edition corrects or flags the original. Click it to read the note: what the German says, what was done, why, and on what evidence. Each note has a link back to its place in the text. The first number is the part of the book and the second a running number.

## How far it has been checked

- The translator's notes record that the text, figures and tables were read from page images, not only from automatic text recognition. A later proofreading of the whole English text went back to the page images only for single pages.
- The dice plate of 1824 is known only from a low-resolution scan. Digits that could not be read with confidence carry a question mark in the tables, with the other possible readings in note N-02-9. The dice plate of 1828 is sharp.
- The wording is this edition's own, made from the German. An earlier English edition was compared with the German while looking for errors in the numbers; none of its text is used here.
- No German-speaking expert has reviewed the translation yet. If you are one, your corrections are very welcome.
- Some points need a decision or better evidence. They are listed under [open points](NOTES.md#open-points-without-a-mark).

## Sources

All three books are in the public domain and can be read online.

| Book | Copies used |
|---|---|
| B. von Reisswitz, *Anleitung zur Darstellung militairischer Manöver mit dem Apparat des Kriegs-Spieles*, Berlin 1824 | Bavarian State Library (BSB) [bsb11766125](https://www.digitale-sammlungen.de/en/view/bsb11766125), sharp but without the plates; archive.org [reisswitz-1824](https://archive.org/details/reisswitz-1824), with the plates |
| *Supplement zu den bisherigen Kriegsspiel-Regeln*, Berlin 1828 | BSB [bsb11712429](https://www.digitale-sammlungen.de/en/view/bsb11712429) |
| *Anleitung zur Darstellung militairischer Manöver mit dem Apparat des Kriegs-Spiels*, Berlin 1846. Used only to settle points | ETH Zurich, e-rara [21489153](https://www.e-rara.ch/zut/content/titleinfo/21489153) |

The sources for the variants are listed at the end of Appendix A. The scans themselves are not in this repository, except for the picture at the top of this page, a detail of Plate II from the archive.org copy.

## Reporting a mistake

[Open an issue](https://github.com/skoinks/kriegsspiel-1824-1828/issues). Say where it is (the § number is enough), what this edition says, and what the German says, with the page. [CONTRIBUTING.md](CONTRIBUTING.md) has the details.

## Licence

[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The full text is in [LICENSE](LICENSE). It covers everything in this repository: the translation, the notes, the variants and the scripts.

You may copy, print, change and sell it, as long as you:

- name the source, "Kriegsspiel 1824/1828: a corrected translation", with a link to this repository and to the licence,
- say what you changed,
- publish changed versions under this same licence.

The German originals of 1824, 1828 and 1846 are in the public domain and free for anyone to use.
