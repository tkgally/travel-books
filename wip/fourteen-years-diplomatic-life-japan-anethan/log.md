# Fourteen Years of Diplomatic Life in Japan — Baroness Albert d’Anethan (1912)

IA: fourteenyearsofd00anetuoft (University of Toronto; 536 images, 500 ppi, colour, jp2). Reserve: fourteenyearsofd00anetiala (UC, 400 ppi). JATSI 243.
Eligibility: vetted 2026-12-21 (queue row, Opus subagent); re-checked 2026-12-21: pg_catalog.csv has only her novel *It Happened in Japan* (#58930).

## Status
Checkpoint 2026-12-21 21:40 UTC: stage (b) begun — draft, corrections, judge done; `pages/` made from the judge (`move_pictures.py`: 0 moved); crops of all 117 pictures in `images/`.
Next session, in order:
1. `[[image:]]` lines: the page files have 103, the crops are 117 (14 short). Plates with two to four pictures under one shared caption (p0087, p0135, p0201, p0219, p0249, p0345, p0351, p0417, p0459, p0465) were probably typed as one picture: give each crop its own `[[image:]]` line (one `[[caption]]` after the last), and check every plate page against the crop list in Decisions.
2. Judge spots to look at on the scan: p0022 (“October 1905” with or without a stop, in the list), p0503 (‘Anthea,’ vs ”, catalogue); review.py's unapplied p0509 “insignificent” (a misprint in print?). p0047's spot is only the picture description.
3. Structure: book title above Chapter I (p0027) as a `front` line or part (as other books); chapter summaries as `[[subtitle]]` (each chapter opens with a summary paragraph — compare with the contents p0013–20); `divisions` (frontispiece p0006-1 → `frontispiece`; tissue p0007–08 waivers `leaves`; dedication p0010, foreword p0011, contents p0013, illustrations p0021, introduction p0023, chapters as in the page map, imprint p0480 `back`, catalogue p0481 `advertisements`); the Conder month headings (`[[center]] NOVEMBER.` etc.) are part of the plates.
4. Preflight, `tess_compare.py`, spot-read (front matter, chapter openings, plate captions and credits, poem p0368, the lists), catalogue proofreading (48 pp.; small capitals against the body type), summary, metadata (`regions`: Japan; `period`: 1893–1906; a JATSI book: the author died in 1935, before 1955), check, rendered look, publish.
Commands: `python3 tools/drive_cache.py fetch wip/fourteen-years-diplomatic-life-japan-anethan/source.json $S/anethan/pages` (page images); full-size leaves for crops/spot-reads: IA's jp2 zip is not cached — use `prep_pages.py` only if fetched again (allowed for missed plates), otherwise the 1800 px pages.
Meter at this checkpoint: 42% of the window, 1.9 h.

## Page map
Scan check (Opus subagent, 2026-12-21): all 14 sheets; folios followed (184 tesseract matches, none against); 17 leaves at full size; the narrow leaves of `text_widths` are plates, their blank backs, a poem in narrow setting (p0368) and the imprint: PASS. Leaf = page + 8 throughout (p0009 = p. [1] … p0480 = p. [472]).
p0001 cover · p0002 Toronto bookplate · p0003 blank · p0004 IA/Microsoft sheet · p0005 flyleaf (no half-title) · p0006 photogravure frontispiece “Baron Albert d’Anethan” (facsimile signature) · p0007–08 the tissue guard, both sides (left out) · p0009 title · p0010 dedication (E. M. d’A., April 1912) · p0011–12 Author’s Foreword · p0013–20 Contents (pp. 5–12, chapter summaries) · p0021–22 List of Illustrations (97 entries for 116 half-tones) · p0023–25 Introduction by Takaaki Kato (Aug. 15, 1911) · p0026 blank.
Chapters (each opens with a summary paragraph): I p0027/19 (book title above) · II p0044/36 · III p0054/46 · IV p0070/62 · V p0093/85 · VI p0116/108 · VII p0134/126 · VIII p0167/159 · IX p0193/185 · X p0224/216 · XI p0258/250 · XII p0283/275 · XIII p0314/306 · XIV p0359/351 · XV p0383/375 · XVI p0408/400 · XVII p0429/421 · XVIII p0450/442 · FINIS p0479/471 · p0480 imprint.
Plates (counted in the pagination, blank back on the next leaf): p0031 p0039 p0047 p0055 p0063 p0071 p0079 p0087 p0095 p0103 p0111 p0119 p0127 p0135 p0141 p0147 p0153 p0159 p0165 p0171 p0177 p0183 p0189 p0195 p0201 p0207 p0213 p0219 p0225 p0231 p0237 p0243 p0249 p0255 p0261 p0267 p0273 p0279 p0285 p0291 p0297 p0303 p0309 p0315 p0321 p0327 p0333 p0339 p0345 p0351 p0357 p0363 p0369 p0377 p0385 p0393 p0401 p0409 p0417 p0425 p0453 p0459 p0465 p0477 — 1 to 4 pictures each (116), with captions fuller than the list on several (p0055, p0297, p0357, p0369, p0425, p0477) and photo credits; eight colour pictures “From Professor Conder’s ‘Floral Art of Japan’”. Japanese script only in signatures on four plates (p0177 Okuma, p0231, p0385 Tanaka, p0425 the generals at Mukden): not text of the book (assumed: say in the captions’ alt text only).
p0481–528 Stanley Paul catalogue (pp. 1–48, January 1912) · p0529–30 endpapers · p0531 pastedown · p0532 back cover · p0534–37 IA cards (no leaf 533).

## Decisions
- Crops (Opus subagent, 2026-12-21): 117 pictures on 65 leaves + cover, each looked at; sideways plates `--rotate 270`; files pNNNN-k in reading order (sideways: as read upright, the picture nearest the leaf's foot first). Book picture: the title page p0009 (the cover has only a gilt coat of arms). Box list and plan: session scratchpad (lost); re-crop from the Drive cache's full-size leaves only if needed.
- For the spot-read of the plates: a caption shared by all pictures of a plate (p0087, p0135, p0201, p0219, p0249, p0345, p0351, p0417, p0459, p0465); photo credits under the captions; month headings above the Conder plates (p0047 NOVEMBER, p0119 APRIL, p0141 FEBRUARY, p0165 OCTOBER, p0237 MAY, p0303 JUNE, p0309 MAY, p0339 MAY); p0477 labels above the photograph (“Signed portraits of …”). Kept inside the crops: inscriptions and signatures across portraits (p0006, p0055, p0111-1 Japanese, p0171-1/-2, p0285, p0297-1, p0425 names and signatures). Left out of the crops: facsimile signatures on separate lines (p0231, p0243, p0385) and Okuma's Japanese inscription above his sideways photograph (p0177; leaf box about x 0.10–0.80, y 0.05–0.47 if wanted). Printed readings to settle: p0119 “Professor's Conder's”, p0207 “Comtess de Segonzac”, p0409 “KAMAMURA” (Kamimura), p0477 a mark after “T.I.M.”.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-21 | Opus | 521 | 36.61 | none refused; no 〓 |
| corrections | 2026-12-21 | Sonnet | 521 | 17.87 | 23 changes (19 markup); 4 spots; 1 not applied (p0509) |
| judge | 2026-12-21 | Opus | 4 | 0.18 | draft 2, verified 2 |
| crops | 2026-12-21 | Opus subagent | 117 + cover | — | all looked at |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Known issues
