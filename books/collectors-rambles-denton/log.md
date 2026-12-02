# Incidents of a Collector's Rambles in Australia, New Zealand, and New Guinea — Sherman F. Denton (1889)

IA: incidentsofcolle00dent (Boston Public Library, scanned 2024; 298 leaves, 360 ppi).
Eligibility: vetted 2026-11-30 (Opus subagent; queue row); re-checked 2026-12-02: not in pg_catalog.csv.

## Status
Published v1 2026-12-02. Nothing pending.

## Page map
p0000, p0297 colour cards (hidden) · p0001 cover (no title: picture = title page) · p0002–p0007 bookplate, slip, blanks, IA page ·
p0008 frontispiece “Maori Woman” · p0009 title (BPL blind stamp, pencil “3816.50”) · p0010 copyright · p0011 dedication · p0013
preface · p0015–p0017 contents vii–ix · Chapters (page = leaf − 18 throughout; no titles, only summaries; the book's title above
Chapter I): I 19/1 · II 51/33 · III 74/56 · IV 81/63 · V 107/89 · VI 117/99 · VII 142/124 · VIII 149/131 · IX 173/155 · X 200/182
· XI 255/237 · XII 275/257 · text ends p0290 (p. 272) · p0291–p0296 blanks, pocket, back cover. No index, no list of illustrations.
Drawings by the author (54): full-page p0008, p0029 (s), p0033 (s), p0047 (s), p0067 (s), p0077, p0109 (s), p0113, p0137 (s),
p0175, p0205 (s), p0211 (s), p0215, p0227, p0249 (s) — (s) = sideways; 39 in the text column with the text set round them
(p0019 … p0262; p0131 two pictures under one caption). Latin species names in italics; dialect; Papuan words in italics; a
question-and-answer passage p0232–p0233. Captions in small capitals.
Scan check: all sheets and ~15 leaves at full size, Opus subagent, 2026-12-02: good; frontispiece, title, Chapter I checked by the session.

## Decisions
- Picture for the book's page: the title page (the cover has no title); stamp and pencil painted out in the crop.
- The book's title printed above Chapter I: a left-out `front` division (`n` 1), the chapter `n` 2. Chapters have no titles,
  only summaries: `"toc": {"subtitles": "all"}`.
- Pictures set in the text column: the corrections pass put 27 mid-sentence (`[[cont]]` after the caption) and the judge agreed
  each time; `move_pictures.py` put them after their paragraphs. The judge also kept a second copy of the p0165 mudskipper
  (“draft kept: the verifier dropped a picture”, where the verifier had moved it): removed by hand.
- p0131: two drawings printed overlapping, one caption (“Our House”): one crop of both as printed (the text beside the lower one painted out), one image line; two crops looked like an unrelated uncaptioned picture in the rendered look.
- Rendered look (Opus subagent): otherwise no fault; captions without a full stop (“Crossing the Line”, “Australian Woman”) and “Papuan dresses.” are as printed (crop subagent).
- Two descriptions corrected after the crops (p0137, p0175).
- Spot-read (Opus subagent): 13 changes — æ restored in four Latin names where the corrections pass and judge had made œ
  (Petrœca stays œ, Petroeca on p0120 as printed); “Nelsôn” (p. 79) marked `[[corr]]`; straight apostrophes in dialect curled;
  small capitals on the title page; en dashes in the contents. Dialect forms (stoppin’, ’ungry, har, ’andsome) are the author's.
- p0220 (p. 202): the lower right corner is torn away (eight line ends; missed by the scan check, no 〓 in the draft); the
  spot-read inferred the letters as `[[supplied]]`; the session read them on the UC copy (incidentsofcolle00dentrich, page n219):
  all eight as inferred, so typed plain and said in `notes_on_text`.
- `keep_hyphens`: tail-feathers (p0059), reddish-brown (p0204).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| 1 | 2026-12-02 | preflight PASS: v1 — 0 to fix, 0 waived — tools@1be229ea | 30/30; 0 real errors in 6 pages (p0100, p0108, p0125, p0143, p0245, p0276) | spot-read: 13 changes (æ restored, a misprint marked); a torn corner read from another scan |
| draft | 2026-12-02 | Opus | 283 | 18.90 | no refusals, no errors |
| corrections | 2026-12-02 | Sonnet | 283 | 9.45 | 51 changes (27 pictures moved mid-sentence) |
| judge | 2026-12-02 | Opus | 47 spots | 1.17 | 43 verified (picture moves; ligatures æ/œ to settle), 3 draft, 1 picture kept |
| audit | 2026-12-02 | Opus | 6 pages | 0.36 | 30/30, 0 candidates |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Known issues
