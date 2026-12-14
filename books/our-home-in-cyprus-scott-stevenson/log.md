# Our Home in Cyprus — Mrs. Scott-Stevenson (1880)

IA: ourhomeincyprus0000stev (Claremont School of Theology copy, second edition 1880; 420 leaves, p0000–p0419). Drive folder 1ptp3iLL7zDB-ITZfX0GFt0EVFWs49FwE (25 parts).
Eligibility: re-checked 2026-11-29: web search finds only a Kessinger print-on-demand facsimile and a scan at the Sylvia Ioannou Foundation; no reading text, no real reprint (queue row).

## Status
Published v1 2026-11-29. Rendered look (Opus subagent): appendix contents and the name lists set as `<verse>` after it (justified paragraphs before); no overflow at 390 px, no leftover markup.

## Page map
p0000, p0419 colour cards (hidden) · p0001 front cover (no title: barcode label only) · p0002 inside cover, bookplate · p0003–p0005 endpapers, blanks · p0006 frontispiece “Cyprus: The Site of Ancient Paphos” (sideways) · p0007 title · p0008 verso (ornament, library stamp) · p0009 dedication · p0010 blank · p0011–p0017 Introduction (letter to her mother, Kyrenia, 1879) · p0018 blank · p0019–p0029 Contents · p0030 blank · p0031 List of Illustrations · p0032 blank · no half-title.
Text pp. 1–332: p. 1 = p0033 (offset +32 to p. 8; +34 pp. 9–60; +36 pp. 61–94; +38 pp. 95–110; +40 pp. 111–196; +42 pp. 197–276; +44 pp. 277–282; +46 pp. 283–332).
Chapters (leaf): I 33, II 49, III 61, IV 71, V 82, VI 100, VII 108, VIII 117, IX 130, X 140, XI 159, XII 171, XIII 181, XIV 190, XV 202, XVI 216, XVII 228, XVIII 236, XIX 254, XX 269, XXI 280, XXII 293, XXIII 305, XXIV 318, XXV 337, XXVI 344.
Appendix p0365–p0378 (pp. 319–332: title, blank, its own contents, blank, text). Advertisements p0379–p0414. p0415–p0418 endpapers, pocket, back cover.
Plates (picture leaf; blank leaf before): p0006 frontispiece, p0042 Bazaar at Larnaca, p0096 Ancient tomb / English tombs, St. Lazarus (two engravings), p0132 Kyrenia, p0150 Kythrea and Mount Pentadactylon, p0238 Nicosia, p0320 S.W. Gate of Famagusta, p0328 Harbour of Famagusta. Most sideways.
**Map:** the title page says “With Illustrations and a Map”; no map, stub or fold in the scan, and the List of Illustrations lists none. Published without it (Tom, 2026-11-22: a missing map alone does not fail a book); said in `notes_on_text`.
Marks left out: Beirut Literary Society stamp, pencilled call number and handwritten “Esme” on the title page; pencil and accession stamp on the dedication; USC library stamps at the feet of p0008, p0139, p0161, p0414; a pen hook on p0208.
Type: chapter summaries in small type, two-line drop capitals; footnotes (asterisks: p0012, p0197, p0352, p0365 …); verse p0188–p0189; Turkish proverbs p0135; small-type quotation p0070; gravestone inscriptions in small capitals with superscripts (p0246, p0251); appendix tables (p0374, p0376–p0378). No Greek type, no errata list, no tissue guards.
Scan check: all 11 sheets and 12 leaves at full size (Opus subagent, 2026-11-29); frontispiece, title page and Chapter I opened by the session: good. Cover: no title, so `images/cover.jpg` is the title page.

