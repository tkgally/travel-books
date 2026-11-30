# Lotos-Time in Japan — Henry T. Finck (1895)

IA: lotostimeinjapan00finc_0 (Princeton Theological Seminary Library; 406 images, 500 ppi, grey jp2). Other scans: UC, Toronto, LoC (not needed).
Eligibility: re-checked 2026-11-29: Wikisource Index page still “To be proofread”, not transcluded; otherwise as the queue row. JATSI 110.

## Status
Stage reached: published v1 (2026-11-30).   Next step: none.

## Page map
p0000 colour card (hidden) · p0001 cover (title readable) · p0002 bookplate · p0003 owner's stamp · p0004–p0006 endpapers · p0007 half-title · p0008 “By the same author” · p0009 blank · p0010 frontispiece “Geisha playing Samisen” · p0011–p0012 tissue guard (hidden) · p0013 title (library date stamp touching “JAPAN”, legible) · p0014 verso · p0015 dedication (Henry Villard) · p0016 blank · p0017–p0020 preface pp. vii–x · p0021–p0026 contents pp. xi–xvi · p0027 list of illustrations p. xvii · p0028 blank · p0029 = p. 1 “To Japan via Hawaii” (offset 28, +2 after each plate) · **p0116–p0117 repeat p0114–p0115 (pp. 74–75 shot twice): not drafted; waived** · p0393 p. 333 last text page · p0394 blank · p0395–p0397 index pp. 335–337 · p0398–p0403 endpapers · p0404 back cover · p0405 colour card (hidden).
Plates (blank versos follow each): p0039 Kuruma (p. 10), p0047 Beggars (16), p0071 A Kago (38), p0081 Silk Store (46), p0087 Carrying Children (50), p0109 Pleasure Boat (70), p0121 Glimpse of an Interior (78), p0169 Tea Plantation (124), p0219 Rain Coats (172), p0249 Hairy Aino (200), p0295 Fuji, from Hakone Lake (244), p0317 Koto and Samisen Players (264), p0325 Lotos Pond (270), p0363 Artificial Landscape Garden (306), p0367 A Flower Lesson (308). Sideways: Kuruma, Kago, Silk Store, Pleasure Boat, Glimpse, Tea Plantation, Fuji, Koto, Lotos Pond, Garden, Flower Lesson.
Music examples in the text: p0131 (p. 87), p0233 (p. 185). Small-type quotations p0152, p0331; a programme p0144 (p. 100). Pencil side-lines p0277, p0383.
Scan check: all 11 sheets by an Opus subagent 2026-11-29, ~15 leaves at full size; the session looked at p0001, p0010, p0013, p0029, p0114, p0116. Problems: none.
Structure: 17 titled chapters (no numbers), each with a topic summary in small capitals as in the contents.

## Decisions
- Contents: chapter titles with their full topic summaries (`toc.subtitles: all`), as printed at each chapter (they differ from the printed contents in four places, as printed).
- p0139: a small-type quotation beginning mid-sentence at the page top is a block after the paragraph (no `[[cont]]` on it).
- p0131, p0233: music as pictures; the sentence after the p0131 music continues (`[[cont]]`).
- p0060: the line-end hyphen of “direc-tions” is missing in print; typed with the hyphen so that the join gives “directions” (not marked).
- Copyright verso in small capitals typed with real capitals.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-11-29 | opus | 385 | 26.15 | p0007–p0010, p0013–p0115, p0118–p0397; p0041, p0046 refused by the output filter |
| fallback | 2026-11-29 | tesseract + opus | 2 | 0.14 | p0041 (p. 11), p0046 (p. 16) |
| corrections | 2026-11-29 | sonnet | 385 | 12.88 | 34 changes; one `[[cont]]` removal not applied (p0119, rightly) |
| judge | 2026-11-29 | opus | 9 spots | 0.34 | all draft; all confirmed on crops (Tōkyō macrons, décolleté, “pealed” as printed → marked) |
| spot-read | 2026-11-30 | opus subagent | 52 pages + tess list + lists | — | contents heading, index en dashes, ellipses, p0060 line-end hyphen; contents/heading differences are in the print |
| audit | 2026-11-30 | opus | 6 + 2 fallback | 0.48 | 30/30 + 10/10; 2 candidates, none real (a speck over “countenance”) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-30 | preflight PASS: lotos-time-japan-finck v1 — 0 to fix, 2 waived; to look at: hyphen-joins 6, contents 4, accents 9, rare-forms 2, serial-commas 2, doubled-words 1 — tools@2743b12f 2026-11-30 | 30/30 + 10/10 (fallback p0041, p0046); 0 real errors in 8 pages | first publication |

## Known issues
- Waived: p0116, p0117 (second shots of pp. 74–75). The music on p. 87 stands after its paragraph (the editions have no inline pictures). Pages p0041, p0046 by fallback.
- Left as printed: “Barber and Taylor” and “Capitol of Yezo” in the contents; “Conger” (p. 318) beside “Conder” in the index; “298–290” and “Chūsenji” in the index.
