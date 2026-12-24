# Women of the Orient — Ross C. Houghton (1877)

IA: womenoforientacc00houg.
Eligibility: re-checked 2026-12-24 (queue row, vetted this week; a web search for a text or reprint found none; HathiTrust has page images only).

## Status
Stage (c): preflight PASS, re-transcription check done, rendered look. Next: publish.

## Page map
See scan-check.md.

## Decisions
- **Edition**: the title page (Cranston and Stowe, Cincinnati; Hunt & Eaton, New York) has no date; the copyright is 1877, by Hitchcock & Walden. `year` is 1877 (the year of the text and preface), and `edition_statement` says that this is a later, undated printing. No dates are given for the author (none checked).
- **Collection**: JATSI 44. `period` 1873–74 from the preface; dates in the text agree (Foochow, October 1873; Mela at Allahabad, January 1874; Beyroot, spring 1874).
- **Divisions**: the book’s title above Chapter I is a `front` division (JSON only), as in *A World-Pilgrimage*; frontispiece p0008-1 goes to the title page.
- **Contents**: every chapter with its printed title (`toc.subtitles: all`), 25 entries plus title page, dedication, and preface, exactly the printed contents. Hyphenated words in the titles (printed in capitals at the chapters) have the capitals of the printed contents. Sections inside chapters (`##`) are not in the printed contents and are not added.
- **Chapter titles** are printed in italic capitals: typed plain in upper and lower case, all alike.
- **Quotations**: smaller type (line pitch about 36 px against 47) is `<blockquote>`. 20 pages wholly in small type had been drafted as body text and were set as quotations; every paragraph’s pitch was measured from the tesseract lines, and no mismatch is left.
- **Bill of fare** (p. 166): two `<verse>` lists with centred headings, between two parts of the quotation; the two printed columns follow each other.
- “The Girls’ Classic” (p. 88) and the tea ballad’s title (p. 355) are centred lines, not section headings. “Wedding Procession,” (p. 154) is a heading in the middle of a sentence, kept as printed.
- **Worn plates**: a letter or stop with no trace on the page is `[[supplied]]` (15 places), not `[[corr]]`. The kind of mark is a guess in three lines of the ballad (p. 356 “high,” and “fisherman’s;”, p. 358 “songs;”). A stop before a lower-case word at a line end (“officials”, “Mountains”, “witnessed”) is read as a comma whose tail did not print.
- **Printer’s errors**: `[[corr]]` for unmistakable ones only. Left as printed: hinderance, pantaletts, objectional, extravagancies, outmost, créme, à lá, and the accents and spellings that vary (Menu/Mēnu, dák/dāk/Dak, pán/pān, Brahmos/Brahmôs, Tal/Tál); all accented words were seen on crops.
- Compounds closed up in mid-line (countrywomen, seaport, wayside, barefoot, godown, and others) are so printed; “every-where” restored at two line ends (pp. 82, 329), as the book prints it in every other place. No `keep_hyphens`.
- Page numbers misread by the draft from worn figures (pp. 76, 99, 299, 355, 419) corrected.
- **Known limit of the compiler**: at four page turns (pp. 141/142, 275/276, 326/327, 466/467) a paragraph of a quotation goes on after a sentence that ends the page; the compiler starts a new paragraph there. Nothing in the markup can say otherwise.
- Captions as printed under the pictures; the list of illustrations differs slightly (Shintoo/Shinto; “Inner Court”/“Interior Court”). “Tea-House in Yeddo” has no stop in print.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-24 | Opus | all text leaves | 33.44 | no refusals |
| check | 2026-12-24 | Opus | 21 | 2.36 | 2 differences, 0 errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | preflight PASS: women-of-the-orient-houghton v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, verse-joins 2, accents 10, rare-forms 2, serial-commas 3, closed-compounds 14, missing-stop 2 — tools@e9e6fbcef 2026-12-24 | re-transcription 0 errors / 21 pages / 6,190 words (2 differences, 0 fixed) | First publication. |

## Known issues

- At four page turns inside quotations (pp. 141/142, 275/276, 326/327, 466/467) the page ends a sentence and the paragraph goes on; the editions start a new paragraph there (the compiler cannot tell).
- Rendered look (Opus subagent, 2026-12-24): four small fixes (one more `[[supplied]]`, three `[[corr]]`).
