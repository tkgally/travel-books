# Japan in Yezo — T. W. B. [Thomas Wright Blakiston] (1883)

IA: cu31924064362084 (Cornell copy, Kirtas, 300 ppi jp2, 146 leaves; the only IA scan). JATSI 64.
Eligibility: re-checked 2026-12-03: pg_catalog.csv nothing; reprints only print on demand (Nabu about 2010; Outlook Verlag 2024; Antigonos 2025).

## Status
Published v1 2026-12-03.

## Page map
p0000 front board · p0001–p0003 bookplate, barcode, Cornell card (not drafted; before the title page) · p0004 title page (cover.jpg: the board has no title) · p0005 blank · p0006–p0007 folding map “Yezo. Outline Sketch from a Japanese Map” in two overlapping halves (crops p0006-1, p0007-1) · p0008–p0010 owner's handwritten subject index (not typed; waived) · p0011 blank · p0012–p0013 Contents [i–ii] (owner's signature not typed) · p0014–p0132 text pp. 1–119 (offset +13); p0014 “Japan in Yezo” and “(Reprinted from the ‘Japan Gazette’ of February 3rd, 1883.)” across both columns above Chapter I · chapters: I p0014, II p0016, III p0018, IV p0021, V p0021 (no title), VI p0025, VII p0027, VIII p0028, IX p0035, X p0040, XI p0045, XII p0051, XIII p0056, XIV p0060, XV p0066, XVI p0074, XVII p0079, XVIII p0086, XIX p0097, XX p0105 (Miss Bird), XXI p0121, XXII p0124 · p0133 blank · p0134–p0140 Appendix pp. i–vii: “Distances on Travelled Routes in Yezo”, 11 itinerary tables (pencil notes on p0140 not typed) · p0141–p0145 blanks, back board.
Special: two columns of small type; frequent footnotes (* † ‡) per column, some continued over the page; an earthquake table in a footnote across both columns (p0123); an “Erratum” footnote on p0059 (and perhaps p0066); running quotation marks in long quotations; “* * *”; romanized Japanese and Ainu words, few accents; no Japanese script.
Scan check (Opus subagent, 2026-12-03): all 4 sheets, every folio, every leaf's outer edge and foot, a dozen leaves at full size: good. The session looked at p0004, p0006, p0007, p0014.

## Decisions
- Two columns: pages at `--height 3000` and `ocr_claude.py --quarters` (new; calibrated on p0040, p0060, p0080, p0100 against a whole-page draft: three differences, quarters right each time; `notes/workflow.md`).

- 〓 in the draft on p0021 (a letter dropped from the type: `[[corr Daij kwan|Daijokwan]]`), p0050, p0078 settled on crops.
- Judge: 13 spots; printed misprints it kept (occassional, judiciusly, indiference, Sappore) marked `[[corr]]` by the spot-reads; p0054 four running ‘ marks removed by hand (running_quotes.py handles only “).
- Structure (Opus subagent): seven notes of a chapter that ends on a page where the next begins moved before the next `#` heading (the compiler pairs notes within a chapter); tables in notes p0061 and p0123 as one note line (notes_on_text); p0066 “Erratum.” is a printed paragraph, kept at the end of Chapter XIV; p0102's second “XIX.” with its title (a new newspaper instalment) as two `[[center]]` lines; subtitles without `<sc>`; p0136–p0137 route lists made tables like the others; contents leaders dropped.
- Spot-reads B1/B2 (Opus): about 470 tesseract items and 29 rare forms: about 25 printed misprints marked, most of them turned n (geueral, minntes, uot, iudividually…; the session looked at two on the full-resolution leaf: a clear u); p0089 mountainous a misreading. Session: p0118 “stretehes” marked; “diciduous” printed twice, kept; p0068 “Ainù” is a speck: typed Ainu.
- Contents: the first topic of each chapter's printed contents entry (five chapters have no printed title; notes_on_text).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| calibration | 2026-12-03 | opus | 4+4 | 1.28 | quarters vs whole page |
| draft | 2026-12-03 | opus | 131 | 26.25 | --quarters; no refusals; 〓 on 3 pages |
| corrections | 2026-12-03 | sonnet | 134 | 11.78 | --quarters; 20 changes |
| judge | 2026-12-03 | opus | 13 spots | 0.45 | draft 10, verified 3 |
| audit | 2026-12-03 | opus | 6 | 0.46 | 29/30, 0 candidates |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-03 | PASS, 3 waived (leaves: the owner's handwritten index) — tools@5f64fa495 | 29/30, 0 real errors | |
| 2 | 2026-12-29 | preflight PASS: japan-in-yezo-blakiston v2 — 0 to fix, 3 waived; to look at: hyphen-joins 2, quote-balance 1, contents 15, note-tail 7, accents 5, rare-forms 7, serial-commas 2, doubled-words 1, closed-compounds 33 — tools@fcc5fe375 2026-12-28 | as before (text unchanged except listed fixes) | Marked 1 printer’s error of a tripled or wrong letter, reported by a reader. |

## Known issues
- p0121 “‘across country”: mismatched marks as printed (quote-balance lists it).
- p0123 “a south-souther east line” as printed (perhaps for south-south-east); not marked.
