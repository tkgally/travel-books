# Yedo and Peking: A Narrative of a Journey to the Capitals of Japan and China — Robert Fortune (1863)

IA: yedopekingnarrat00fort_1.
Eligibility: checked 2026-12-22 (queue row), re-checked 2026-12-23: unchanged.

## Status
Stage reached: structure, metadata, spot-read, and catalogue proofreading done (2026-12-23); preflight passes except `audit`.
Next step: rendered look, then the re-transcription check (`notes/workflow.md` §7).

## Page map
Scan check 2026-12-23: **PASS**. 476 leaves, p0000–p0475. All contact sheets looked at, about 20 leaves at full
size, every leaf listed by `text_widths.py` before the catalogue (the listed catalogue leaves on the contact
sheets). Printed numbers 1–395 follow through without a gap or repeat (Tesseract on every page head; the 26 it
misread seen on the contact sheets). All 22 items of the printed list of illustrations are present. The folding
frontispiece and the folding map were opened and are whole.

| Leaves | What |
|---|---|
| p0000, p0475 | colour cards |
| p0001 | front cover: gilt figure of a Japanese man, no title |
| p0002–p0006 | bookplate (p0002), endpaper, blanks |
| p0007 | half title ("Visits to the Capitals of Japan and China") |
| p0008 | "By the same author" (advertisement) |
| p0009 | folding frontispiece, View of Yokuhama, with a lettered key |
| p0010 | back of the frontispiece: only IA's own "Digitized by" notice; not the book's |
| p0011 | title page (pencil marks) |
| p0012 | back of the title page: printer’s imprint (W. Clowes and Sons) |
| p0013–p0016 | Preface, v–viii |
| p0017–p0023 | Contents, ix–xv |
| p0024 | List of Illustrations (xvi, unnumbered) |
| p0025–p0428 | text, pp. 1–388 |
| p0429–p0435 | Index, pp. 389–395 (two columns; "The End" and imprint on p0435) |
| p0436, p0438 | blank; back of the map |
| p0437 | folding map of Japan and North China |
| p0439–p0470 | John Murray's General List of Works, January 1863, pp. 1–32 |
| p0471–p0474 | blank, endpaper, back cover |

Chapters: I p0025, II p0048, III p0064, IV p0093, V p0107, VI p0123, VII p0135, VIII p0152, IX p0170, X p0183,
XI p0209, XII p0225, XIII p0241, XIV p0259, XV p0279, XVI p0302, XVII p0319, XVIII p0335, XIX p0343, XX p0364,
XXI p0382, XXII p0395, XXIII p0411. No appendix, no errata list.

Offset, leaf minus printed page (each plate and its blank back adds 2): pp. 1–42 +24; 43–46 +26; 47–56 +28;
57–80 +30; 81–124 +32; 125–160 +34; 161–164 +36; 165–378 +38; 379–395 +40. Front matter v–xvi +8.

Illustrated leaves:
- Plates: p0009, p0067, p0074, p0086, p0112 (plan of Yedo), p0158, p0196, p0202, p0417, p0437 (map). Sideways
  (turn clockwise a quarter): p0067, p0158, p0196, p0202.
- In the text: p0025, p0052, p0070, p0122, p0151, p0172, p0177, p0217, p0256, p0269, p0367, p0368.
- Blank backs of plates: p0068, p0073, p0085, p0111, p0157, p0195, p0201, p0418.
- No ornaments except rules.

Things to watch: tables p0304 (12 columns), p0371, p0373; layer lists with ditto marks p0063; passport form with
blanks p0382–p0383; letters p0230–p0234. Faint print on p0336 (p. 298, a few letters around "them", "existed.",
"this"); a mark over "cemetery" on p0337. Plate p0196 is printed "Page 116" for 161. IA's OCR has "Cape
Grotto" in the preface (p0015); the scan has "Cape Gotto". No non-Latin script in the text (only tiny signs inside the engravings).
Cover image: the title page, p0011 (the front cover has no title).

## Decisions
- Contents: every chapter with its printed summary (`"toc": {"subtitles": "all"}`), the title page, the preface, and the
  map (bound after the index: a `back` division of its own with `"reading": true`). No entries of ours are needed.
- p0010 (back of the folding frontispiece, IA's own notice only): no page file, waiver for `leaves`.
- p0025: the engraving is printed above “Chapter I.”; moved after the heading and summary so that it stays in the chapter.
- p0304: the climate table interrupts a paragraph; it stands after that paragraph (the compiler joins only at a page top).
- pp. 192–197: the letters are in the body type, so they are plain paragraphs. The passport form (p0382–p0383) is a blockquote; its
  blank spaces are not shown (said in `notes_on_text`).
- `keep_hyphens`: hill-tops, maiden-hair, tea-gardens, egg-plant, San-go-lin-tsin’s, jade-stone. “Rockwork” joined (7 against 1).
- `[[corr]]`: p0372 “the the”, p0399 “ahout”, p0459 “Fopular” (catalogue). Worn or broken letters (p0121 “bounded”, p0034
  “improvement”, p0064 “chrysanthemums”, p0312 “secured”) are typed as the letters set.
- “San-go-lin-tsin” (p0361) beside “San-ko-lin-tsin”, and “Hakadadi” (index) beside “Hakodadi”, left as printed.
- Preflight look lists settled on the scan: the 12 closed compounds are printed closed in mid-line; p0364 opens in plain
  type in print; “acorus”, “hank”, and “lotted” are right; the folio jump at p0440 is the catalogue's own numbering.
- Tesseract list: all 27 passage items are tables, the plan, display type, running heads, or small type read badly by
  tesseract; the pitch items are front matter, index, catalogue, a chapter summary, and a table. Doubtful word items of the text seen on crops.
- Catalogue (p0439–p0470) and index (p0429–p0435) read against 1.35–1.45x crops of every page.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | preflight PASS: yedo-and-peking-fortune v1 — 0 to fix, 1 waived; to look at: hyphen-joins 5, folios 1, openings 2, accents 4, rare-forms 3, closed-compounds 12 — tools@9701d75a3 2026-12-23 | re-transcription 0 errors / 21 pages / 5,732 words (17 differences, 0 fixed) | First publication. |
