# Camping in Crete — Aubyn Trevor-Battye (1913)

IA: campingincretewi00trev.
Eligibility: re-checked 2026-12-24 (queue row, vetted this week; a web search for a text or reprint found none; HathiTrust has page images only).

## Status
Stage (c): preflight PASS, re-transcription check done, rendered look. Next: publish.

## Page map
See scan-check.md.

## Decisions
- Contents: as printed. Each part's half-title (“Part I.”) and the opening page two leaves later (title and a short introduction) are one division, its title a `[[subtitle]]`, so the chapters nest under “Part I. Days near Canea”. “Notes and Observations” (half-title) is a part over its nine chapters. The five numbered sections of “A General View of the Cretan Flora” are `toc_entries` (`"editor": false`), as the printed contents lists them. The map is added.
- Index half-title (p0391) with the printer's imprint on its verso, and index: JSON only. Map (p0401): a reading division of its own after the index.
- `leaf_order`: p0258 (plate bound before Part V, ch. I) read after p0259, the page it faces.
- Chapter titles keep the accents of the headings, not of the contents (Akrotiri, Apodhulo, Malevizi); each heading looked at.
- Plates: one picture and one caption line each, photographers' credits (“[Benhadin.”, “[Diamantópolos.”) and “(See p. 287.)” at the end of the caption; facing-page numbers not typed.
- Note at the foot of p. xviii (“Note.—The following works …”) has no mark in the text: set as a paragraph after the one that runs on to p. xix (p0027). The third note on p. 174 has no ‡ in print: supplied (`notes_on_text`).
- Notes referred to twice by one mark (p. 246 * and §, p. 282 *): `[[fnref * again]]`.
- “PAGE”, “CHAP.”, and “FACING PAGE” column heads of the contents and list left out.
- Pp. 239–298 are set in smaller type throughout: the author's and Miss Bate's text, not quotations (the `tess.txt` pitch items).
- Greek read on full-size crops and left with its errors (Σψακιανὰ, χανἵα, ἆεὶ ψέυστκαι, ἄυα, θάυες).
- Printer's errors marked: come/some (p0327), suprising (p0334), suprisingly (p0209), actue (p0340), proxima (p0357), montainous (p0389), nort-eastern (p0200), sight-handed (p0164), On/One (p0131), Its/It (p0292), tilolalíd/tilolalía (p0190; the right form on p0230), puguax/pugnax (p0351; the right form in the index).
- Left as printed, not certain enough or the author's: two lines out of order on p. 151 (p0219; `notes_on_text`), “looked at from above the village, seems” (p0229), “would probably had been” (p0338), “the strata does” (p0310), “1875-94” for Sibthorp (p0367), misspelled Latin names in the index.
- Italic æ and œ cannot be told apart in this type: typed by the usual spelling of the word (xanthomelæna, italicæ, europæus; œnanthe, phœnicurus, cœlebs, cœruleus).
- Period 1908–09: a first visit in March 1908 (p. 262); Tuesday 1 June, Wednesday 30 June, and Thursday 1 July fit 1909, not 1908 (assumed for the main journeys).
- Author's dates 1855–1922: Wikipedia, which lists obituaries of 1922–23 (Times, Ibis, Geographical Journal).
- Reader's pencil notes (p0363–p0366) not in the text: checked.
- Spot-read on the scan: title page, front matter, contents, list, all captions, all notes, table, Greek, headings, pp. 239–298, and the index. Every accented name of pp. 3–235 compared with a crop of its word. Pp. 3–235 read through for sense without the scan, doubtful words looked at on crops.
- `tess.txt`: the 16 plate passages are sideways captions; p0038 whole; p0149 is noise on a half-title; p0395–p0396 are index columns; the word items are accents misread by Tesseract (sampled ones and all the accented names seen on crops).
- Preflight `look` lists, all settled on the scan: accents as printed; closed compounds as printed (“mountainside” p0340 corrected to “mountain-side”); p0187 opens in plain type in print; “north north-west” as printed; “cruses”, “sherds”, “aet.”, “Th.” right.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-12-24 | Opus | all text leaves | 23.58 | no refusals |
| check | 2026-12-24 | Opus | 21 | 2.30 | 2 differences, 0 errors |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | preflight PASS: camping-in-crete-trevor-battye v1 — 0 to fix, 0 waived; to look at: hyphen-joins 1, contents 1, openings 1, accents 56, misprints 1, rare-forms 3, serial-commas 4, doubled-words 1, closed-compounds 10 — tools@f318db7b6 2026-12-24 | re-transcription 0 errors / 21 pages / 5,755 words (2 differences, 0 fixed) | First publication. |

## Known issues

- “See p. 287” under the two threshing plates is not a link (p. 287 is an unnumbered chapter opening).
- On p. 151 two printed lines seem to have changed places; left as printed and said in the book’s notes.
- Rendered look (Opus subagent, 2026-12-24): the p. 159 plate moved before the paragraph that introduces the village (`leaf_order` p0227, p0226), so the line diagram follows its sentence.
