# Scan check: Life in Tuscany (lifeintuscanymabel00crawrich), 2026-12-24

**Verdict: PASS.** Complete, in order, in focus, nothing cut off or hidden.

**Action needed: `source.hidden_leaves` in `book.json` must be `[0, 376, 377, 378, 379]`.** `leaves.json` gives only
376–379, because the scan has no image or scandata entry for leaf 0. IA's viewer is one behind our file numbers
(page `n<N>` = `p<N+1>`): compared by eye for n0/p0001, n12/p0013, n25/p0026 (p. 2), n200/p0201 (p. 177),
n362/p0363 (p. 339), n373/p0374. Without the 0 every scan link is one page off.

## What was checked
- All 10 contact sheets. At full size: p0013, p0015, p0017–p0021, p0023, p0025, p0058, p0062, p0070, p0119, p0164, p0187,
  p0218, p0306, p0310, p0362, p0363; lower halves of p0061, p0205, p0206, p0326.
- Printed page numbers read on the images of every page from 2 to 339 (p0026–p0363): no gap, repeat or disorder. The 12
  chapter-opening pages have no number; each follows on from the page before and into the page after.
- Front matter: Introduction pp. [vii], viii, ix, x runs on across each turn. The Note to the American Edition (unnumbered)
  is complete on one page.
- `text_widths.py --leaves 13-370` lists p0013, p0015, p0017, and p0119: display pages, a slightly smaller measure on
  p. [vii], and a four-line chapter end. None is cropped.
- Edges and feet, measured on p0013–p0363 and looked at on the sheets: the narrowest side margins are about 36 px of a
  1,085 px width (p0187, p0218: both seen whole at full size); no last line is cut. The mark at the foot of p0326 is a speck below the text.
- jp2 files: the smallest is 526 KB; no empty ones. There is no leaf 375 in the archive or in scandata: it falls
  between the back cover and the colour cards, so no page of the book is lost.
- Pale leaves: ink measured on every text leaf. The palest (p0070, p0164, p0310, p0058) were read at full size and are legible.

## Difficulty of the print
Not difficult: large, clear type, one column, few footnotes (marked *). Points to watch:
- On paler pages (p0070, p0058, p0310) the bar of “e” is thin, so “the” can look like “thc”.
- p0062 (p. 38), line 16: a smudge over “sporting”, still readable.
- p0025 (p. 1): the dash after “mineral” at the line end stands out past the margin and is longer and thinner than the
  book's hyphens; it may be added by hand. “mineral- | waters”: settle at the spot-read.
- Many specks near letters and in margins (p0021 above “the” and under “On”; p0015 after “DAUGHTER.”; p0020 after “M. S. C.”): not punctuation.
- p0205 and p0206 (pp. 181–182): a grey smudge at the foot, touching “their” on p. 182, readable.
- Signature numbers at the foot of some pages (2 on p. 17, 12 on p. 177, 22 on p. 337): not text.
- American spelling (“favorable”, “neighboring”, “traveler”): as printed.

## Page map
Offset: **leaf = printed page + 24** (p. 1 = p0025, p. 339 = p0363).

| Leaves | What |
|---|---|
| p0001 | front cover, plain dark library cloth, no title |
| p0002–p0010 | blank |
| p0011 | half-title “LIFE IN TUSCANY.” |
| p0012 | blank |
| p0013 | title page |
| p0014 | blank (handwritten shelf mark DG734 C7) |
| p0015 | dedication |
| p0016 | blank |
| p0017–p0020 | Introduction, pp. [vii]–x, signed “M. S. C.”, “Crawfordsburn, March 23d.” |
| p0021 | Note to the American Edition |
| p0022 | blank |
| p0023 | Contents |
| p0024 | blank |
| p0025–p0363 | text, pp. 1–339 |
| p0364–p0371 | blank (p0366 has a stray “16” at the foot, not part of the text) |
| p0372–p0373 | library date slip, barcode |
| p0374 | back cover |
| p0376–p0379 | colour and white cards |

Chapters (titles as in the Contents; the page numbers given there agree with the text):

| Chapter | Title | Printed page | Leaf |
|---|---|---|---|
| I | Baths of Monte Catini | 1 | p0025 |
| II | Viareggio | 19 | p0043 |
| III | Lucca, and the Baths of Lucca | 42 | p0066 |
| IV | A Pisan Carnival | 80 | p0104 |
| V | Florentine Scenes and Amusements | 96 | p0120 |
| VI | Society | 116 | p0140 |
| VII | The Peasant | 153 | p0177 |
| VIII | Manners and Incidents | 191 | p0215 |
| IX | Religion | 251 | p0275 |
| X | Compagnia della Misericordia | 282 | p0306 |
| XI | Galileo and Michael Angelo | 301 | p0325 |
| XII | The Late Revolution | 313 | p0337 |

- p0025 prints the book's title “LIFE IN TUSCANY.” above “CHAPTER I.”
- Chapter X's title carries a footnote mark (* Brotherhood of Mercy.).
- Running heads: “LIFE IN TUSCANY.” on left pages, the chapter title on right pages; in Chapter III “LUCCA.” to p. 51,
  then “THE BATHS OF LUCCA.” from p. 53 (no heading in the text there).

## Pictures
No plates, maps or illustrations. Printer's ornaments only:
- head-piece and decorated initial at all 12 chapter openings (leaves in the table above);
- tail-pieces: p0042, p0103, p0119, p0139, p0176, p0214, p0324.

## Advertisements
None.

## Leaves to leave out
p0001–p0012, p0014, p0016, p0022, p0024 (cover, blanks, and half-title), and p0364–p0379.

## Cover picture
**p0013, the title page.** The front cover is a plain library binding with no title.

## Errata list
None.

## Title page, exact wording (p0013)
LIFE IN TUSCANY. / BY / MABEL SHARMAN CRAWFORD. / FROM THE LONDON EDITION. / NEW-YORK: / SHELDON AND COMPANY, 115 NASSAU STREET. / 1859.
