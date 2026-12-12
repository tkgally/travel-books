# China to Peru over the Andes — Mrs. Howard Vincent (1894)

IA: chinatoperuovera00vinc_0 (Getty Research Institute; 500 ppi). Other scan: chinatoperuovera00vincuoft (Toronto, 300 ppi).
Eligibility: vetted 2026-12-12 (Opus subagent); re-checked 2026-12-12: one web search found a catalogue record only; pg_catalog.csv has her two other books, not this one.

## Status
Stage reached: (b) draft, corrections, judge done (2026-12-12); `pages/` made from `judge/` (no length or picture differences against the draft); all 16 plates, the map and the cover cropped (Opus subagent, looked at; `images/`). No book.json yet.
Next steps:
1. Judge spots to settle on crops (spot-read): p0039 “Custódio” (accent printed?), p0302 “forthcoming A” (is “A” printed?), p0353 “$59.54” (point or a raised dot ·?); review's not-applied p0052 “inside the” vs “inside a pod.”
2. **Structure of the appendices** (pp. 219–326, p0267–p0377): the models typed the headings unevenly (`#`, `##`, `###`; some appendix numbers as headings, some not). Make it: p0267 “# Appendix” with its `[[subtitle]] By Colonel Howard Vincent, C.B., M.P.` and the note on where the letters appeared; each appendix I–XVI a `#` heading “I.” … “XVI.” with its title as `[[subtitle]]` where printed (titles in the printed contents p0018: I To the Land of Revolutions, II British South America Won and Lost, III The Paris of the West, IV Argentine Politics, V Argentine Travelling in 1827, VI Over the Cordillera, VII The English of the Pacific, VIII The Nitrate Fields of Chili, IX Peru and the Peruvians, X Venezuela and England, XI The West Indies, XII British Interests in Brazil, XIII British Commercial Interests in Argentina, XIV British Trade in Chili, XV British Interests in Peru, XVI The Panama Canal) — check each opening on the scan (is “I.” printed for the first? are the titles printed at the heads or only in the contents? if only in the contents, give `toc_title`); p0331 “British Commercial Interests in South America.” is a part heading before XII (a `#` part with XII–XVI under it, or a centred line: decide on the scan); side-heads inside appendices stay `##` (make the `###` on p0350, p0366 `##`); `divisions`: appendices kind `appendix`.
3. p0023 “# China to Peru.” above Chapter I: `front` division n 1 (as *The Real Siberia*). Advertisements p0386–p0388 (`# Works` on p0387): kind `advertisements`; the incomplete Sampson Low catalogue (p0389–p0416) was not drafted: say so in `omitted_from_reading`/`notes_on_text`. p0007 (IA placeholder for the frontispiece verso): waiver for `leaves`. Frontispiece p0008-1 (`frontispiece`). Map p0022-1: bound after the contents; `frontispiece` list form puts it at the head of Chapter I (say so in notes_on_text).
4. book.json (keys: notes/book-json.md): title “China to Peru over the Andes”, subtitle “A Journey through South America”, author Mrs. Howard Vincent [Ethel Gwendoline Vincent] with Col. Howard Vincent's reports and letters (an author entry with role? — he wrote the appendices: list him as a second author), London, Sampson Low, Marston & Company, 1894; regions Brazil, Argentina, Chile, Peru, Panama, Cape Verde (frontispiece; St. Vincent), Jamaica/West Indies as the text shows; period 1893.
5. Spot-read (Opus subagent; front matter, footnotes, tables in the appendices, the Spanish epitaph p0071, every preflight look item, tess_compare items; the advertisements p0386–p0388), `quality_audit.py` sample/read/compare/decide/todo, preflight, build, rendered look, publish (workflow §7–8).
Meter at this checkpoint: about 50% of the window (session of 2026-12-12).

