# Rough and Smooth; or, Ho! for an Australian Gold Field — Mrs. A. Campbell (1865)

IA: roughsmoothorhof00camp (University of Toronto, Thomas Fisher library; 148 leaves). Second copy of the same edition: roughandsmootho00campgoog (Google).

## Status
Stage reached: structure pass, spot-read, reading for sense, metadata, and rendered look done 2026-12-24; preflight fails only on `audit` (no re-transcription check yet).
Next step: the re-transcription check (`tools/quality_audit.py sample wip/rough-and-smooth-campbell/check --book wip/rough-and-smooth-campbell`, workflow §7), its record in `book.json`, preflight again, `tools/publish.py`.
Half-finished: nothing.

## Page map
p0000 colour card · p0001 cover (gilt title too faded to read) · p0002 IA notice · p0003–4 blank · p0005 title page · p0006 its verso (pencil shelf-mark, not print) · p0006a half-title, p0006b preface, p0006c contents (Google copy, leaves n9, n11, n13; the Toronto copy lacks them; `source.extra_leaves`) · p0007 = printed 5 (offset 2) to p0140 = 138, the last page · p0141–145 blank leaves · p0146 back cover · p0147 colour card.
`hidden_leaves` [0, 147] is right: IA page n48 is p0049, printed p. 47; Google n9, n11, n13 looked at too (2026-12-24).
No illustrations. `images/cover.jpg` is the title page, cropped below the library mark at the top left; an accession number in ink between the author and the place could not be cropped out.

## Decisions
- Contents: chapter numbers with the chapters' summaries (`toc.subtitles: all`), as in the printed contents.
- The book's title above Chapter I is a `front` division of its own. The half-title follows the title page in the book: kind `front`, left out.
- The dotted ornaments at the ends of chapters are not marked; the short rule on p. 138 is a `[[break]]`.
- The letters on pp. 55–56 and 135–138 are in the text type at full measure: plain paragraphs, no `<blockquote>`. Rows of asterisks are typed inline, as many as printed; the text after the row under “My Dear C.” starts flush, so it is the same paragraph.
- `[[corr]]` (12): breadfast (p. 32), “disturbance,” before a capital (50), “night” without a stop (60), was was (63), anded (64), tbe (74), “provisions” without a stop (86), the the (104), dysentry (113; “dysentery” twice elsewhere), a closing quotation mark missing after “World.” (129), habour (133), “spoken off” (136). Each looked at on a crop; pp. 50, 60, 64, 86 also on the Google copy.
- p. 109 “pleas | ing”: the line-end hyphen did not print; joined without a mark.
- Left as printed, though odd: authoritive (21), “greatest of uneasiness” (41), “first twenty-fours” (50), harrassed (58), “low bow” and bruizing (61), “attempt it” (64), “Oh, dear?” (82), “telling them not come” (93), “there was general roar” (105), gallopping (106), canvass (111), “that is?” (111), casnana (121), “Mrs M.” (129), Magellen, Obediah, Van Dieman, opthalmia (twice), Opththalmia (contents and ch. XI), Baily/Bailey, Barkly/Barkley, Wangaratta/Wanganatta.
- p. 100 “blows.”: a faint mark above the stop in both copies, not a colon. p. 105 “house-warming.”: the stop has a slight tail in both copies; taken as a stop.
- tess.txt: all 59 word items looked at on crops; one real (breadfast, silently corrected by the draft), the rest specks and worn type. The 9 passage items are the contents page and chapter summaries, all present in print.
- The whole text compared by script, punctuation included, with the OCR texts of both copies; every place where the two agreed against the page files was looked at. The whole text read once for sense.
- keep_hyphens: p0107 (“gold-fields”). The other page-end hyphens are joined.
- Period 1852–54: 1852 is printed; Melbourne April 1853, nearly nine months at the Ovens, five months home (pp. 43, 114, 135). “Isabella” is from the queue row, not from the book.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-24 | Opus | 138 | see `draft/log.jsonl` | |
| structure pass and spot-read | 2026-12-24 | Opus subagent | all | – | |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | preflight PASS: rough-and-smooth-campbell v1 — 0 to fix, 0 waived; to look at: hyphen-joins 4, openings 2, serial-commas 4, missing-stop 3 — tools@6abb28241 2026-12-24 | re-transcription 0 errors / 21 pages / 6,624 words (1 differences, 0 fixed) | First publication. |

## Known issues
None.
