# From Saranac to the Marquesas and Beyond — Mrs. M. I. Stevenson (1903)

IA: fromsaranactomar00stevuoft (University of Toronto, Robarts; 404 leaves, 400 ppi). Fallback scan: fromsaranactomar00stevrich.
Eligibility: re-checked 2026-11-30: web search of title + reprint finds only print-on-demand copies (Legare Street 2023,
Blackwell's facsimile 2010, a 358-page paperback); no modern edition, no free reading text (vetting of 2026-11-29 in the queue row).

## Status
Stage reached: (b) draft, Sonnet pass, judge (50 spots: 44 draft — letter openings in full capitals, as printed, checked on a
crop — 5 verified, 1 catalogue), `pages/` made, structure and contents done, preflight run (FAIL only on the audit). Spot-read
(Opus subagent) running. Next: settle its report, preflight, build and look, `audit_sample.py --n 6`, publish.
Meter at this checkpoint: 23% (229,125), 0.5 h.

## Page map
p0001 cover (plain cloth, no title: picture = title page) · p0002 bookplate · p0003–p0004 inscription, a copied press notice ·
p0005 half-title (handwriting over it) · p0006–p0007 blanks · p0008 frontispiece (Colinton Manse, with verse) · p0009–p0010 tissue
guard (not drafted) · p0011 title (iii) · **p0011a dedication (v), from fromsaranactomar00stevrich n10** (the Toronto copy's leaf
iv–v was not photographed; its verso and the title verso are blank) · p0012 epigraph, R.L.S. (vi) · p0013 contents (vii) · p0014
list of illustrations (viii) · p0015–p0026 introduction ix–xx (G. W. Balfour; a postscript signed M. C. B. with verse) · p0027 blank ·
p0028 plate G. W. Balfour (faces p. 1) · p0029 Part I, p. 1 · p0089 Part II, p. 59 · p0278 Conclusion, p. 240 · p0299–p0350 Notes
pp. 259–310 (89 numbered endnotes) · p0351–p0353 Index 311–313 · p0354–p0356 blanks · p0357–p0394 Methuen catalogue (Oct. 1908;
pp. 2–3 missing, not needed) · p0395 spine label · p0396 repeat of catalogue p. 40 · p0397–p0400 endpapers, pocket, back cover ·
p0402–p0403 colour targets · p0404 blank.
Offsets (leaf − page): 1–48: 28 · 49–96: 30 · 97–144: 32 · 145–192: 34 · 193–224: 36 · 225–256: 38 · 257–313: 40.
Plates (blank versos): p0008 frontispiece · p0028 G. W. Balfour · p0077 M. I. Balfour at 15 · p0127 Jane Whyte Balfour ·
p0177 Mrs. Stevenson and Louis 1854 · p0227 Rev. Lewis Balfour · p0261 R.L.S. aged 4 · p0295 Mrs. Stevenson in 1889.
Asterisk footnotes: p0032, p0040, p0043, p0109, p0175, p0231, p0239. Boxed notice p0055. Verse: p0018, p0025–p0026, p0091, p0281.
Scan check: all sheets and a dozen leaves at full size, Opus subagent, 2026-11-30: good from title to index except the missing
dedication leaf (supplied). Copy is a later issue of the 1903 sheets (catalogue dated October 1908).

## Decisions
- Endnotes (89, pp. 259–310, keyed by superscript numerals in the text): as in *Snioland* — a “Notes” division in the reading
  editions, the numerals kept as `<sup>N</sup>`, not linked (assumed; the markup has no endnotes, `workflow.md` §Not yet solved).
- Contents: the printed contents has only Introduction, Part I, Part II, Conclusion, Notes, Index. Part I (58 pp.) gets 6 entries
  and Part II (180 pp.) 11, of the editor's (places and months of a group of letters), each a page of its own; the Conclusion
  (19 pp.) none. The head title above Part I is kind `front`; the catalogue's title made its `#` heading.
- Plate captions joined into one `[[caption]]` each, verse lines separated by “ / ”; p0295 “KALAKANA” → `[[corr]]` Kalakaua
  (a turned u; the text prints Kalakaua on p. 53). List of illustrations: ditto marks typed „.
- Dedication supplied from the other scan of the same edition (`source.extra_leaves`, `notes_on_text`).

- Crops (Opus subagent, 2026-11-30, looked at; a sample by the session): 8 plates `pNNNN-1.jpg` (--gray), `cover.jpg` = title
  page p0011 (cover cloth has no title). Caption notes: p0028 prints “F.R.S.” (title page “F.R.S.E.”: both as printed);
  p0295 prints “KALAKANA” (for Kalakaua: check on the scan whether it is a turned letter → `[[corr]]`).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-11-30 | Opus | 386 (+1 redo of p0011a) | 29.58 | no refusals, no errors |
| corrections | 2026-11-30 | Sonnet | 386 (+1) | 13.56 | 68 changes |
| judge | 2026-11-30 | Opus | 50 spots | 2.20 | |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Known issues
