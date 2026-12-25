# Missionary Pioneering in Bolivia — Will Payne and Chas. T. W. Wilson (1904)

IA: missionarypionee00payn_1.

## Status
Structure pass and spot-read done 2026-12-25 (Opus subagent). Next step: the re-transcription check
(`tools/quality_audit.py`, `notes/quality.md`), the rendered look, then preflight again and publish.

## Page map
See `scan-check.md` (page map, plates, hidden leaves). p0008 frontispiece, p0009 title page, p0011 half-title, p0013 map,
p0015 contents, p0019 list of illustrations, p0021 Introduction, p0027 Chapter I … p0247–p0264 Chapter XVI. Hidden leaves
[0, 269], from `leaves.json`; the viewer's page n26 looked at 2026-12-25: it is p0027, so n = leaf − 1.

## Decisions
- Contents: the book's sixteen chapters, each “Chapter N. Title”; the summaries stay on the chapter pages. No editor's entries
  (chapters of 5–16 pages). Chapter III is printed “Tucuman to Metan,” (a byline follows): given a `title` without the comma.
- Chapter titles, summaries, and captions printed in capitals or small capitals are in upper and lower case, without `<sc>`.
- Quotations in smaller type (pp. 2–3, 7–8, 140–147) are blockquotes; those in the text type (pp. 35–36, 126–128, 130–132,
  137–138) are plain paragraphs. pp. 3, 145, and 146 had been typed as body text.
- Page numbers in the printed contents stand after the summaries, as printed.
- `[[corr]]`: three: p0063 “camp,” → “camp.”; p0186 “were were”; p0256 a closing quotation mark missing after “Christ.’”
  (the next paragraph is the editors’ words).
- Left as printed: “wonderful?” p. 29; “Roseño” p. 76; “bright-colored” p. 110; “purposes together, with” p. 125; the comma after
  the caption p0109 and after “Child Jesus” p0117; “Aymarâ” p0018 (a circumflex on the crop).
- p0085: the comma after “Argentina” is damaged and looks like a point; typed as a comma, like the second caption on the leaf.
- p0119 “mid-” | “day” at a line end: “mid-day”, as elsewhere in the book; “muleman” p0101 is printed so in mid-line.
- `tess.txt`: every item in the text and chapter headings was looked at on the scan; the items that are plate captions rest
  mostly on `crops.md` (read there on the full-size leaves). All are Tesseract's misreadings (sideways captions, small capitals, worn letters).
- Authors’ dates: none found in a web search; omitted. Year 1904 from library catalogues; the text mentions May, 1904.
- Period 1895–1902: Payne’s first journey (p. 53) to the riot of September 1902 (p. 122); Wilson’s own journey is not dated.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | preflight PASS: missionary-pioneering-in-bolivia-payne-wilson v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, openings 1, accents 3, rare-forms 1, serial-commas 5, closed-compounds 1, missing-stop 1 — tools@e1471aedc 2026-12-25 | re-transcription 0 errors / 21 pages / 5,037 words (26 differences, 0 fixed) | First publication. |
