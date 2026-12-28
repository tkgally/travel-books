# Polar Gleams — Helen Peel (1894)

IA: polargleamsaccou00peelrich (University of California; 312 leaves, 500 ppi). Fallback: polargleamsaccou00peeluoft
(Toronto copy of the Chicago McClurg issue).
Eligibility: vetted 2026-11-30 (Opus subagent; queue row); re-checked 2026-12-02: not in pg_catalog.csv; web search finds
only raw OCR (distantreader) and page images (Toronto Public Library). Reprints print on demand only.

## Status
Published v1 2026-12-02. Nothing pending.

## Page map
p0001–p0004 cover, bookplates, flyleaf (owner's pencil name) · p0005 half-title · p0006–p0007 blank · p0008 frontispiece
“Miss Peel” (facsimile signature “Nellie Peel”) · p0009–p0010 tissue guard (not drafted) · p0011 title (iii) · p0012 blank ·
p0013 dedication · p0015–p0017 Prefatory Note vii–ix · p0019–p0022 Preface by Dufferin xi–xiv (Horace in small type, xiii) ·
p0023–p0025 Contents xv–xvii · p0026 List of Illustrations · p0028 map “Sea Route to Siberia” · Chapters (leaf/page): I 29/1 ·
II 41/11 · III 56/22 · IV 73/35 · V 91/51 · VI 108/66 · VII 132/88 · VIII 150/104 · IX 167/119, ends p0195 (143) · p0197 note on
Chapters X–XI by Wiggins (145) · X 201/147 · XI 232/174 (Nansen) · p0241 half-title “A Letter from Frederick G. Jackson” (183) ·
XII 245/185 · p0251 “Appendices” (191) · App. A 253/193 Great Siberian Railway · App. B 264/204 log-book of the Blencathra ·
THE END p0271 (211) · p0273–p0303 Edward Arnold catalogue · p0304–p0313 endpapers, back cover, colour cards. No index.
Plates (16, most sideways, each with a blank leaf beside it; “To face page N” lines and credits): p0008 Miss Peel · p0037 Yacht
Blencathra · p0047 Tromsoe · p0053 Lapp Settlement · p0061 Lapps · p0067 Skinning a Whale · p0085 Samoyede Settlement ·
p0093 Ice-Floes · p0115 Reindeer Sledge · p0137 Popham · p0159 Archangel · p0173 North Cape · p0185 Eskimo Dog · p0200 Wiggins ·
p0207 Cathedral, Yeneseisk · p0244 Jackson; maps p0028 and p0223 (Great Siberian Railway), single pages.
Chapters open with a small-type synopsis; first word in small capitals; footnotes (Ch. X); verse p0144 (p. 98); the log-book
in Appendix B: centred italic dates, short entries. No errata list.
Scan check: all sheets and ~15 leaves at full size, Opus subagent, 2026-12-02: good; frontispiece, title, Chapter I checked
by the session.

## Decisions
- Picture for the book's page: the front cover (title readable). Frontispiece (p0008) and the map bound after the list of
  illustrations (p0028) in `frontispiece`, so the portrait follows the title page and the map opens Chapter I. The portrait has
  no printed caption (only the facsimile signature, in the crop): caption “[Portrait of Miss Peel.]” from the list.
- Title page retyped line by line from the scan (the draft had joined lines).
- The half-title before Jackson's letter (p0241) is a reading `part` with Chapter XII under it, so his portrait (p0244, two
  leaves later) is in the editions; as `front` it was left out (preflight crashed on it: fixed, with a test, before use).
- The “Appendices” half-title (p0251) left out (`front`): as a part it made a page with nothing but its heading.
- Wiggins's portrait (p0200, facing p. 147) read after Chapter X's first page (`leaf_order`), so it opens Chapter X.
- Appendix A's heading prints “(see p. 172)”: kept on the page; the contents and links say “Appendix A. The Great Siberian Railway”.
- Appendix B (the log) and the catalogue are set small throughout: plain text, not blockquotes. Log dates are `[[center]]` italic lines.
- Catalogue (p0273–p0303): four `advertisements` divisions (p0273, p0274, p0275, p0301); its three cuts cropped (`--max 600`).
  Its misprinted entry “POLAR GL” (p0275) marked `[[corr]]`. Its names in small capitals mostly typed whole in `<sc>` (JSON only; left).
- Spot-read (Opus subagent): small capitals in the contents, list of illustrations and several headings given their real
  capitals; the list's ditto marks as „; one dot too many in the Horace quotation; 22 log dates made alike. Tesseract's 70 word
  items all its own misreadings. Accents as printed: Mageröe p0057 but Mageroe p0172; Nordenskiöld p0107, ship *Nordenskiold*.
- Rendered look (Opus subagent): footnotes numbered page by page (three “1” on Chapter X's web page) and the italic note before
  Chapter X shown roman (the renderer's rule for long italic paragraphs): left, as in other books.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| 1 | 2026-12-02 | preflight PASS: v1 — 0 to fix, 2 waived — tools@3772b4aa | 30/30; 0 real errors in 6 pages (p0106, p0113, p0127, p0144, p0255, p0291) | spot-read fixes; title page retyped; structure (frontispiece list, part, leaf order) |
| draft | 2026-12-02 | Opus | 297 | 19.38 | no refusals, no errors |
| corrections | 2026-12-02 | Sonnet | 297 | 9.79 | 24 changes |
| judge | 2026-12-02 | Opus | 7 spots | 0.14 | all draft (dedication small capitals, a dot, a hyphen) |
| audit | 2026-12-02 | Opus | 6 pages | 0.34 | 30/30, 0 candidates |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 2 | 2026-12-29 | preflight PASS: polar-gleams-peel v2 — 0 to fix, 0 waived; to look at: hyphen-joins 3, joins 1, folios 1, contents 2, accents 4, rare-forms 1, serial-commas 8, image-titles 1, closed-compounds 3 — tools@36b78c6f9 2026-12-28 | as before (text unchanged except listed fixes) | Marked 1 printer’s error of a tripled or wrong letter, reported by a reader. |

## Known issues
- Footnotes are numbered page by page as printed. The catalogue's names in small capitals are typed whole in `<sc>`.
