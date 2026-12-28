# Untrodden Paths in Roumania — Mrs. Walker [Mary Adelaide Walker] (1888)

IA: untroddenpathsin00walk_0 (Getty Research Institute; 382 leaves, 350 ppi). Other scans: untroddenpathsin00walk (Toronto, 410 leaves): compare for plates.
Eligibility: re-checked 2026-11-29: vetted the same day (queue row); web search: print-on-demand reprints and the Spectator review of 1889 only.

## Status
Published v1 2026-11-29.

## Page map
p0000, p0381 colour cards (hidden) · p0001–p0003 cover, pastedowns (p0003 an 1894 prize label) · p0004 blank · p0005 half-title · p0006 Getty "Digitized by" leaf (not drafted; waive) · p0007 blank (not drafted) · p0008 frontispiece "Summer Palace at Sinaïa" (sideways; verso not scanned in either IA copy) · p0009 title · p0010 imprint · p0011–p0014 Introduction (vii–x; leaf = page + 4; pp. v–vi are the frontispiece leaf, absent in both copies) · p0015–p0020 Contents (xi–xvi, chapter summaries) · p0021 part title MOLDAVIA (p. 1) · p0022 blank · p0023 = p. 3, head-piece picture, the book's title, Chapter I (leaf = page + 20 to the end) · p0177 part title WALLACHIA (p. 157) · p0375 = p. 355, THE END · p0376–p0380 endpapers, barcode, back cover.
Chapters (leaf/page): I 23/3, II 40/20, III 53/33, IV 73/53 (mid-page), V 84/64, VI 107/87, VII 122/102, VIII 138/118 (mid-page), IX 153/133, X 179/159, XI 203/183, XII 220/200, XIII 263/243, XIV 293/273, XV 313/293, XVI 350/330.
Pictures: frontispiece p0008; full-page pictures on text pages, sideways, no folio: p0085 (p. 65) "Agàpia and the Monastery of Niamtz", p0127 (p. 107) "Veratic"; about 70 leaves with pictures in the text (many with hand-lettered titles inside the drawing and an "M.W." monogram), tail-pieces (p0072, p0176, p0312 …).
Type: running heads; signature marks; chapter summaries; unnumbered section subheads in capitals; about 15 footnotes (¹); ballad translations in ch. III; italic small-type verse p0366; quotations from Ubicini, Samuelson in body type; many accented names (Maïca, Agàpia, Horézu, Duräu, Hangŭ, Sinaïa, Trei Jërahi); French dialogue in italic. No list of illustrations, index, errata or advertisements. Broken type at a line start on p0297 ("timber").
Scan check: all 10 sheets and about 20 leaves at full size (Opus subagent, 2026-11-29); front matter compared with the Toronto copy (same leaves); frontispiece, title, MOLDAVIA and Chapter I opened by the session: good.

## Decisions
- `pages/` from `judge/`; `move_pictures.py` moved 38 pictures the verifier had put mid-paragraph; a picture duplicated by the judge on p0103 removed; "They have[[cont]]a" on p0161 (a join left by the move) repaired.
- The head-piece of Chapter I (bordeïs at Galatz) after the head-title "Untrodden Paths in Roumania." (kind `front`), above `# Chapter I`; the Adam gate drawing (p0073) after Chapter IV's heading and summary (it shows that chapter's subject).
- Hand-lettered titles on the drawings (read by the crop subagent, uncertain ones checked by spot-read A on full-size leaves) given as `[[caption]]` lines on 67 pictures; not for the three wall-painting drawings with inscriptions (p0212, p0267, p0268), the three pictures with type captions, or p0180 (second line of the lettering not printed). The readings are in `drawing-titles.tsv`.
- Parts MOLDAVIA and WALLACHIA nest the chapters; `"toc": {"subtitles": "all"}` (the printed contents give the summaries in full).
- Period 1884–87: June 1884 (ch. IV), June–July 1887 (chs. X, XIII), from the text (spot-read A).
- Cover: the title page (the front cover has no readable title).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| Draft | 2026-11-29 | Opus | 369 (5, 8–375) | 24.48 | no refusals, no 〓 |
| Corrections | 2026-11-29 | Sonnet | 369 | 12.27 | 49 changes; 19 [[cont]] with pictures |
| Judge | 2026-11-29 | Opus | 45 spots | 1.16 | verified 41, draft 2, by hand 2 (pictures) |
| Crops | 2026-11-29 | Opus subagent | 78 + cover | — | about 40 redone after looking; titles read |
| Spot-read A | 2026-11-29 | Opus subagent | front matter, contents, openings, subheads, notes, verse, captions, accents | — | 18 edits (2 printed errors marked, 16 straight apostrophes) |
| Spot-read B | 2026-11-29 | Opus subagent | `tess.txt` 181 words, 20 pitch | — | 1 printed error marked |
| Audit | 2026-11-29 | Opus | 6 | 0.34 | 30/30; 0 candidates |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-29 | PASS: untrodden-paths-roumania-walker v1 — 0 to fix, 2 waived; to look at: hyphen-joins 6, contents 16, accents 27, rare-forms 3, serial-commas 3 — tools@ee938a19 2026-11-29 | 30/30; 0 real errors of 6 pages | waivers: p0006 (Getty leaf), p0007 (blank); rendered look: the Chapter I head-piece had been lost with the head-title (moved after the chapter's summary); end ornament lightened and listed in `ornaments` |
| 2 | 2026-12-29 | preflight PASS: untrodden-paths-roumania-walker v2 — 0 to fix, 2 waived; to look at: hyphen-joins 6, contents 16, openings 1, accents 27, rare-forms 2, serial-commas 3, closed-compounds 8 — tools@36b78c6f9 2026-12-28 | as before (text unchanged except listed fixes) | Marked 1 printer’s error of a tripled or wrong letter, reported by a reader. |

## Known issues
- Uncertain readings of hand-lettering kept as read: p0076 “At Adam” (perhaps “St Adam”), p0183 “Cöltea”, p0217 “Dimitri” (perhaps “Dimitru”), p0151 “Nalé”.
