# A Visit to India, China, and Japan, in the Year 1853 — Bayard Taylor (1855)

IA: visittoindiachin02tayl (Library of Congress; 568 images, 500 ppi). First edition (1855). JATSI 1.
Eligibility: JATSI (queue row; vetted 2026-12-10); re-checked 2026-12-14 (session): web search, no free text. The Ganesha/Synapse facsimile (2002) sets its order only.

## Status
Published v1 2026-12-14.

## Page map
Printed page = leaf − 18 throughout (p0031 = p. 13 … p0557 = p. 539); roman: p0013 = iii (printed title), p0017–p0029 = v–xvii, p0030 blank (xviii).
p0001 front cover (no title) · p0002–p0007 endpapers, blanks · p0008 frontispiece (sideways: “The Valley of A… in Loo-Choo”, Taylor del., Duthie sc.) · p0009–p0010 hidden tissue shots (left out) · p0011 engraved title (Taj Mahal vignette) · p0012 blank · p0013 printed title (LC stamps, pencil marks) · p0014 copyright · p0015 dedication to Charles A. Dana · p0017–p0020 preface (v–viii) · p0021–p0029 contents with chapter summaries (ix–xvii) · text p0031–p0557, 44 chapters: I–X 31, 52, 63, 73, 80, 97, 110, 119, 134, 148; XI–XX 161, 178, 189, 200, 211, 221, 232, 247, 257, 268; XXI–XXX 280, 293, 305, 315, 323, 339, 357, 367, 378, 388; XXXI–XL 407, 416, 428, 442, 451, 463, 474, 484, 492, 504; XLI–XLIV 518, 529, 538, 552 · p0558–p0567 blanks, endpapers, back cover, cards.
Pictures: frontispiece p0008; engraved title p0011 (vignette). No others.
Specials: chapter heads with a title, subtitle and summary in small type; footnotes; notes in small type at chapter ends (p0321, p0461); dated journal entries from ch. XXV (Shanghai); verse (p0060, 0088, 0177, 0266 German, 0296, 0347, long poem p0549); italic Hindustani words; degree signs. Printed folio “11” for 117 (p0135).
Cover picture: the engraved title p0011 (the cover has no title).
Scan check: all sheets, every folio, front-matter joins (Opus subagent, 2026-12-14): PASS.

## Decisions
- Draft and corrections on leaves 8, 11–557 (the hidden tissue shots p0009–p0010 left out; `source.hidden_leaves` from leaves.json); no refusals. p0030 (a blank verso) was drafted as a made-up contents page from show-through: set `[[blank]]`.
- Divisions: engraved title p0011 (front, left out; its vignette cropped as p0011-1, the cover picture is the whole engraved title), frontispiece p0008 moved to the title page p0013, dedication, preface, contents (left out), head-title above Chapter I (front), 44 chapters (title and summary as two `[[subtitle]]` lines; contents entries “Chapter N. Title”). Chapter XI's printed title ends in a comma (a wrong sort): kept in the heading, `toc_title` without it.
- Spot-reads (two Opus subagents at once, one on tess_compare's 281 items): about 25 printer's errors marked (dropped letters: tweny, spendid, agreeabe, gound, ocasion, encirling, ackowledge, greaty, blosom, entrace, dfficulty; wlth; the the; four missing full stops; two quotation marks; an unprinted f); Missisippi (a name) and shekh kept; contents and chapter summaries matched one by one; four closed compounds re-hyphenated; the small-type notes at the ends of chapters XXIV and XXXV made blockquotes; folios 117 and 454; the contents' page numbers 486 and 500, cut at the leaf edge, supplied.
- `keep_hyphens`: south-west, one-horse, Fan-kwei (the italic hyphen at p0513 moved outside the tags).
- Rendered look (Opus subagent): “Fan- kwei” fixed; four chapter openings plain in print (IV, V, VII, XXX), kept.
- Re-transcription check: 17 pages, 5,146 words, 2 differences (the cut contents figures), 0 errors.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-14 | opus | 548 | 39.17 | no errors, no refusals; 〓 on 4 pages |
| corrections | 2026-12-14 | sonnet | 548 | 19.00 | 35 changes |
| judge | 2026-12-14 | opus | 21 spots | 0.87 | draft 15, verifier 6 |
| re-transcription check | 2026-12-14 | opus | 17 pages, 5,146 words | 1.84 | 2 differences, 0 errors |

Total Claude cost (API-equivalent, headless runs): $60.88.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-14 | preflight PASS: visit-to-india-china-japan-taylor v1 — 0 to fix, 0 waived; to look at: hyphen-joins 12, caption-tail 1, openings 4, accents 9, misprints 1, rare-forms 3, serial-commas 2, doubled-words 1, closed-compounds 13, missing-stop 1 — tools@a3f81f378 2026-12-14 | re-transcription 0 errors / 17 pages / 5,146 words (2 differences) | spot-reads as above |
| 2 | 2026-12-22 | preflight PASS: visit-to-india-china-japan-taylor v2 — 0 to fix, 0 waived; to look at: hyphen-joins 12, caption-tail 1, openings 4, accents 9, misprints 1, rare-forms 4, serial-commas 2, doubled-words 1, closed-compounds 13, missing-stop 1 — tools@34e5fc452 2026-12-22 | as before (text unchanged except listed fixes) | A printer’s error marked and corrected: “wth” for “with”. |

## Known issues
- “of the ——th” (p0275–p0276): the page join is compiled without the space before the dash (the compiler closes up a dash at a page start).
- The chapter-end notes in small type are shown as blockquotes, near body size.
