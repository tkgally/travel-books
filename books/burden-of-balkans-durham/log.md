# The Burden of the Balkans — M. Edith Durham (1905)

IA: burdenbalkans00durhgoog (New York Public Library, Google; 391 leaves, bilevel 600 ppi). Other IA copies: burdenofbalkans0000medu (Nelson reissue, other pagination; IA's record says E. Arnold, the title page says Thomas Nelson & Sons), ans3900.0001.001.umich.edu (Nelson).
Eligibility: re-checked 2026-11-29: CEEOL (subscription) and print-on-demand only.

## Status
Published v1 2026-11-29 (session from 12:37 UTC).

## Scan check (Opus subagent, 2026-11-29)
Missing: printed p. 54 and the plate "Djoka Vutchotich of Gusinje" (p0074 = p. 53, p0075 the plate's blank verso, p0076 = p. 55). p0281 (p. 250): skewed rescan, the first 1–3 letters of about 17 lines smeared. Otherwise complete: frontispiece p0009, title p0010, dedication p0012, preface p0014–p0015, contents p0016, illustrations p0018–p0019, Part I p0020, Part II p0104, Part III p0214, text to p. 331 (p0364), folding map in two overlapping halves p0367–p0368, Arnold catalogue p0369–p0385. 8 halftone plates (greyscale, clear) and 22 pen drawings in the text.

## Fixes to apply in pages/ (after the judge)
- p0281 (p. 250, smeared line starts): checked word by word against the Nelson reissue's IA OCR text (pp. 297–298 there) and the crop: the draft guessed two smeared starts — “very inferior saddle” → “very **superior** saddle”; “We struck across country” → “We struck **up a**cross country”. The rest of the page agrees with the Nelson text.
- p0074a: the draft's first words “put her foot on the” (end of p. 53) and last words “that other arrangements must be” (start of p. 55) removed; `[[page 54]]`.
- p0067: “pursued thither by Turks” → “by the Turks” (verifier right, not applied by review.py; crop).

Working images: the Drive cache (1800 px); illustrations cropped from them (no full-size leaves fetched). p0074a: printed p. 54, a composite of the Nelson reissue's IA pages n72 (from “put her foot on the”) and n73 (to “that other arrangements”), drafted and trimmed to p. 54's words; cached as pages-029.zip.

## Decisions
- Part pages (p0020, p0104, p0214) carry a verse epigraph, so the compiler took them for chapters: kind `part` in `divisions` (rendered look: contents flat).
- Plate captions printed in small capitals with capital initials, drawings' captions in capitals (typed in title case by the rule).
- The Dečani frescoes drawing and the map have their titles lettered on the picture only: given as `[[caption]]`s and said in `notes_on_text`; the map's caption under its second half.
- The printer's imprint (p0365) stays before the map, as bound.
- Printed misprints marked: Byzan-tine, Popes., brothers., Christain, oue, euough, stoues, reçeive, “in in” (p0197), “did did”, “who who”.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-11-29 | opus | 378 | 26.01 | 3 refused (p0190, p0257, p0258): ocr_fallback |
| corrections | 2026-11-29 | sonnet | 378 | 12.53 | |
| judge | 2026-11-29 | opus | 37 spots | 0.55 | |
| audit | 2026-11-29 | opus | 6 + 3 | 0.53 | 30/30; fallback pages 15/15 |
Spot-reads (two Opus subagents), crops (Opus subagent, 32 pictures), rendered look (Opus subagent).

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-29 | PASS tools@1ba39b1f | 30/30 + 15/15, 0 real | first publication |

## Known issues
- A few drawings keep the scan's grey paper as a faint box (p0019, p0257, p0364).
- The right half of the folding map may lack a strip at its eastern edge (folded in the scan).
