# A Visit to Japan, China, and India — Robert Nicholas Fowler (1877)

IA: visittojapanchin00fowl (University of California Libraries; 344 leaves, 400 ppi). Other scans: a Digital Library of India copy.
Eligibility: queue row (JATSI 43; Opus subagent, 2026-11-22: rules 1, 2, 4 met; rule 3 uncertain: a Gyan Publishing House,
Delhi, 2023 edition of 306 pp., probably a reprint of the original's pages). Re-checked 2026-11-26: a web search found only
booksellers' listings of that edition. A JATSI book is done whatever rule 3 says (CLAUDE.md); started 2026-11-26.

## Status
Published v1 2026-11-26.

## Page map
Scan check (Opus subagent, 2026-11-26): good. p0000 hidden · p0001 cover (plain library cloth, no title: the title page is the
picture) · p0002–p0006 endpapers, blanks · p0007 half-title · p0008 printer's imprint · p0009 title page · p0010 verso (library
stamp) · p0011 Preface (Gastard, Chippenham, November 1876) · p0012 blank · p0013 Contents · p0014 blank · chapters (leaf/page):
I 15/1 From London to Japan · II 44/30 Excursions in Japan · III 86/68 Voyage down the Chinese Coast · IV 127/109 The Straits
Settlements and Ceylon · V 152/134 Madras and Southern India · VI 188/170 Calcutta and British Power in India · VII 243/225
Benares, Lucknow, Delhi, Lahore, and Agra · VIII 282/264 Bombay, and Home · text ends p0307 (p. 289) · p0308 blank · p0309–p0312
Index · p0313 imprint · p0314–p0338 Sampson Low's catalogue · p0339–p0344 blanks, slip, endpapers, back cover · p0345–p0349
hidden. p0058–p0061: a hand-held rescan of pp. 40–43 (hidden by IA; the real pages are present). Offset: page + 14 (pp. 1–43),
+ 18 (from p. 44). No illustrations. About 20 footnotes (*, †); verse in small type; Greek on p. 277 (p0295); revenue tables
with dot leaders and ditto marks (p0210, p0234).

## Decisions
- Divisions: half-title (front), title page, preface, contents (JSON only), the book's title above Chapter I (front), 8 chapters
  (title as `[[subtitle]]`), index (JSON only, with the printer's imprint), Sampson Low's catalogue (advertisements, from p0315;
  its heading put above the lines printed over it; p0314 a blank).
- Contents: chapter numbers and titles, as printed. The cover is plain library cloth: the title page is the picture.
- Corrections pass: 19 changes, 12 spots judged (Opus): 11 draft, 1 verified. p0260 `[[cont]]` after verse at a page top and
  p0337 `[[cont]]` mid-page (catalogue) removed. keep_hyphens p0167 (Leadenhall-street).
- Spot-read (Opus subagent; title page, preface, chapter openings, 20 footnote pages, verse and tables, Greek, lists and
  `tess_compare.py`'s 118 word items): printed misprints marked p0144 “seing”, p0311 “beween” (index), p0120 a full stop
  left out; p0188 “old-” a speck (the old directors); p0223 “upôn” a speck. “innoculating”, “then” for “than” (p0209) left as
  printed.
- Audit candidate p0167 “pagoda .”: a speck, not a stop (the sentence runs on to p0168).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-11-26 | opus | 328 | 22.70 | no refusals, no 〓 |
| corrections | 2026-11-26 | sonnet | 328 | 10.93 | 19 changes |
| judge | 2026-11-26 | opus | 12 spots | 0.36 | 11 draft, 1 verified |
| audit | 2026-11-26 | opus | 6 | 0.35 | 30/30, 1 candidate (a speck) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-26 | PASS tools@1ae7a4e8 | 30/30, 0 real | first publication |
| 2 | 2026-12-29 | preflight PASS: visit-to-japan-china-and-india-fowler v2 — 0 to fix, 0 waived; to look at: hyphen-joins 7, folios 1, verse-joins 1, accents 3, rare-forms 2, serial-commas 4, closed-compounds 3, after-block 2 — tools@36b78c6f9 2026-12-28 | as before (text unchanged except listed fixes) | Marked 1 printer’s error of a tripled or wrong letter, reported by a reader. |

## Known issues
- The revenue table of pp. 191–192 is two tables in the editions, one per printed page.
- Two paragraphs that run on after a verse quotation start new paragraphs (Chapters I and II).