## Decisions
- Draft refused by the output filter on 19 pages, done by `ocr_fallback.py`: p0114, p0143, p0183–p0186, p0240–p0242, p0277, p0278, p0308, p0311, p0312, p0323, p0346, p0350, p0351, p0361 (audit them).
- p0315 “remains ot an”: printed “ot” → `[[corr ot|of]]` (crop).
- Structure: `# Our Home in Cyprus.` above Chapter I is a head-title (`front`, n 1); the appendix's own contents (p0367) and its repeated “Appendix.” heading (p0369) are `##` inside the Appendix division; `#` headings inside the advertisements made `##`; the contents' running “Contents.” on p0023 removed; asterisked items in the drawing-models advertisement (p0411): one note, `[[fnref * again]]` for the others; the running “Continued” heading on p0412 removed to keep the item's join.
- Contents: chapter number, title and summary, `"toc": {"subtitles": "all"}` (as in the author's *Our Ride through Asia Minor*). Ch. VI is “Life at Kyrenia.” at its head and “Life in Kyrenia.” in the contents; Ch. I is “Introduction.” in the contents: headings as printed at the chapters.
- The printer's device on the title verso (p0008) is shown small (`ornaments`).
- Ditto marks in the list of illustrations typed „; in the Library of Contemporary Science advertisement (p0406) as printed ”: spacing waiver.
- p0356 (〓 in the draft): letters dropped out of the type, gaps on the scan: “the ight” and “I h d” → `the [[corr ight|sight]]`, `I [[corr h d|had]]` (apply in `pages/`).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| 1 | 2026-11-29 | PASS: our-home-in-cyprus-scott-stevenson v1 — 0 to fix, 4 waived; to look at: hyphen-joins 4, folios 2, contents 1, openings 1, verse-joins 1, accents 3, rare-forms 1, serial-commas 1, missing-stop 1 — tools@0f2056a9 2026-11-29 | 30/30 + 94/94 (fallback pages); 0 real errors of 25 pages | waiver: spacing p0406 (ditto marks, 4 items) |
| Draft | 2026-11-29 | Opus | 409 (leaves 6–414) | 28.17 | 19 refused by the output filter → `ocr_fallback.py` (included); one 〓 (p0356, letters dropped from the type) |
| Corrections | 2026-11-29 | Sonnet | 409 | 13.51 | 25 changes (15 words, 10 markup); 2 `[[cont]]` proposals not applied (p0079 draft right; p0361 added by hand) |
| Judge | 2026-11-29 | Opus | 15 spots | 0.59 | draft 13 (chapter openings in full capitals, right), verified 1, 1 by hand |
| Spot-read | 2026-11-29 | Opus subagent | front matter, 26 openings, notes, verse, inscriptions, appendix, 19 fallback pages, preflight and tess lists | — | 24 pages edited: 4 printed errors marked (begining, thereo, fiv, patato), openings in full capitals (5), summaries as `[[subtitle]]` (4), superscripts in inscriptions, appendix markup |
| Audit | 2026-11-29 | Opus | 6 random + 19 fallback | 1.41 | 30/30 and 94/94; 1 candidate (P.M. in small capitals: right) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 2 | 2026-12-14 | PASS: our-home-in-cyprus-scott-stevenson v2 — 0 to fix, 4 waived; to look at: hyphen-joins 4, folios 2, contents 1, openings 1, verse-joins 1, accents 3, serial-commas 1, doubled-words 1, closed-compounds 11, missing-stop 1 — tools@b263fb947 2026-12-14 | as v1 (text unchanged except listed fixes) | 15 errors found by the weekly re-transcription audit of 2026-12-13, corrected (p0389: run-over title lines in small capitals); printer’s error marked: comma after “10s. 6d” (errata 2026-12-13) |
| 3 | 2026-12-14 | PASS: our-home-in-cyprus-scott-stevenson v3 — 0 to fix, 4 waived; to look at: hyphen-joins 4, folios 2, contents 1, openings 1, verse-joins 1, accents 3, serial-commas 1, doubled-words 1, closed-compounds 11, missing-stop 1 — tools@8864882ff 2026-12-14 | as v1 (text unchanged except listed fixes) | the publisher’s catalogue (p0379–p0414) proofread again against the scan (errata 2026-12-14): 95 corrections — run-over title lines in small capitals 63, apostrophes 22, a full stop 1, figures out of italics 4, italic s./d. heads 2, a heading’s capitals 1; printer’s errors marked: “Dem” (p0391), “SKEDCHES” (p0402). Opus proofreading run $13.1, every page then read on crops |

## Known issues
- The map named on the title page is not in the scanned copy (said in `notes_on_text`).
