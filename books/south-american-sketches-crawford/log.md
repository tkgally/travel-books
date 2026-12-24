# South American Sketches — Robert Crawford (1898)

IA: southamericanske00crawrich (University of California Libraries; 314 leaves).

## Status
Stage reached: structure pass, tables, front matter, and spot-read done 2026-12-24; preflight fails only on `audit` (no re-transcription check yet).
Next step: rendered look, then the re-transcription check (`tools/quality_audit.py sample wip/south-american-sketches-crawford/check --book wip/south-american-sketches-crawford`, workflow §7), its record in `book.json`, preflight again, `tools/publish.py`.
Half-finished: nothing.

## Page map
The scan's files are numbered from 0001 (no 0000, no 0311). `hidden_leaves` is [0], not the empty list of leaves.json: IA page n26 is p0027 (checked with two page images, 2026-12-24).
p0001 cover · p0002–3 stray images of pp. 116–117 (they come again in their place, p0142–3) · p0004 library book-plate · p0005 blank · p0006 IA card · p0007–8 notices of the author's other books · p0009 half-title · p0010 more notices · p0011 title page · p0012 its verso · p0013–14 preface (vii–viii) · p0015–26 contents (ix–xx) · p0027 = printed 1 (offset 26) to p0301 = 275 · p0302 table of railways, sideways (= p. 276, unnumbered) · p0303–6 = 277–280 · p0307–15 blank leaf, date slip, back cover, colour cards, white images: not part of the book.
No illustrations. `images/cover.jpg` is the front cover (title readable).

## Decisions
- Contents: chapter numbers and titles, as the chapters print them; the topics listed in the printed contents stay in the JSON (`toc.subtitles` not needed).
- The book's title above Chapter I is a `front` division of its own. The table of railways (p0302) is a `##` section at the end of Chapter XXIII, not an entry of the contents (the printed contents does not list it).
- Table p0302: every figure read on the full-resolution leaf; the columns add up to the printed totals. Table p0282 read on the full-resolution leaf.
- `[[corr]]`: “fragra t” (p. 36, letter not printed), full stop missing at the end of a paragraph after “ardour” (p. 208) and “incalculable” (p. 237).
- Left as printed, though odd: “waiting for it to flow past. I determined” (p. 116: a comma seems meant), “legal professions” (p. 134), “three hours rest” (p. 61), “one-sixth of total” (p. 257), “smallarms” and “midwinter” in the contents (text: “small-arms”, “mid-winter”), “In mĕdio” in the contents (text: “in medio”).
- Hyphens at line ends: “Hot-bed” (p. x), “stand-still” (p. 264) restored, as the book prints them in mid-line; at page ends kept in “camping-ground”, “sluice-gates”, “perfectly-shaped”; “thundercloud” joined.
- tess.txt: all 44 word items (reader's marks, æ, ñ, broken c and e), 26 passage items (contents pages, running heads, stamps, the sideways table), and 16 pitch items (front matter in small type) settled on the scan: no error of the text among them.
- Paragraph breaks compared with the line indents in Tesseract's output on every page: all agree. The whole text was read once for sense.
- The preface says that some incidents are not the author's own experience: said in the summary.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-24 | Opus | 300 | see `draft/log.jsonl` | |
| structure pass and spot-read | 2026-12-24 | Opus subagent | all | – | |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | preflight PASS: south-american-sketches-crawford v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, contents 24, openings 1, accents 1, serial-commas 3, closed-compounds 2 — tools@da585f427 2026-12-24 | re-transcription 0 errors / 21 pages / 4,184 words (0 differences, 0 fixed) | First publication. |

## Known issues
None.
