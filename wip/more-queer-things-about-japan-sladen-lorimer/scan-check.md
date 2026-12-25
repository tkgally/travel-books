# Scan check: More Queer Things about Japan (Peace Edition, 1905)

IA `morequeerthingsa00sladrich`, checked 2026-12-25 (Opus subagent).

**Verdict: PASS, with three leaves taken from another copy.** One text page (p. 138) and one double plate
(pp. 158–159) were not photographed. Both are now in the pages folder as `p0235a`, `p0267a`, `p0267b`.

## What was done

- All 17 contact sheets looked at; printed page numbers followed from i to 484 (Tesseract read the number on all
  numbered leaves but 33; those were followed on the sheets).
- Last line of each numbered page and first line of the next read by Tesseract and compared, pp. 3–483: the only break is
  p. 137 to p. 139. Not compared this way: the front matter (followed by page number on the sheets only).
- About 25 leaves read or looked at in full size (front matter, small-type notes, tables, old spelling, plates).
- `text_widths.py --leaves 90-640`: 23 leaves listed, all plate backs, part titles, blanks or short pages, by the sheets. No cropped text block.
- jp2 files: 650, none under 60 KB.
- The 24 plates in the List of Illustrations are all accounted for, at the places it gives.

## Leaves taken from the other copy

From `morequeerthingsa00slad` (first edition, 1904; University of California, 400 ppi), saved at 1800 px, grey. Its paper is lighter than
the main scan's.

| File | IA page | What |
|---|---|---|
| `p0235a` | n223 | p. 138, text. In this scan p0235 is p. 137 and the plate (p0236–p0237) follows at once; p. 139 (p0239) begins in mid-sentence. **Not in the queue note.** |
| `p0267a` | n257 | plate "Napoleon burning", left half |
| `p0267b` | n258 | the same, right half, "the British Ambassador." |

- p. 138: the join is right on both sides ("Japanese windows." / "The non-Japanese features"; "Moscow is a lofty" / "mediæval fortress").
  Compared by eye with p. 138 in another copy of the Peace Edition, Cornell `cu31924023496510` n233: same words and line breaks.
- The plate is the same one: p0267 (the back of the left half) shows the same picture, "To back on p. 158" and the caption, reversed.
- `book.json` `source.extra_leaves`: the three files above with these n numbers. Say so in `notes_on_text`.
- If the Drive parts were packed before these files existed, add them with `drive_cache.py pack … --append`.

## IA's viewer numbering: links would be one page off

- There is no image for leaf 0 (files run 0001–0646 and 0648–0651; there is no 0647). IA's viewer page n0 is p0001, n6 is p0007,
  n299 is p0300 (compared by image): **viewer n = leaf − 1**.
