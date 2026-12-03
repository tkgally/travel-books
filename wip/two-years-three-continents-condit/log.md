# Two Years in Three Continents — Edgar M. Condit (1904)

IA: twoyearsinthree00condgoog (Harvard copy, Google scan, 600 ppi greyscale, 669 leaves; the only IA scan).
Eligibility: re-checked 2026-12-03: pg_catalog.csv (pglaf mirror): nothing; web search: print on demand only (Nabu, ISBN 9781165818662). JATSI 184.

## Status
Stage reached: (b): judge done, pages made, captions and structure done, crops done; two spot-reads (A: preflight lists and special pages; B: tess.txt words) running at the close of the session of 2026-12-03 — their edits are in pages/ when committed.
Next step: read the spot-reads' results in pages/ (`git diff` of the last commit), settle the preflight `misprints`/`rare-forms` items they leave, add keep_hyphens, decide the contents (toc_title), then preflight (`python3 tools/preflight.py wip/two-years-three-continents-condit --report …`), build, audit (`tools/audit_sample.py … --n 6`), rendered look, publish. Page images: `python3 tools/drive_cache.py fetch wip/two-years-three-continents-condit/source.json $S/condit/pages`; full-size plate leaves are already cropped (images/).

## Page map
p0000 Google notice · p0001 cover · p0002 pastedown · p0003 tipped-in handwritten letter from Condit (1917; not typed) · p0004 flyleaf · p0005 title (no frontispiece, no half-title) · p0006 verso (copyright 1904; Harvard stamp) · p0007 dedication (a handwritten signature: not typed) · p0008 blank · p0009–p0010 Contents (Part I, Part II; no Part II divider leaf in the text) · p0011 Illustrations · p0012 blank · p0013–p0017 Prefatory Note pp. 9–13 · p0018 blank · p0019 = p. 15: the book's title and subtitle above Chapter I · offset +4, +2 after each plate leaf and its blank · 49 chapters, each with an italic synopsis (I p0019 … XXXII p0420 Trans-Siberian … XXXV p0457 Japan … XLIX p0645) · p0657 p. 621 (The End.) · p0658–p0662 Index pp. 622–626 · p0663–p0668 flyleaves, covers. No advertisements.
Plates (16 leaves, 14 with two pictures): p0025 p0053 p0089 p0098 (two ovals, caption sideways) p0113 p0185 p0218 p0255 p0290 p0330 p0365 p0388 p0487 p0571 p0605 p0614 (Taj Mahal, sideways). Blanks in range: p0008 p0012 p0018 p0026 p0054 p0090 p0097 p0114 p0186 p0217 p0256 p0289 p0329 p0366 p0387 p0488 p0572 p0606 p0613.
Verse: p0021, p0608, p0618, Ch. XLIX p0646–p0655. Index in two columns. No footnotes or tables.
Scan check: all 17 contact sheets, about 20 leaves at full size, every running head by tesseract (Opus subagent), 2026-12-03: pp. 9–626 complete; problems: none.

## Decisions
- Captions made alike in upper and lower case (prepositions small, “See page”); p0098's two caption lines joined into one (preflight `conservation`); its description fixed (upper/lower). Running heads “# Contents” (p0010) and “# Index” (p0661) removed. The publisher's device on the title page cropped (`p0005-1`, `ornaments`).
- Spot-read A (Opus subagent): about 25 printed misprints marked (experiehce, Thc, transscribe, barbarbous, beginings, runing, anouncement, visted, populatin, feelng, beginnigs, benig, ail, whenc, ambiton, jorney, severai, dscribes, believd, Th, “the the”, a missing opening quote p0650); misprinted folios typed as the true numbers (p0461 433, p0642 606, per lessons); `[[cont]]` taken out at four verse pages that open a new stanza; title page in five lines; contents p0009–p0010 as tables; “Facing Page” head on p0011. Left as printed: dialect forms, Darjealing, “Enroute”. Spot-read B: 121 tesseract items, one misreading fixed (p0092 “cutting”).
- OPEN for stage (c): p0209's note has no printed mark anywhere (the bare `[[fn]]` fails `markup`): give it `*` at the end of the sentence it explains (“…the saddest mail…”? read the page) and say in `notes_on_text` that the mark is the editor's; `keep_hyphens` for p0503 “peek-a-boo” (now joined as “peeka-boo”: check the page join and the leaf that preflight names) and p0513 “three-quarters”; p0019 title-above-Chapter-I division kept as `front` n 1 (as in other books).
- Contents (to decide at stage c): the 49 chapters have only long synopses; as in *The Southern World*, short titles of the editor's from the places (the scan check's list in this log's page map is a start) may serve better than the synopses in full.
- Crops (Opus subagent): 30 pictures on 16 plate leaves, `-1` upper and `-2` lower on every two-picture leaf; p0098 one crop of both ovals (wife above, author below: the draft's description said side by side — fix after the judge); p0614 turned upright; cover = the front cover (title readable; a library label at its corner). Captions as printed (in capitals; to be typed in upper and lower case): p0218 “Interior of Mosque, Cordova, Spain. (See page 213.)”, p0388 “Bridge at Prague, Bohemia. The ‘Pilgrim’s Mecca’.”, p0571-2 “… (See page 547.)”, p0290-1 and p0365-2 with “(See page …)” — check the draft's captions against these after the judge.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-03 | opus | 658 | 47.50 | no refusals, no errors |
| corrections | 2026-12-03 | sonnet | 658 | 23.11 | 19 changes; two blank plate versos the draft had filled with show-through made [[blank]] |
| judge | 2026-12-03 | opus | 12 spots | 0.54 | draft 8, verified 4 |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Known issues
