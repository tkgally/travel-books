# The Japs at Home — Douglas Sladen (1895, 5th edition, JATSI 114)

IA: japsathome00sladrich (University of California Libraries, IA Richmond, 500 ppi, 382 images). Other scans: cu31924011504762 (Cornell, Kirtas, the queued one), japsathome00sladgoog (Google), japsathome00sladuoft (New York issue, New Amsterdam Book Co.).
Eligibility: vetted 2026-12-10 (Opus subagent; queue row); re-checked 2026-12-11 (Opus subagent): the Collins Clear-Type Press reissue is undated (probably about 1908–10; a later printing not ruled out). JATSI: only a good scan required. Sladen died 1947.

## Status
Published v1 2026-12-11.

## Page map
Printed page = leaf − 18 throughout (p0019 = p. 1 … p0372 = p. 354). No p0379 in IA's zip (colour target area). p0001 front board (plain library binding, no title) · p0002 bookplate · p0003–p0004 endpapers · p0005 IA card · p0006 blank · p0007 half-title · p0008 “By the same author” · p0009 blank · p0010 frontispiece (portrait with signature) · p0011 title page (i) · p0012 verso · p0013 dedication to the Duke of Connaught (iii) · p0014 note on the cover design (iv) · p0015–p0016 preface (v–vi) · p0017–p0018 contents (vii–viii).
Chapters I–XXXII p0019–p0293 (I Street Life in Yokohama p0019 … XV What the Japanese Themselves Think of Women p0147 … XXXII Shaking off the Dust p0289). p0294 blank · p0295 half-title “Bits of China” · p0296 note on the illustrations (by a Japanese artist, for the Hakubunsha) · Bits of China I–VII p0297–p0372 (Shanghai, the Native City, Hong Kong, Race Week, Canton, Macao, The Chinaman Abroad). p0373–p0378 endpapers, due slip, boards · p0380–p0383 colour target, blanks. No index, no list of illustrations, no advertisements.
Pictures (captioned, about 75; the China chapters dense): p0020, 0022, 0025, 0029, 0032, 0033, 0035, 0037, 0038, 0041, 0062, 0063, 0065, 0070, 0072, 0094, 0098, 0103, 0108, 0109, 0118, 0122, 0141, 0145, 0150, 0152, 0154, 0176, 0180, 0189, 0190, 0201, 0206, 0233, 0239, 0262, 0272, 0278, 0282, 0284; p0297, 0298, 0300–0302, 0304–0308, 0310, 0311, 0313, 0314, 0319, 0321 (sideways, vertical caption, text beside it), 0324–0326, 0330, 0333, 0334, 0336, 0338, 0340, 0342, 0345, 0348, 0349, 0351, 0357, 0359 (two), 0361, 0365, 0367–0369, 0371 (approximate, from the sheets).
Special: Japanese/Chinese script inside pictures (p0321, 0324, 0336, 0359, 0361) and shop signs (p0020, p0029); display-type signs p0021, p0259 (boxed blackletter “Kondo Rihei”); verse p0075 (romanized Japanese), p0116, p0128, p0178–0179, p0260; table p0074 (accounts); letters p0257 (B. Matsda), p0281 (H. Mayeda); numbered library rules p0254–0256; footnotes (p0093, p0165, p0193 …); small-type quotation ch. XV p0147–0155 (Greater Learning for Women, Chamberlain's translation), Bakin quotations p0182; place and date under many chapter headings. Folio “16i” for 164 (p0182, broken type). p0372 “and and then” as printed; ends “into the French slums” without a stop.
Cover picture: the title page (p0011): the board is a plain library binding.
Scan check: all sheets, every folio p0019–p0372 read from strips, ten leaves at full size (Opus subagent, 2026-12-11): PASS. The session looked at sheet 2 and p0075.

## Decisions
- Draft and corrections with `--halves` (dense small type, about 50 lines a page).
- Divisions: title page p0011 (frontispiece p0010 moved to it), dedication p0013, the note on the cover p0014 (kind preface, “Note on the Cover”), preface p0015, contents p0017 (one line per chapter as printed); part “The Japs at Home” p0019 (its `#` head title above Chapter I), chapters I–XXXII; part “Bits of China” from its half-title p0295 (`#`), its Note p0296 as the part's text (“N<sc>ote</sc>” centred), the head title repeated above Chapter I (p0297) as a centred line; chapters I–VII. Half-title and “By the same author” (p0007–p0008) stand before the title page and are left out.
- The judge took the verifier's picture placements (mid-paragraph, where printed); `move_pictures.py` moved 54 after their paragraphs; two pictures came out doubled (p0189, p0357: removed, the caption checked on the scan). p0297/p0298: a picture at the page foot inside a paragraph, `[[cont]]` added at p0298; folio “230” for 280 (p0298) and the folios of p0194 (176) and p0196 (178) set to the true numbers.
- Spot-read (two Opus subagents: special pages; preflight and tesseract lists): about 38 edits — printer's errors marked (Jafanese in the subtitle of Ch. XIV, Japanése, withcut, forty-twc, wocden, tco, whcm, bambo, iu, carried if off, to to, the the, and and, THR in a caption), small capitals as printed, `[[cont]]` after verse, a sign and a caption, a shop sign set as centred lines, letters in body type made plain paragraphs, stray accents taken out (Yokosukà, Mïyanoshita). Worn letters (o printed like c on p0219) typed as the letter set (`lessons.md` broken type). The quoted English of signs and notices (Proffession, Japanase, receeved …) kept letter for letter. `keep_hyphens` for six compounds over page joins. “Her Glee.” (a poem's title inside a quotation, p0260) a centred line, not a heading.
- Crops (Opus subagent): 80 pictures and the cover (title page; the board is a plain library binding); p0321 turned upright; captions checked word for word. A few drawings run off the scanned leaf (p0010 signature, p0176, p0233, p0319, p0062, p0262).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-11 | opus (--halves) | 366 | 37.80 | no errors, no refusals |
| corrections | 2026-12-11 | sonnet (--halves) | 366 | 17.14 | 83 changes |
| judge | 2026-12-11 | opus | 67 spots | 1.78 | draft 13, verifier 51, neither 1, 2 pictures kept |
| re-transcription check | 2026-12-11 | opus | 24 pages | 2.65 | 30 differences: 23 errors (22 the contents' line layout, 1 a dash), fixed |
| check, 20 more pages | 2026-12-11 | opus | 20 pages, 7,205 words | 2.21 | 9 differences, 0 errors |

Total Claude cost (API-equivalent): $61.57.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-11 | preflight PASS — 0 to fix, 0 waived — tools@cb6550be0 2026-12-11 | re-transcription 23 errors / 24 pages / 8,138 words, fixed (22 the contents’ line layout, 1 a dash); 20 more pages 0 errors / 7,205 words | spot-read (two Opus subagents): about 38 edits; crops (Opus subagent, 80 pictures and cover); rendered look (Opus subagent): a picture splitting a sentence (p0201, moved), the repeated “Bits of China” head title (made a left-out `front` division), “Tay Bridgc” marked |
| 2 | 2026-12-14 | PASS: japs-at-home-sladen v2 — 0 to fix, 0 waived; to look at: hyphen-joins 1, quote-balance 1, caption-tail 1, openings 1, accents 13, misprints 1, rare-forms 10, serial-commas 3, doubled-words 4, closed-compounds 13, missing-stop 2 — tools@b263fb947 2026-12-14 | as v1 (text unchanged except listed fixes) | printer’s error marked: “anotber” (p0085; errata 2026-12-13); the audit’s entry on p0085 (opening quotation mark) not applied: style.md supplies the mark at an inner paragraph of a quotation |

## Known issues
- The accounts table of Chapter VII (p0074) follows the print, whose turns span the middle columns under braces; it reads awkwardly in the editions.
- In Chapter XXVII the narrative after “The Rules of Our Library” runs on under that subheading (no printed break).
- The title page promises a hundred illustrations; the copy has the portrait and 79, its pages complete.
