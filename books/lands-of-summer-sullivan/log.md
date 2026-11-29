# Lands of Summer — T. R. Sullivan (1908)

IA: landsofsummer00sull (Library of Congress copyright deposit; 274 leaves, 500 ppi colour).
Eligibility: re-checked 2026-11-29: vetted the same day by an Opus subagent (queue row).

## Status
Published v1 2026-11-29.

## Page map
p0000, p0273 colour charts · p0001 front cover (oval medallion) · p0002 LoC bookplate · p0003–p0006 blank · p0007 half-title · p0010 frontispiece (Olympia) · p0011 title (Tennyson motto) · p0012 copyright · p0013 dedication · p0015 contents · p0017 list of illustrations · leaf = page + 18 throughout (p0019 = p. 1) · each chapter: part-title leaf, a plate counted in the pagination, then the text page with a round head-piece photograph: I 19/20/21, II 55/56/57, III 111/112/113, IV 159/160/161, V 193/194/195, VI 227/228/229, VII 247/248/249 (plates of I–V sideways) · p0267 = p. 249 last text page · p0268 Riverside Press imprint · p0269–p0272 blanks, back cover.
Illustrations (15, none captioned on the plate; titles only in the list): Olympia p0010; Near Taormina p0020; Temple at Girgenti p0021; Temple of Apollo, Corinth p0056; The Parthenon p0057; Near Poppi p0112; Poppi, Casentino Valley p0113; Church Cloister near Ardesio p0160; Colleoni's Castle of Malpaga p0161; Piazza Umberto I, Asti p0194; Statue of Vittorio Alfieri, by Vini p0195; Post-town of Vagliagli p0228; Sabbioneta p0229; Manor-house of Dievole p0248; Outer Avenue of Dievole p0249.
Type: italic running heads; chapter titles in italic display; roman-numeral sections; verse quotations in small type (p0021, 0051, 0140, 0200, 0213, 0214, 0223, 0255); a footnote p. 182; Italian words in italic, Italian verse with accents; Æ ligature. No Greek script.
Scan check: all 7 sheets and 20 leaves at full size (Opus subagent, 2026-11-29): good.

## Decisions
- `pages/` from `judge/`; p0015 (contents) from the draft (the verifier's small-capital splitting, which the judge could not undo).
- Each chapter: the divisional leaf's `#` heading is the chapter heading; the title repeated on the first text page is a `[[center]] <i>…</i>` line, so that the plate between them stays in the chapter.
- Plates without captions (titles only in the list): no `[[caption]]` added; alt text from the descriptions (assumed; captions from the list could be added in a later version).
- Cover: the title page (the front cover has no readable title). Title-page device cropped by the session.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| Draft | 2026-11-29 | Opus | 262 (7–268) | 16.38 | no refusals, no 〓 |
| Corrections | 2026-11-29 | Sonnet | 262 | 8.34 | 26 changes |
| Judge | 2026-11-29 | Opus | 23 spots | 0.17 | draft 20, verified 1, by hand 2 (contents) |
| Crops | 2026-11-29 | Opus subagent | 15 + cover | — | 5 sideways plates turned |
| Spot-read | 2026-11-29 | Opus subagent | front matter, openings, verse, note, accents, tess 7 | — | 10 edits |
| Audit | 2026-11-29 | Opus | 6 | 0.33 | 30/30; 0 candidates |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-29 | PASS: lands-of-summer-sullivan v1 — 0 to fix, 0 waived; to look at: hyphen-joins 8, joins 1, verse-joins 1, accents 1 — tools@ff0c8054 2026-11-29 | 30/30; 0 real errors of 6 pages | keep_hyphens p0143, p0202 (spot-read); rendered look: p0020's description was of another picture (fixed), the title-page device trimmed and listed in `ornaments`; head-piece photographs at full column width (left) |

## Known issues
- Verse in small type with a half-line indent on its first line (pp. 33, 205) is set without that indent (the markup has no such indent).
- p0268 prints “CAMBRIDGE . MASSACHUSETTS” with a spaced point; typed with modern spacing.
