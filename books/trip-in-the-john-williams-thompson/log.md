# My Trip in the “John Williams” — R. Wardlaw Thompson (1900)

IA: mytripinthejohnw00thomuoft (University of Toronto; 236 leaves, 500 ppi). Other scan: mytripinjohnwill00thomiala.
Eligibility: vetted 2026-12-10 (Opus subagent; queue row), taken up the same day.

## Status
Published v1 2026-12-11.

## Page map
Printed page = leaf − 16 throughout. p0001 front cover (title readable; a label hides the author's first letters) · p0005 half-title · p0008 frontispiece “Christian Endeavourers” (iv) · p0009 title page (v) · p0010 verso (printer) · p0011 preface (vii) · p0013 contents (ix) · p0015–p0016 list of illustrations (xi–xii) · p0017 = p. 1, Chapter I (under the head title) · chapters I p0017, II p0030, III p0042, IV p0057, V p0069, VI p0078, VII p0087, VIII p0107, IX p0121, X p0128, XI p0151, XII p0169, XIII p0182, XIV p0203 · p0224 = p. 208, the end · p0225–p0228 LMS advertisements · p0229–p0237 endpapers, back cover, colour cards (no p0233 in IA's zip).
Full-page plates (blank versos, counted in the pagination): p0045, p0093, p0101, p0139 (the frontispiece photograph again). The other 61 pictures are in the text pages; p0186 a facsimile of a handwritten Rarotongan note with a printed translation. No map, no footnotes. Accents: Niué, Kàvana.
Scan check: all sheets, every folio by strips, a dozen leaves at full size (Opus subagent, 2026-12-10): PASS.
Drafted: p0008–p0228.

## Decisions
- Divisions: title page (frontispiece after it), preface, contents (made a table as printed), list of illustrations; the head title above Chapter I is kind front; the LMS advertisements p0225–p0228 in the JSON only.
- Pictures set into the text: placed after the paragraph they interrupt (`move_pictures.py`, 33 moved); three shaped halftones (p0032, p0042, p0111) cropped to their outline with the surrounding text painted out (outside `crop_image.py`; looked at by the session).
- Two pictures came out of the judge twice (p0058, p0147): the doubles removed (lesson).
- Printer's errors marked: Bereurbu (caption; Bererubu in the text and list), a comma dropped after “House” (caption p0205, the list has it), a missing stop (startling. We). Broken letters typed as set (ot → of, inteliigence, Afiica). Kept: insignificent, Teachers’ (caption) beside Teacher’s (list), Niue and Niué, Tau and Taû.
- Captions printed in capitals given title case (style rule). Line-end compounds follow the book's own use: sea-weed, whaleboat, hillsides.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-10 | opus | 221 | 16.65 | no errors, no 〓 |
| corrections | 2026-12-10 | sonnet | 221 | 8.24 | 45 changes (most moving pictures into mid-paragraph) |
| judge | 2026-12-10 | opus | 43 spots | 1.36 | draft 6, verifier 35, neither 1, 1 picture kept |
| re-transcription check | 2026-12-10 | opus | 24 pages | 2.86 | 5 differences (picture placement, advertisement display lines and leaders), 0 errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-11 | preflight PASS — 0 to fix, 0 waived — tools@96b9ba47d 2026-12-10 | re-transcription 0 errors / 24 pages / 6,906 words (5 differences) | crops (Opus subagent, 64 pictures and cover); spot-read (Opus subagent): about 25 edits; rendered look: no problems |

## Known issues
- The section of Mangaia (p. 166) is a wide, short drawing: its labels cannot be read at phone width.
