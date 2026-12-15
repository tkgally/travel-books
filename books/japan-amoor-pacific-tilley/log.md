# Japan, the Amoor, and the Pacific — Henry Arthur Tilley (1861)

IA: india.history.resource.89169 (Asiatic Society of Bombay; 440 leaves, 300 ppi). Other scans: in.ernet.dli.2015.31614 (DLI, bilevel) for the missing frontispiece.
Eligibility: JATSI 18 (queue row). Re-checked 2026-12-15: not in pg_catalog.csv; web search finds only IA/DLI/HathiTrust OCR. Rule 3 not met (Ganesha/Synapse 2002): lower priority, done as a JATSI book.

## Status
Published v1 2026-12-15.

## Page map
p0000 cover · p0001 Asiatic Society of Bombay label · p0002–p0003, p0006 blank · p0005 barcode · p0004 title (library stamp “88601”) · p0007 frontispiece, turned 90°: “House at Yedo, with Group of Japanese” (Hanhart, lith.) — present after all · p0008–p0009 preface v–vi (Alexandretta, Jan. 1861; runs on) · p0010–p0015 contents vii–xii (list of illustrations on p0015) · **p0015a** errata leaf, from DLI in.ernet.dli.2015.31614 file _0017 (missing from this copy) · chapters I p0016 (p. 1), II p0027, III p0043, IV p0052, V p0070, VI p0086, VII p0117, VIII p0151, IX p0174, X p0200, XI p0232, XII p0247, XIII p0267, XIV p0279, XV p0294, XVI p0321, XVII p0337, XVIII p0364, XIX p0373, XX p0401, XXI p0410 · p0434 p. 405 “The End” · p0435 imprint · p0436–p0439 barcode, blanks, back cover. Leaf a2 (pp. i–iv, half-title) is in neither scan. The 2 + 16 pp. of advertisements are not in this copy.
Plates (each with a blank): p0154 View of Kanagawa (f. p. 138) · p0159 View of Yakuama (f. p. 141) · p0165 View of Yedo (f. p. 145) · p0171 Cemetery of the Nobles & Princes at Yedo (f. p. 149) · p0202 Emperor's Sporting Quarters, at Odji (f. p. 178) · p0206 Public Gardens at Odji (f. p. 180) · p0212 Emperor's Temple at Yedo (f. p. 184). Woodcut in the text p0046 (p. 31, a forked stick).
Offsets (printed = leaf − N): pp. 1–138 N=15; 139–140 17; 141–144 19; 145–148 21; 149–178 23; 179–180 25; 181–184 27; 185–405 29.
Damaged leaves replaced from DLI (bilevel): p0375 (p. 346, a black wedge over the first letters of ~14 footnote lines) → **p0375a** (DLI _0392); p0431 (p. 402, first letter of nearly every line lost) → **p0431a** (DLI _0448). The originals are kept out of the pages directory. p0010 (contents p. vii): first letter of 4 lines lost (R, S, D, M): confirm on DLI _0011 in the spot-read.
Specials: many footnotes in small type; chapter summaries; small-capital first words; verse p0330 (p. 301), p0347 (p. 318); small tables p0115 (p. 100), p0147–p0148 (cash/ichibu); French, Spanish, Latin phrases. Errata (22 entries, on p0015a) to apply after the judge, including the plate captions (Yakuama → Yokohama; Odji → Oodzee).
Scan check: all sheets, every folio, front-matter joins, tesseract over every left edge, ~15 pages full size (Opus subagent, 2026-12-15): PASS with the three DLI leaves.

## Decisions
- Draft and corrections on leaves 4–435 (p0375, p0431 replaced by the DLI leaves p0375a, p0431a; errata leaf p0015a from DLI); no refusals, no 〓. The corrections pass changed 37 places; 26 judge spots (draft 11, verifier 11, neither 4).
- Seven plate versos are empty 438-byte jp2 files in the Bombay scan (all black): p0155, p0164, p0170, p0203, p0207, p0213 (and p0006, p0002, p0437): set `[[blank]]`; the folios run on across them. The draft had written a note to the user on p0155 instead of a page; caught by preflight `stray-markup`.
- Errata (22 entries) applied as `[[corr]]` by the two spot-reads and the session (pp. 206–207, Vostvell and the Simoda sentence, by the session on crops); “Yokahama” as the errata prints it; “Kalo” with its capital as the errata prints it (assumed); p. 294 “Manai” already printed correctly on p0323 (the errata's other place, p0324, marked).
- Spot-reads (two Opus subagents, halves of the book): about 30 further edits — semicolons on p0033, misprints marked (Deserticns, reponsible, beiug, conviyial, culs-dc-sac, ef), fractions in the cash tables (3²⁄₁₇, 1⅓), out-buildings and bare-footed, a footnote reference on p0022, [[cont]] after verse p0042 and p0344, plate caption lines made as printed (imprint and “Hanhart, lith.” lines). Folio p0217 printed 183 for 188: typed 188 (said in `notes_on_text`). `keep_hyphens` p0208 (good-humour), p0409 (above-mentioned).
- Divisions: title page p0004 with the frontispiece p0007 moved to it; preface; contents; list of illustrations; errata (left out); head-title above Chapter I (front) and 21 chapters. The chapters have no titles, only long summaries (`[[subtitle]]`): each chapter has an editor's `toc_title` of places (“Chapter VIII. Kanagawa, Yokahama, and the Bay of Yedo”), said in `notes_on_text`.
- Regions: the landings, in order (Spain for Teneriffe … Argentina); period 1858–60.
- Re-transcription check: 17 pages, 4,945 words, 3 differences (a running head added by the re-reader; two line-end hyphens), 0 errors.
- Rendered look (Opus subagent): no faults.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| 1 | 2026-12-15 | preflight PASS: japan-amoor-pacific-tilley v1 — 0 to fix, 0 waived; to look at: hyphen-joins 2, folios 1, contents 1, openings 2, accents 15, rare-forms 6, doubled-words 5, closed-compounds 14 — tools@68f651ce2 2026-12-15 | re-transcription 0 errors / 17 pages / 4,945 words (3 differences) | errata applied (22 entries); two spot-reads about 30 edits; rendered look: no faults |
| draft | 2026-12-15 | opus | 433 | 30.72 | no errors, no refusals (one page a note to the user: a black leaf) |
| corrections | 2026-12-15 | sonnet | 433 | 15.06 | 37 changes |
| judge | 2026-12-15 | opus | 26 spots | 1.05 | draft 11, verifier 11, neither 4 |
| re-transcription check | 2026-12-15 | opus | 17 pages, 4,945 words | 1.96 | 3 differences, 0 errors |

Total Claude cost (API-equivalent, headless runs): $48.79.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Known issues
