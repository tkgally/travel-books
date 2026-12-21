# To the River Plate and Back — W. J. Holland (1913)

IA: toriverplateback00holluoft (University of Toronto; 496 images, 500 ppi, jp2).
Eligibility: vetted 2026-12-12 (queue row); re-checked 2026-12-19 by a web search: no reading text, no real reprint.

## Status
Published v1 2026-12-19.

## Page map
Scan check (Opus subagent, 2026-12-19): all sheets, every folio i–xiv and 1–387, margins: text complete; one half-tone plate missing from this copy (“Snap-shots in Buenos Aires”, facing p. 156): taken from the UC copy (toriverplateback00hollrich n224, confirmed on a contact sheet of n218–230) as leaf p0222a (`source.extra_leaves`). The three narrow leaves of `text_widths.py` are plates.
p0001 cover · p0002–05 endpapers, flyleaves · p0006 colour frontispiece “South American Butterflies” · p0007 printed tissue with the key (12 Latin names) · p0008 its reverse (show-through; not drafted) · p0009 title (i) · p0010 verso (ii) · p0011 dedication (iii) · p0012 blank · p0013–14 preface (v–vi) · p0015–16 contents (vii–viii) · p0017–21 illustrations, list of figures (ix–xiii) · p0022 blank · p0023 blank back of plate p0024.
Chapters (leaf = page): I 25=1; II 42=16; III 57=27; IV 63=33; V 75=43; VI 93=57; VII 108=68; VIII 125=79; IX 141=89; X 164=108; XI 188=128; XII 211=147; XIII 236=166; XIV 261=187; XV 287=211; XVI 301=223; XVII 328=248; XVIII 342=260; XIX 370=286; XX 394=302; XXI 408=316; XXII 428=334; XXIII 450=352. Text ends p0469 (p. 371); p0470 blank; index p0471–85 (373–387); p0486 blank; p0487–88 Putnam advertisements; p0489–97 endpapers, back cover, colour cards, blanks.
Plates (image leaf; blank back on the other side): 24 S, 37 S, 49 (2), 55 C S, 73 C S, 85 (2), 91 C S, 99 S, 105, 109 S, 115 (2), 121 S, 129 (2), 137 C S, 139 (2), 153 S, 161 S, 165 S, 173 S, 189, 209 S, 217 (2), 222a (2, UC copy), 227 S, 233 (2), 237 (2), 259 (2), 285 (2), 299 C S, 317 (2), 329, 343 (2), 371 (2), 377 S, 381 S, 389 S, 409 C S, 429 C S, 443 (2). C colour, S sideways, (2) two photographs.
Figures in the text: 28, 31, 79 (2), 118, 119, 124, 134 (2), 175, 177, 224, 252, 255, 264, 269, 274, 277, 282, 283, 289, 296, 307, 311 (2), 347, 368, 373 (2), 421, 426, 462 (a caricature with Spanish text); many with text wrapped round them.
Printed page = leaf − 24 at p. 1, + 2 at every plate, − 98 from p. 352 to the end.
Every chapter opens with a verse epigraph (ch. XIII Goethe in German with a translation; XXIII Spanish). Footnotes; a French joke menu (p. 256, p0338) with a side column; a voting table (p0414); many Latin names in italics; Spanish and Portuguese accents; æ, œ, ö (Zoölogical).

## Decisions
- Title page typed line by line. The frontispiece and its printed tissue key (p0006–07) placed after the title page and verso by `leaf_order`; the Diplodocus plate (p0024, bound inside the list of illustrations, facing p. 1) after the first page of Chapter I (`leaf_order`, as in *Across America and Asia*). p0008 (the tissue's reverse) waived.
- Chapters: `# Chapter N` with the title as `[[subtitle]]`, as printed; the contents show both. The book's title above Chapter I is a `front` division.
- Coffee figures 8–9 (p0134) had been set by the corrections pass inside the word “en-|able”: restored to the page end; `move_pictures.py` fixed with a test for this case. Figs. 19–20: a sentence split by a picture before “Argentina, …” joined after the rendered look (lesson).
- æ kept in Eudæmonia and Agelæus against the judge (italic æ/œ look alike; the genus names have æ); œ in Hydrochœrus, Dœdicurus, Œketicus.
- Printer's errors marked: tou → ton, v olent → violent, immen e → immense, noctural → nocturnal, “ranks.” → “ranks,”, scen ry → scenery (advertisements). Kept as printed: “A Guacho”, Faërie/Faerie, Tucuman/Tucumán, fig. numbers with and without stops. The folio of p. 345 (p0441) is damaged in print.
- Small-type quotations on p0245, p0268, p0292–94 set as blockquotes (spot-read). The cut of the screamer (p0255) stands before the quotation it precedes, as printed.
- Cover: the title page (the cloth cover has no title).
- Rendered look (Opus subagent, both widths): the split sentence above fixed; otherwise no faults.
- Draft 〓 on p0400 and p0402: letters missing in the print (“v olent”, “immen e”, seen on crops): to mark `[[corr v olent|violent]]`, `[[corr immen e|immense]]` in pages/.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-19 | Opus | 483 | 34.34 | leaves 6–7, 9–488, p0222a; none refused; 〓 on p0400, p0402 (letters missing in print) |
| corrections | 2026-12-19 | Sonnet | 483 | 16.73 | 44 changes; 33 spots |
| judge | 2026-12-19 | Opus | 33 | 1.09 | |
| crops, spot-read, rendered look | 2026-12-19 | Opus subagents | — | — | 87 crops + cover |
| re-transcription check | 2026-12-19 | Opus | 17 | 1.86 | 5,148 words; 2 differences, none an error |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-19 | preflight PASS: river-plate-and-back-holland v1 — 0 to fix, 1 waived; to look at: hyphen-joins 5, joins 1, openings 1, accents 7, rare-forms 8, serial-commas 2, doubled-words 1, image-titles 1, closed-compounds 12 — tools@c5950cd00 2026-12-19 | re-transcription 0 errors / 17 pages / 5,148 words (2 differences) | first publication |

## Known issues
