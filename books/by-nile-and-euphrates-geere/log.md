# By Nile and Euphrates — H. Valentine Geere (1904)

IA: bynileeuphratesr00geeruoft (University of Toronto; 450 leaves). Second scan of the same edition used for three plates: bynileeuphratesr00geer (University of California).
Eligibility: queue row, vetted 2026-12-24.

## Status
Stage reached 2026-12-25: draft, page map, crops, structure pass, spot-read, metadata done; preflight fails only for the missing re-transcription check.
Next step: rendered look, then `tools/quality_audit.py sample wip/by-nile-and-euphrates-geere/check --book wip/by-nile-and-euphrates-geere` and the rest of workflow §7.

## Page map
See scan-check.md. IA viewer page n = leaf − 1 (there is no leaf 0): n189 looked at 2026-12-25, it is p0190 (Chapter X); so 0 is in `source.hidden_leaves`.
p0007 is IA's "Digitized by" leaf: left out, waived in `leaves`.

## Decisions
- Contents: no printed contents, nineteen chapters with numerals only. The headings stay `# I` … `# XIX`; each has a `toc_title` of the editor's (place, subject, year). Chapter XIV (55,000 characters) is split into four sections with the editor's titles; the others (14,000 to 40,000) stay one page each. Said in `notes_on_text`.
- The book's title above Chapter I (p0019) is a `front` division of its own, left out of the editions.
- `leaf_order`: the plates p0038 and p0076 face the first pages of Chapters II and IV and are read after those pages, so that they stand in the chapter they belong to.
- Plates from the University of California copy: p0192 (Nippur plan, whole; p0193, its right half in the Toronto scan, is `[[blank]]`), p0212, p0278. The keys of the three plans are second `[[caption]]` lines; the Nippur key was read on p0193, where it is sharp ("Ziggurrat" there is as printed).
- Glossary: a two-column table over four pages, division kind `glossary`; leader dots left out.
- Whole text read for sense 2026-12-25 (Opus subagent); front matter, all pages with footnotes, verse, inscription, glossary, and index compared with the scan line by line; p0213 compared word for word with n210 of the University of California copy (no difference). All `[[cont]]` marks agree with the first-line indents (script on the tesseract line boxes).
- `tess.txt`: all 128 word items looked at on crops, each tesseract's misreading (italics); passage, pitch, and close-line items are plate captions, the blurred note on p0213, and the small type of the list of illustrations, plan key, glossary, and index.
- Transcription errors corrected: p0117 “melée” (acute; checked on the other copy), p0271 and p0424 brackets upright, p0165 “lookout” and p0361 “shipbuilding” (line-end hyphens; the book prints both closed in mid-line).
- `[[corr]]`: 7. p0344 “firenghis” (apostrophe missing), p0362 “fairy” for fairly, full stops missing or printed as commas at entry ends in the glossary (p0434, two) and the index (p0438 two, p0440 one).
- Left as printed: “such terribly, unclean things” (p. 235), “proferred” (p. 246), “frustrum” (p. 249), “all traveller’s accounts” (p. 269), “metal” for mettle (p. 177), “barbary” for barberry (p. 315), “Shat en-Nil” (p. 145), index “Abud el, Gumbar”, “Koldeway”, “Ennis Pasha”, “Naram Sin”; “serdab” (plan key) and “Madan” (index) without accents; double quotation marks inside the quoted diary on pp. 327–328.
- `keep_hyphens`: p0301 (Hayghan-the-Greater).
- Author's dates not found (one web search; IA record gives none).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| Structure, spot-read, metadata | 2026-12-25 | Opus subagent | all | – | whole text read |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-25 | preflight PASS: by-nile-and-euphrates-geere v1 — 0 to fix, 1 waived; to look at: hyphen-joins 3, openings 1, accents 2, serial-commas 5, doubled-words 1, closed-compounds 1 — tools@6a8a233b4 2026-12-25 | re-transcription 0 errors / 21 pages / 5,541 words (0 differences, 0 fixed) | First publication. |

## Known issues
