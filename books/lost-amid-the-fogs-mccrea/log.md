# Lost Amid the Fogs: Sketches of Life in Newfoundland — R. B. McCrea [Robert Barlow McCrea] (1869)

IA: lostamidfogssket00mccr.
Eligibility: checked 2026-12-22 (queue row), re-checked 2026-12-23: unchanged.

## Status
Stage reached: stages 4–6 done (2026-12-23); preflight fails only on `audit`. Next step: the re-transcription check (`notes/workflow.md` §7), then the rendered look and publishing.

## Page map

Scan: 340 leaves, p0000–p0339 (Library of Congress copy, rebound). Offset: arabic page n = leaf n + 26 (p0027 = 1, p0325 = 299);
introduction, roman page n = leaf n + 10 (p0017 = vii, p0025 = xv).

| Leaves | What |
|---|---|
| p0000, p0339 | colour cards |
| p0001, p0338 | covers: library binding, no title |
| p0002–p0003, p0336–p0337 | marbled endpapers (bookplate on p0002) |
| p0004–p0008 | blank |
| p0009 | half title; p0010–p0011 blank |
| p0012 | frontispiece, colour plate, sideways (turn 90° clockwise): “Quiddi Viddi Lake, St. John’s, Newfoundland.” |
| p0013 | title page; p0014 printer’s imprint |
| p0015 | contents (small rule ornament); p0016 blank |
| p0017–p0025 | Introductory, vii–xv; p0026 blank |
| p0027–p0325 | text, pp. 1–299 (printer’s line at the foot of p0325) |
| p0326 | blank |
| p0327–p0330 | publisher’s advertisements, 4 pp. (Sampson Low) |
| p0331–p0335 | blank |

Chapter starts: I p0027, II p0035, III p0056, IV p0067, V p0081, VI p0098, VII p0117, VIII p0131, IX p0149, X p0162, XI p0187,
XII p0208, XIII p0230, XIV p0253, XV p0275, XVI p0295, XVII p0317. All agree with the contents.
There is no list of illustrations, appendix, or index.

Illustration: p0012 only. Ornaments (all others in the book):
- headpiece and decorated initial: p0017, p0027, p0035, p0056, p0067, p0081, p0098, p0117, p0131, p0149, p0162, p0187, p0208, p0230, p0253, p0275, p0295, p0317
- tailpiece: p0025, p0066, p0080, p0097, p0116, p0130, p0148, p0161, p0186, p0229, p0252, p0274, p0294, p0316, p0325

Transcribe: p0009–p0330 without the blanks p0010, p0011, p0016, p0026, p0326. No cover title: use p0013 for `images/cover.jpg`.

### Scan check: PASS

All contact sheets and 15 pages at full size looked at. Page numbers run without a gap or a repeat, no text is cut off,
no page is out of focus, no folding plates or maps.
- The scan is dark (paper mid-grey, about 150 of 255; shadow at the gutter) but the type is sharp. The shadow makes
  `text_widths.py` useless here: it listed 85 leaves. Measured against the local background instead, every full prose
  page has the full measure (about 860 px).
- **A scratch on the scanner glass** appears on many pages at nearly the same place: rectos near the right edge, about y 250–400; versos
  near x 210, about y 1010. Where it touches the text (p0239 after “present,”; p0325 after “proclaim”; p0074 after “bad”; p0314 after “at”) it can look
  like a dash or a comma. It is not print.
- p0172: a blot over the ends of two lines near the foot (“Perhaps”, “if”), still readable. p0109: a stray mark after “gasped”.

## Decisions (stages 4–6, 2026-12-23)

- Contents: the printed contents followed: Introductory and seventeen chapters, each with its title. Chapter XVI has the longer title of its own heading.
- Page p0027: the book's title above Chapter I is a `front` division; the head-piece stands after it, above “# Chapter I.”. The head-piece of p0295, missed by the draft, added.
- Blank leaves p0010, p0011, p0016, p0026, and p0326 have page files.
- Contents page: one paragraph per printed entry, ditto marks as „. Title page: M<sup>c</sup>CREA as printed; “obert” and “arlow” there are pencil, left out.
- The letters on p0029 and p0314 are in the text type at full width: plain paragraphs, not `<blockquote>`.
- The two `###` headings (p0085, p0213) are printed so. “Three Little Wreaths” opens with a quotation mark that closes on p0087.
- Verse: a stanza ends at the foot of p0214 (no `[[cont]]` on p0215); the sentence runs on after the verse on p0071 (`[[cont]]`), not on p0249.
- Misreading corrected: p0214 “sleet-stuff” (a scratch under the t's neighbour made it look like “slept”).
- Printer's errors marked: p0014 balllantyne, p0053 a closing quotation mark too many, p0094 comma for a full stop, p0170 two quotation marks, p0177 “o” for “of”, p0238 vsat, p0249 terrestial, p0299 prevade, p0329 in-including.
- Left as printed: imparted (p0030), siffilated (p0071), coute qui coute (p0154), fledgings (p0301), thimblefull (p0304), oì polloì (p0306), Kennydy (p0291), “Is it of no use?” (p0177).
- `keep_hyphens` p0279 (fishing-settlement, hyphenated elsewhere).
- tess.txt: passage items are running heads, chapter headings, or lines tesseract missed; the pages it says lack words were compared with the scan. Word items: the file is right in all that were seen on crops. 60 places where tesseract and the file differ on a comma, full stop, or colon were looked at: the file is right in all.
- Preflight look lists settled on crops; the closed compounds are printed closed in mid-line. “far far”, “long long”, and “many many” are printed so.
- Period 1861–64: assumed. The book gives December 1861 for the order and “three years sojourn”, and a June departure, without the year.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | preflight PASS: lost-amid-the-fogs-mccrea v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, folios 1, quote-balance 1, verse-joins 3, accents 3, rare-forms 8, serial-commas 5, doubled-words 4, closed-compounds 14, missing-stop 1 — tools@9701d75a3 2026-12-23 | re-transcription 0 errors / 21 pages / 5,501 words (2 differences, 0 fixed) | First publication. |