- `leaves.json` has `hidden_leaves` [648, 649, 650, 651] (colour cards and white cards). The viewer has no n648.
- With that list alone the site's links would be one page too far. In `book.json` use
  `"hidden_leaves": [0, 647, 648, 649, 650, 651]` (0 checked against `render_html.py`'s sum: p0300 gives n299).

## Is the type safely readable?

Yes. Large, sharp type, clear also in the footnotes and small-type lists. The paper is grey and the inner margin darker,
but no text is lost at the gutter or the outer edges in the leaves looked at. Watch:

- p0099 (p. 29): a turned-down corner hides the T of the running head only.
- p0601 (p. 447): text close to the left edge, whole. p0624 (p. 466): page number close to the bottom edge, whole.
- Library stamps and perforations ("UNIV. OF CALIFORNIA") on some leaves, touching a few plate captions (p0143, p0250, p0273, p0319, p0327)
  and a running head (p0191). Captions can be read; check them with the List of Illustrations.
- Two notes marked 1 on p0444 (p. 302): a note to a note. A footnote runs over from p. 24 to p. 25.
- Tables: p0038–p0040, p0407, p0458. Label with stepped lines: p0530. Old spelling (u/v, i/j) in Part III.

## Page map

| Leaves | What |
|---|---|
| p0001 | front cover, title in a panel |
| p0002–p0004 | bookplate; blank; IA's notice |
| p0005 | half-title with summary of the contents |
| p0006 | note on the letters of Will Adams |
| p0007 | **title page** |
| p0008 | dedication |
| p0009–p0011 | contents (p0012 blank) |
| p0013–p0014 | list of illustrations |
| p0015–p0018 | Preface to the Peace Edition |
| p0019–p0043 | The War at a Glance, pp. i–xviii, then xviiia–xviiig (newspaper tables from p0036; Peace Terms p0041) (p0044 blank) |
| p0045–p0052 | Introduction, Part I, pp. xix–xxvi |
| p0053–p0066 | Introduction, Part II, on the letters of Will Adams, pp. xxvii–xl |
| p0071 | Part I title, Japan from a Woman's Point of View (p. 1); p0072 Author's Note |
| p0231 | Part II title, A Japanese History of Napoleon (p. 133); p0230, p0232 blank |
| p0341 | Part III title, the letters of William Adams (p. 207); p0342 blank |
| p0459 | Part IV title, Japan from a Man's Point of View (p. 317); p0460 blank |
| p0611 | Appendix title, The Yoshiwara from Within (p. 457); p0610, p0612 blank |
| p0617–p0642 | Appendix text, pp. 459–484; the book ends on p0642 with the printer's line |
| p0643–p0646 | blank; library slip; end-paper; back cover |
| p0648–p0651 | colour and white cards (hidden) |

No index and no advertisements.

Chapter starts (leaf = printed page):

- Part I: 1 p0073 = 3; 2 p0081 = 11; 3 p0089 = 19; 4 p0098 = 28; 5 p0110 = 36; 6 p0120 = 42; 7 p0127 = 49; 8 p0139 = 57; 9 p0151 = 65;
  10 p0160 = 74; 11 p0166 = 80; 12 p0179 = 89; 13 p0187 = 97; 14 p0199 = 105; 15 p0207 = 113; 16 p0219 = 121 (ends p0229).
- Part II: editor's note p0233 = 135; translator's note p0241 = 141; Japanese author's preface p0242 = 142; 1 p0243 = 143; 2 p0256 = 152;
  3 p0302 = 176; 4 p0306 = 180; 5 p0322 = 192; note on Aristotle p0332 = 198; 6 p0334 = 200; corrections of proper names p0338–p0340 = 204–206.
- Part III: introduction p0343 = 209; Letter I p0347 = 213; II p0368 = 234; III p0379 = 245; IV p0388 = 254 (introduction and Saris's narrative);
  Adams's own Letter IV p0408 = 270 (Saris's journey put in from p0410, Adams's letter continued p0424); Appendix to IV p0436 = 294;
  V p0440 = 298; Observations p0443 = 301; VI p0448 = 306; Conclusion p0454 = 312.
- Part IV: 1 p0461 = 319 (the printed contents say 318); 2 p0486 = 340; 3 p0500 = 354; 4 p0518 = 368; 5 p0535 = 381; 6 p0549 = 395;
  7 p0562 = 408; 8 p0576 = 422; 9 p0588 = 434; 10 p0592 = 438; 11 p0601 = 447.

## Plates

Each is one picture across two facing leaves. The leaf before and the leaf after are the blank backs, with the picture showing through:
leave them out of the draft and give them blank page files. Exception: the back before p0236 was not photographed.
"To back on p. N" is printed above each half.

| Leaves | Pages | Caption, left / right |
|---|---|---|
| p0068–p0069 | xl–1 | Fujisawa. / Yoshiwara. |
| p0106–p0107 | 34–35 | A Japanese husband of / the good old days. |
| p0116–p0117 | 40–41 | Behind / the Shoji. |
| p0134–p0135 | 54–55 | Ishi Gakuchi: The meeting of two servants. / Ishi Gakuchi. |
| p0142–p0143 | 58–59 | Kikushi— / A riksha boys' teahouse. |
| p0174–p0175 | 86–87 | Oiso. / Hiratsuka. |
| p0196–p0197 | 104–105 | A lover and / his lass in Japan |
| p0210–p0211 | 114–115 | Yokaichi: The entrance to a temple. / Kuwana. |
| p0236–p0237 | 138–139 | Drill on / the Rhine. |
| p0250–p0251 | 148–149 | Marriage of Josephine / and Napoleon. (labels: Josephine. Josephine's Maid. / The Go-betweens. Napoleon.) |
| p0258–p0259 | 152–153 | Napoleon going to be / killed by assassins. |
| p0267a–p0267b | 158–159 | Napoleon burning / the British Ambassador. (other copy; backs p0267, p0268) |
| p0272–p0273 | 160–161 | The Coronation of / Napoleon at Paris. (seven labels in English naming the persons) |
| p0282–p0283 | 166–167 | Napoleon's attack on Moscow— / the artist has put the French inside and the Russians outside. |
| p0290–p0291 | 170–171 | English soldiers guarding / Napoleon at St Helena. |
| p0298–p0299 | 174–175 | Napoleon's funeral / at Paris. |
| p0318–p0319 | 190–191 | Charles XII. of Sweden pursued by / Peter the Great of Russia. |
| p0326–p0327 | 194–195 | Diogenes rebuking Alexander the Great / for getting between him and the sun. |
| p0392–p0393 | 256–257 | Mishima. / Mishima. |
| p0420–p0421 | 280–281 | Totsuka. Travelling in Japan in / Hosogayo. Will Adams's day. |
| p0466–p0467 | 322–323 | Toyama / Samurai in the olden time. |
| p0512–p0513 | 364–365 | Fuji-San. / Fuji-San. |
| p0520–p0521 | 368–369 | Yedo— / now called Tokyo. |
| p0614–p0615 | 458–459 | A lady of the / Yoshiwara. |

Most plates stand in the middle of a sentence. The drawing runs into the fold, so a narrow strip there may be missing or shadowed when
the halves are joined.

## Printed page offset (leaf − page)

Roman: i–xviii +18; xviiia–g are p0037–p0043; xix–xl +26. Arabic: 1–34 +70; 35–40 +74; 41–54 +78; 55–58 +82; 59–86 +86; 87–104 +90;
105–114 +94; 115–137 +98; 138 = p0235a; 139–148 +100; 149–152 +104; 153–158 +108; 159–160 +110; 161–166 +114; 167–170 +118; 171–174 +122;
175–190 +126; 191–194 +130; 195–256 +134; 257–280 +138; 281–322 +142; 323–364 +146; 365–368 +150; 369–458 +154; 459–484 +158.

## Cover picture

p0001, the front cover: title and both authors clearly readable in the panel. No need for the title page.