## Page map
p0000 colour card (hidden) · p0001 front cover (pictorial) · p0002–p0004 endpapers · p0005 half-title · p0006 blank · p0007 IA placeholder (verso of the frontispiece) · p0008 frontispiece “St. Vincent, Cape de Verd Islands” (sideways) · p0009–p0010 hidden shots of the open book · p0011 title page · p0012 blank · p0013 dedication (to the people of Central Sheffield) · p0014 blank · p0015 preface (signed, 31 May 1894; Johnson epigraph) · p0016 blank · p0017–p0018 contents · p0019 list of illustrations · p0020–p0021 blank · p0022 map (“Map to Mrs. Howard Vincent's ‘China to Peru’ 1894”, opened on one leaf) · p0023 = printed 1, Chapter I (offset 22; +2 after each plate leaf; 52 from p. 323).
Chapters: I p0023, II p0036, III p0054, IV p0083, V p0117, VI p0156, VII p0185, VIII p0209, IX p0244; narrative ends p0266 (p. 218). Appendices (by Col. Howard Vincent): I p0267 (p. 219), II p0281, III p0288, IV p0292, V p0298, VI p0300, VII p0304, VIII p0309, IX p0315, X p0320, XI p0325, XII p0331, XIII p0339, XIV p0350, XV p0357, XVI p0366; last text page p0377 (p. 325) · p0378 blank · index p0379–p0385 (pp. 327–333) · p0386–p0388 advertisements of the Vincents' books · p0389–p0416 Sampson Low catalogue (incomplete in the scan: pp. 4–5 shot twice, pp. 2–3 and 6–7 missing): not drafted · p0417–p0418 endpapers · p0419 back cover · p0420 edge shot · p0421 colour card (hidden).
Plates (blank verso next leaf): p0029 Pernambuco, p0047 Corcovado and the Sugarloaf, p0067 Plaza Libertad Buenos Ayres, p0097 Rosario de Santa Fé, p0133 Posada on the Andes, p0143 Road over the Andes (upright), p0159 Santiago de Chili, p0171 Bridge on the Valparaiso and Santiago Railway, p0175 The Esplanade Valparaiso, p0197 Nitrate Works, p0221 Scene on the Oroya Railroad (upright), p0229 Monte Meiggs (upright), p0247 Panama Canal Company's Hospital, p0367 Panama Canal Works, p0373 View of the Panama Canal; the others sideways.
Footnotes mostly in the appendices; tables of duties and trade figures in the appendices (e.g. p0353); a Spanish verse epitaph p0071.
Scan check: 2026-12-12, all 11 contact sheets, front matter, every plate, the map, the index start and the advertisements at full size; running heads by OCR on every leaf (Opus subagent), and folios by tesseract (session): continuous. Problems: none in the book (the catalogue at the end is incomplete).

## Decisions
- Appendices: each `# N.` with its printed title as `[[subtitle]]`; Appendix I has no printed numeral (its title is a side-head under “Appendix / By Colonel Howard Vincent”), so its division has `toc_title` “Appendix I. To the Land of Revolutions”; every appendix `toc_title` “Appendix N. Title”. “British Commercial Interests in South America” (p0331) a part before XII–XVI (the compiler does not nest them: kind set explicitly; the contents list it flat). Side-heads `##` in plain title case (printed in small capitals). The footnote of the part heading moved before “# XII.”.
- The map (p0022, after the list of illustrations) placed at the head of Chapter I by `frontispiece` (list form); the frontispiece p0008. p0007 (IA placeholder) waived. Two authors: Mrs. Howard Vincent and Col. Howard Vincent (the appendices).
- The Sampson Low catalogue (p0389–p0416) is incomplete in the scan and was not drafted; the Vincents' own advertisement pages (p0386–p0388) are in the JSON.
- `keep_hyphens`: p0045 mountain-side (the book has “mountain side” as two words, never closed), p0112 Spanish-American.
- A sentence running on after the customs table (p0353 “or nearly 6l.”) cannot be marked (`[[cont]]` only after verse and quotations): a paragraph of its own (known issue).
- Spot-reads (two Opus subagents): 9 edits in the narrative (title-page lineation, two printer's errors marked: Corcorado, Esplanale; two accents removed that were specks), about 30 in the appendices, index and advertisements (four printer's errors marked: missing stop, I→If, monoply, receded→Preceded; signatures in capitals and small capitals; a verse couplet; a run-on after the parliamentary question). The book mixes full stops and raised dots as decimal points: typed as printed.
- Re-transcription check (24 pages): 1 error, “gun-boats” where the line-end split should be joined (the book prints gunboat(s) closed 9 times); fixed. Five side-head differences are the style rule (plain title case).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-12 | opus | 381 | 27.57 | no refusals, no 〓 |
| corrections | 2026-12-12 | sonnet | 381 | 13.54 | 2 word, 8 punctuation, 14 markup changes; 1 not applied |
| check read | 2026-12-12 | opus | 24 | 2.64 | 1 error (gun-boats), fixed |
| judge | 2026-12-12 | opus | 10 spots | 0.45 | draft 10 (6 are appendix heading levels, for the structure pass) |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Known issues
- p0353: the sentence after the customs table is a paragraph of its own (a run-on after a table has no markup).
