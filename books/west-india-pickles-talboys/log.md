# West India Pickles — W. P. Talboys (1876)

IA: westindiapickles00talb (University of California; 231 leaves, 500 ppi).
Eligibility: vetted 2026-11-30 (Opus subagent; queue row); re-checked 2026-12-02: not in pg_catalog.csv. Title page dated
MDCCCLXXVI; copyright 1875.

## Status
Published v1 2026-12-02. Nothing pending.

## Page map
p0000 hidden · p0001 cover (no title: picture = title page) · p0002–p0008 endpapers, flyleaves · p0009 [1] publisher's notice
“In preparation. Florida Oranges” · p0010 [2] frontispiece, the yacht, sideways, no caption · p0011 title (MDCCCLXXVI) · p0012
copyright 1875 · p0013 dedication (UCSB stamp; an owner's signature in ink: left out) · p0015 epigraph (Tennyson) · p0017–p0018
contents 9–10 (place headings = the running heads) · p0019–p0021 preface 11–13 · p0023–p0026 introduction 15–18 · p0027 “The
Journal.” p. 19, dated entries 7 Nov. 1874 – Feb. 1875, no chapters, to p0219 p. 209 “Finis.” · p0046–p0047 hidden (photos of
the open book; pp. 37 and 38 on p0045 and p0048) · offset leaf = page + 8 to p. 37, + 10 from p. 38 · p0220–p0229 blanks,
slip, endpaper, back cover, hidden cards.
Cuts (36): p0010, p0026 (no caption), p0029 … p0219 (captions printed; list in the scan check); p0186 and p0188 full page,
sideways (p0186 without caption). Head-pieces p0019, p0023, p0027; tail-piece p0021. Drop capitals p0019, p0023.
Running heads change with the topic (not divisions). Verse and prose quotations in smaller type; French patois, Spanish,
Italian, Latin; names as “L——”. Possible misprints “Carribean” (p0048), “might might” (p0151).
Scan check: all sheets, ~15 leaves full size, corners of every leaf by script, Opus subagent, 2026-12-02: good;
frontispiece, title, first journal page checked by the session.

## Decisions
- Picture for the book's page: the title page (the cover has no title). The publisher's notice before the title page (p0009)
  is a left-out `front` division; the epigraph (p0015) a `dedication` division titled “Epigraph”.
- The journal (pp. 19–209) has no chapters and the printed contents lists the running heads with pages: 14 `toc_entries` of the
  editor's, each starting at a dated entry, titled with the dates and the printed contents' place names (spellings as printed:
  Aguadella, Guadaloupe, Barbadoes, Laguayra); the division is split at them. Said in `notes_on_text`.
- The corrections pass put 12 pictures mid-sentence; `move_pictures.py` put them after their paragraphs; p0056 needed a `[[cont]]`
  first (preflight `image-splits`). A leftover “conse- quence” (p0067) joined. The title page's device (p0011) cropped as an ornament.
- Crops (Opus subagent, 41): the head-piece on p0019 is cut at the top edge of the scan itself.
- Spot-read (Opus subagent): title page as four printed lines; a space after “L——” as printed (9 places); 44 pages' dates made
  `<i>Month</i> N<i>th.</i>—` as printed; `[[cont]]` on seven flush-left continuations after verse, one stanza join undone;
  6 printed misprints marked (a a, aud, galieries, sland, banishnent, adtional). Session: “we we” at a line end marked;
  “sweetness. and” typed with the comma set (its tail did not print). “might might” (a joke about a stutterer) and “in in” waived.
  The entry for 16 February stands before 13 February as printed (noted).
- Rendered look (Opus subagent): a sentence split by the “Quis non flebit” cut (p0151) joined; the device crop's grey box whitened; drop capitals are typed as letters, as in other books.
- `places.json`: Puerto Rico and Saint Lucia added (Central America and the Caribbean).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| 1 | 2026-12-02 | preflight PASS: v1 — 0 to fix, 2 waived — tools@1e8b95e2 | 30/30; 0 real errors in 6 pages (p0051, p0095, p0105, p0115, p0132, p0150) | spot-read: 6 printed misprints marked, dates made alike, verse continuations; contents of the editor's (14 pages) |
| draft | 2026-12-02 | Opus | 209 | 14.20 | no refusals, no errors |
| corrections | 2026-12-02 | Sonnet | 209 | 7.11 | 36 changes (12 pictures moved mid-sentence) |
| judge | 2026-12-02 | Opus | 21 spots | 0.65 | 16 verified (picture moves), 5 draft |
| audit | 2026-12-02 | Opus | 6 pages | 0.36 | 30/30, 0 candidates |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 2 | 2026-12-29 | preflight PASS: west-india-pickles-talboys v2 — 0 to fix, 2 waived; to look at: hyphen-joins 8, quote-balance 1, image-splits-open 1, contents 34, accents 5, rare-forms 3, serial-commas 3, closed-compounds 3 — tools@36b78c6f9 2026-12-28 | as before (text unchanged except listed fixes) | Marked 1 printer’s error of a tripled or wrong letter, reported by a reader. |

## Known issues
