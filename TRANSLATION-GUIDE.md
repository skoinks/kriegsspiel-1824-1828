# Translation guide

For anyone who translates or edits a part of the rulebook. Not part of the rules.

## Rules

1. **Translate only from the German originals**, which are in the public domain. Do not copy from another English translation; the modern ones are under copyright.
2. **Take every number from the page image**, not from automatic text recognition, which makes many errors in these books. Check each figure, table cell and dice face.
3. **Translate in full.** Every rule, example and explanation, without summarising. Use readable modern English that keeps the meaning; prefer plain words, but keep the author's examples and reasoning.
4. **Keep the original § numbers** as headings, for example `§34 March distances of the troops`, so that every rule can be traced to the original.
5. **Record every change** to what the German says in a numbered note. Correcting a wrong text recognition from the page image is not a change. Fixing a misprint in the original is.
6. Use hyphens, commas or a new sentence, never long dashes.

## When to fix and when to flag

- **Fix** only clear errors in the original with solid evidence: a contradiction inside the book with one obvious solution, a misprint that breaks the book's own pattern, or a point that the 1846 edition settles.
- **Keep as written, and flag** everything doubtful. Put the possible readings in the note.
- **Do not apply historical corrections** to the rules. They belong in Appendix A as optional variants.
- **Do not modernise** the game.
- The Supplement of 1828 changes some rules of 1824. Translate each text as it stands. `build.py` holds the list of notes that point from one to the other.

## Form of a note

Notes are in `source/notes/`, in the file for the part:

```
### N-03-7: Short title
- Where: §34, table, p.34 of the 1824 original (BSB canvas 50)
- Original says: ...
- This edition: ... (or: Kept as written.)
- Why: ...
- Evidence: page, § or edition that shows it
```

Mark the place in the rules with `[N-03-7]`. The build adds the link back to the text.

## Word list

| German | English in this edition | Note |
|---|---|---|
| Zug (of time) | move | Two minutes of real time |
| Zug (of troops) | platoon | Half a company; Halbzug is a half platoon |
| Section | section | |
| der Vertraute | the umpire | Literally "the confidant"; said once, in the Introduction |
| die Spielenden | the players | |
| Partei | side | |
| Truppenzeichen, Steine | blocks | "Ein Stein wird umgekehrt": one block is turned over |
| Auswechselungssteine | exchange blocks | |
| Streifen (Tirailleurstreifen) | strips | One strip is a platoon of skirmishers |
| Pions | pions, small pieces | |
| Würfel No. I-VII | die I-VII | Five dice in 1824, seven in 1828 |
| schwarzer, weisser Kreis | black, white circle | On dice II and up, black is the favoured side, in 1824 and in 1828 |
| zum Rückzuge genöthiget (R) | repulsed (R) | Keep the letters R, G, T |
| geschlagen (G) | beaten (G) | |
| total geschlagen (T) | totally beaten (T) | |
| Gefecht mit der blanken Waffe | close combat | "With cold steel" where it reads naturally |
| Feuergefecht, Feuergewehr | fire fight, firearms | |
| Treffen | line (first line, second line) | Glied is a rank |
| Tirailleurs | skirmishers | Infantry |
| Blänker, Plänker | flankers | Cavalry skirmishers |
| Jäger, Schützen | Jäger, rifles | "In Schützen auflösen": to dissolve into skirmishers |
| Escadron | squadron | |
| Kartätschen | canister | |
| Kugelschuss | round shot | |
| Granaten, Haubitzen | shells, howitzers | |
| Rollschuss, Ricochet | ricochet fire | |
| Bogenschuss | elevated fire | |
| mit dem Tau | by drag rope | The prolonge |
| Schritt (distance) | pace | The scale is 1:8000 |
| Schritt, Trab, Galopp, Carrière (gaits) | walk, trot, gallop, full gallop | |
| Marschweite | march distance | For one move |
| Defilee | defile | |
| Debuschiren | to debouch | To leave a defile |
| Lisière | edge | Of a wood or village |
| Hohlweg | sunken road, hollow way | |
| Chok | shock | Of a cavalry charge |
| Quarree | square | |
| Staffel | echelon | |
| Ausnahmewurf | exception throw | |
| Nothwurf, Nothwürfel | emergency throw, emergency die | |
| Abtheilung | part (of the book), detachment (of troops) | By context |
| Points | points | Units of loss |
| über ... disponiren | to have ... at one's disposal | Not "more than"; see §63 |
| Gesichtskreis | field of view | |
