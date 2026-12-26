# More Queer Things about Japan — Douglas Sladen and Norma Lorimer (1905)

IA: morequeerthingsa00sladrich (University of California Libraries). JATSI 192. Scan check, page map, page offsets, plates and the leaves
taken from another copy: `scan-check.md`. Eligibility: queue row.

## Status
Stage reached: structure pass, spot-read, crops, and metadata done (2026-12-25). Next step: re-transcription check
(`tools/quality_audit.py`), a rendered look, then publish. Also open: `source.json` has one Drive part without a `drive_id` (the appended
leaves): preflight `source` fails until it is uploaded and recorded.

## Page map
See `scan-check.md`.

## Decisions
- Pictures: the 24 double-page plates are one picture each, on the first of the two leaves (the second leaf's page file is empty); straightened on the
  frame, the halves scaled to the same height, captions cropped out and joined in one `[[caption]]`; the names printed over or in the
  Marriage and the Coronation are inside the crop and a second caption line. A strip at the fold is lost. “To back on p. N” left out. On the ten line drawings
  the grey paper and the text showing through were cleared by levels; the ten Hokusai views and the four colour prints keep their tint and the library's
  perforation. No ornaments in the book. Cover: p0001.
- Alt texts say what the picture shows; the wrong name “Peter III.” and the like are the book's.
- Contents: four parts with their chapters, and the Appendix. Part II chapters I–III have no titles in print: `toc_title` from the printed contents.
  “A Few Corrections …” is a chapter of Part II (not in the printed contents). Part III: `toc_title`s after the printed contents.
- The Appendix's half-title (p0611) is its heading; the same title repeated over the text (p0617) is left out.
- The War at a Glance is one division (years `##`, months `###`); the running heads “Japanese and Russian Losses” and “Mistakes in Proper Names”
  and the second “List of Illustrations” were typed as headings: removed.
- p0040: the bracket “sunk or captuerd” for three lines is typed once, on the middle line. p0458: the bracket “English” once; the “1” over the brace
  has no note in print and is a plain superscript.
- p0444: the note to the note (Soronogo) is a paragraph of the same note. p0449: the text prints note mark 2, the note is 1: typed 1 in both.
- Opening quotation marks repeated at page tops in a long quotation (pp. xxix–xxxiii) left out.
- Will Adams's, Saris's, and Cock's texts: nothing corrected, also where a word looks misprinted (bym, be for he, the for they, extroardinary). In the
  modern text around them: [[corr]] “salues” (p. xxxiv; the same letter has “slaues” on p. 231), “Febraury” (p. 304, Rundle's note).
- Other printer's errors marked: resulting (p. v, stop), captuerd, “taught a home”, hodling, alway, Achipelago, butchers (apostrophe).
- Left as printed: Ise/Isé, saké/sakè, Také/Takè, Frejus/Frèjus, crepe/crêpe, kuramaya/kurumaya, Tentoura/Tintoura, Qamamoto, unasperated, “On to the night”,
  “of the 13th” (p. 170), “65,000 … reduced to 250,000”, River Song, dates out of order in April 1905.
- The contents page prints “Yoshio Markino” (not “Marking”, as the queue note says).
- Norma Lorimer's dates: Wikipedia; Sladen's and the period 1889–90: the first volume.
- Spot-read: every page read through once for sense; every page compared word by word with tesseract, and the differences that were not plain OCR noise
  settled on crops; front matter, tables, small-type pages, half-titles, and plates looked at on the scan. All tess.txt passages are running heads or
  lines tesseract missed; no word item was a misreading.

## Known issues
None.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | preflight PASS: more-queer-things-about-japan-sladen-lorimer v1 — 0 to fix, 0 waived; to look at: hyphen-joins 7, joins 1, quote-balance 1, image-splits-open 1, contents 42, accents 13, rare-forms 133, serial-commas 2, doubled-words 9, closed-compounds 10 — tools@2bc812dbe 2026-12-25 | re-transcription 0 errors / 21 pages / 5,038 words (0 differences, 0 fixed) | First publication. |
| 2 | 2026-12-26 | preflight PASS: more-queer-things-about-japan-sladen-lorimer v2 — 0 to fix, 0 waived; to look at: hyphen-joins 7, joins 1, quote-balance 1, image-splits-open 1, contents 42, accents 13, rare-forms 132, serial-commas 2, doubled-words 9, closed-compounds 10 — tools@1ebf0139a 2026-12-26 | as before (text unchanged except listed fixes) | Added a note on the copyright term; the text is unchanged. |
