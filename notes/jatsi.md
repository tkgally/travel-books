# The JATSI books

"Japan As They Saw It" (JATSI, <https://www.gally.net/jatsi/index.html>) is an earlier project of Tom's:
passages about Japan by American and British visitors, with a Sources page listing 247 books (1855–1912) at the
Internet Archive. It was one of the starting points of this project. On 2026-11-20 Tom decided that those books
are to be added here gradually (`preferences.md`, that date). This file says how.

## What Tom decided

- One JATSI book at a time, at about one for every three books added to the project.
- The site says which books came from JATSI and why (the shelf will lean towards Japan; that is accepted).
- A stored list of all the JATSI books; a dozen or so that meet most or all of the criteria go in the main queue.
- Other books are chosen as before (`selection.md`). The text policy is the same for all books.

## Where things are

| What | Where |
|---|---|
| The whole list: number, year, title, author, JATSI's one-line summary, IA scans, Gutenberg numbers, `kind`, `vetted`, `died_after_1955` | `data/jatsi.json` (does not change when a book is queued or published) |
| A JATSI book's state | its row in `data/queue.json`: `"from": "jatsi"`, `"jatsi": <n>` |
| The pace | `queue.json` `jatsi_policy`; `python3 tools/ledger.py` says which kind of book is due next |
| A JATSI book in work or published | `book.json` `"collection": "jatsi"` (goes into the book JSON; the site labels the book from it) |
| The reader's explanation | the site page `japan-as-they-saw-it.html` (built from the two data files), the home page, `site/about.md` |
| Consistency of all this | `tools/ledger.py check`, run by the tests |

## The pace

`jatsi_policy`: `{"since": "2026-11-20", "others_before": 6, "others_per_jatsi": 2}`. Counting only books
started (in progress or published) since the policy began, a JATSI book is due whenever the other books started
number at least twice the JATSI books started: JATSI, other, other, JATSI, … (confirmed by Tom, 2026-11-20).
It is a pace, not a lock: when the JATSI book that is due cannot be started (a scan problem, a tool not ready),
take another book and let the count catch up. Tom may run the regular sessions more often later; he does not
want the lower-priority books to be "years away", so plan for all 247. All of them are part of the tentative target of
1,500 books (Tom, 2026-12-24; `RESUME.md` §2): at this pace the list is finished well before the target, and the rest are
other books.

**Left out by Tom** (2026-12-27): no. 12, Cornwallis, *Two Journeys to Japan* (1859), whose journey is held to be partly or
wholly invented. It stays in `data/jatsi.json` (the list as it is) with a `rejected` row in the queue; it is not done. Its entry on the site carries a note saying so (`site_note` in `data/jatsi.json`; Tom, 2026-12-27).

## Which rules apply to a JATSI book (`selection.md` has the rules; Tom's answers of 2026-11-20)

| Rule | For a JATSI book |
|---|---|
| 1. a complete, good scan at IA | **Required.** Not necessarily the scan JATSI links: look for a better one of the same edition (many JATSI links are Google or Digital Library of India scans). The edition JATSI lists is the one to transcribe when a good scan of it exists; otherwise the first edition, or the best-scanned one, said in `edition_statement` |
| 2. no digital text elsewhere | Not required; sets priority. A book with a Project Gutenberg text (`gutenberg` in `jatsi.json`, 44 of them) is still done, **transcribed afresh from the scan by the usual pipeline — Gutenberg's text is never used**, not even as a check |
| 3. not reprinted after 1950 (1914 until 2026-12-14) | Not required; sets priority |
| 4. a first-person account of the author's own travel | Not required; sets priority (`kind`) |
| 5. every author dead more than 70 years | **Met by every pre-1914 book by assumption since 2026-11-26** (`selection.md` rule 5); before that it **did not apply** to JATSI books (Tom: all are in the public domain in the United States and Japan, and he wants to link the new editions from the JATSI Sources page soon). Still find and record the dates. When an author, editor or credited illustrator died after 1955 (`died_after_1955` in `jatsi.json` has those known), say so in the book's `notes_on_text`: "… died in 1958; the book is in the public domain in the United States and Japan, and may still be in copyright in countries where the term is the author's life and 70 years." The site promises this |

The queue row's `eligibility` says, for each rule, met or not and what was searched, exactly as for other books,
and begins "JATSI <n>." so that nobody takes an unmet rule for an oversight. Nothing on the site may say of a
JATSI book that it has no other edition unless that was checked and is true.

## Content (Tom, 2027-01-02)

The JATSI books are to be covered as completely as possible, **references to prostitution included** (an important
social issue of the time): no book or part is left out for them, and a factual account of the trade, or of the
children sold into it, is part of that record. If a passage absolutely cannot be reproduced (a description of a
child in sexual terms), only that part may be left out, never silently: **notify Tom and consult him about each
such case** (question in `preferences.md`, a notification, the book `waiting` until he answers). The non-JATSI
rule of `selection.md` §“Choosing” (the whole book is not chosen) does not apply to them.

## Priority

**Normal priority** — queued like any other book and taken in turn: a JATSI book that meets the project's general
criteria (rules 1–4). How much of it is about Japan does not matter: a round-the-world book with one chapter on
Japan that meets the criteria is queued like the rest, the whole book transcribed, and marked as JATSI.

**Lower priority, still to be done** — in roughly this order: narratives and mixed books that were reprinted
after 1950 (1914 until 2026-12-14) (the more readable first: several are already queued, because the first batch was chosen before
this order was settled; they may be taken after the normal-priority rows); books with a text at Project
Gutenberg; the non-narratives (`kind: other`: histories, compilations, guidebooks, reference works, pamphlets,
picture books; multi-volume sets last).

Keep at least four JATSI rows `queued` (`ledger.py` says when there are fewer). To add more: take entries from
`data/jatsi.json` in the order above (those with `vetted` have been looked at: read it first), vet them by the
`select-book` procedure (the checks, the scan looked at, twenty pages read), and among equals prefer a spread
over the decades 1855–1912 and over kinds of writer (naval officers, diplomats, teachers, missionaries,
tourists, residents) and single volumes within the tools' reach. Correct `kind` in `jatsi.json` when reading
shows the one-line summary misled. A JATSI book with no usable scan gets a queue row `waiting` saying what was
looked at, to be tried again when IA has another.

Two entries are the same work twice: Oliphant's *Elgin's Mission* (n 13 British edition in two volumes, n 16
American edition in one); Dilke's "English Influence in Japan" (n 42) is a chapter of *Greater Britain* (n 25).
Do each work once and say on the queue row which entries it covers.

## What these books bring that the others have not

- **Japanese words and names in the author's romanization** (Yedo, Tôkiyô, Kiôto, Hakodadi, jinrikisha, daimio):
  exactly the place where models write the familiar form. Macrons and circumflexes as printed. Every judge spot
  and audit candidate on such a word gets a crop. `regions` in `book.json` uses the modern names.
- **Japanese script** (kanji, kana) printed in the text: **typed**, in reading order (Tom, 2026-11-29, *Life in Japan*): a page
  printed in Japanese is shown as a picture and its text typed after it; vertical text in reading order; furigana and words
  under music left out, old kana shapes and variant kana (hentaigana) as the standard kana, said in `notes_on_text`. The
  transcriber is an Opus subagent on full-size crops, the checker a Sonnet subagent, character by character.
- **Many halftone photographs** in the books after about 1895, often with captions set among the text.
- **Reprints**: many of the better-known titles were reprinted in facsimile in the Ganesha / Edition Synapse sets
  *Japan in English* (2002–04; the National Diet Library catalogue lists the volumes) or by Kegan Paul: expect rule 3
  to fail often, and search both by name. Elibron facsimiles are print on demand and do not count (Tom, 2026-12-14).
- **Editions**: JATSI sometimes lists a late edition (the seventh of *The Mikado's Empire*) or a reissue; the year
  in `jatsi.json` is that of the copy listed.

## Log

| Date | What |
|---|---|
| 2026-12-31 | *A Voyage in the ‘Sunbeam’* (Brassey; n 82) published from the LoC scan of a St. Louis printing of 1891: 120 pictures; the print has many misprints (44 marked). Two more lower-priority books queued (Webster n 189, *Occult Japan* n 106). |
| 2026-12-31 | *Jinrikisha Days in Japan* (Scidmore; n 156) published from the UC scan of the 1902 revised edition: 43 pictures; romanizations as printed; no Japanese script in the type. |
| 2026-12-30 | *The Mikado’s Empire* (Griffis; n 100) published from the LoC scan of the seventh edition (647 pages drafted, 109 pictures, footnote tables; no Japanese script in the type). A vetting found **no unqueued JATSI narrative left at normal priority**: what remains unqueued fails rule 2, 3, or 4, so later JATSI books are the lower-priority ones. Stoddard, *Japan* (n 127) queued. Brassey (n 82) appears to be *A Voyage in the Sunbeam*, which Project Gutenberg has (14836). |
| 2026-12-24 | *Queer Things about Japan* (Sladen, 1904; n 180) published from the UC scan, four plate faces from two other copies; topical sketches, then places; romanizations in italics as printed; no Japanese script to type. Two more vetted and queued: *More Queer Things about Japan* (n 192; translator d. 1956) and Arnold, *Wandering Words* (n 105). |
| 2026-12-14 | *A Visit to India, China, and Japan, in the Year 1853* (Bayard Taylor, 1855; n 1) published from the LoC scan of the first edition: India, China, then Perry’s squadron to Loo-Choo, the Bonin Islands and Uraga (chapters XXIX–XXXVI); romanizations as printed (Urága, Loo-Choo); no Japanese script. Next due: two other books, then JATSI. |
| 2026-12-05 | *The Sunrise Kingdom* (Carrothers, 1879; n 50) published from the LoC scan: a missionary's seven years in Yokohama and Tokio, 1869–77, with Tokaido, Hakone, Fuji, and Kiyoto journeys; romanized words with syllable hyphens as printed; Japanese script only inside the plates. Next due: two other books, then JATSI. |
| 2026-12-05 | Six narratives vetted by three Opus subagents and queued: normal priority Clark, *Our Journey Around the World* (n 112), Pease, *Winter Wanderings* (n 235; Google scan only, low resolution: plates to judge at the scan check), Carrothers, *The Sunrise Kingdom* (n 50); lower priority (real reprints, rule 3) Brownell, *The Heart of Japan* (n 163, Routledge Revivals), Adams, *Travels of a Naturalist* (n 31, Ganesha), Tristram, *Rambles in Japan* (n 115, Cambridge Library Collection, Ganesha; the LoC scan has the map). |
| 2026-11-28 | *Impressions of a Journey Round the World* (Peters, 1897; n 126) published from the UC scan: a diary of 1892–93, Japan in Chapters VII–IX (Nagasaki, the Inland Sea, Kobe, Nara, Kyoto, Lake Biwa, Nagoya, Tokio, Nikko, Kamakura), with specimens of English as written in Japan; romanizations as printed (Fujiama, Odzu, Kobé and Kobe); no Japanese script. Next due: two other books, then JATSI. |
| 2026-11-28 | Nine narratives vetted by three Opus subagents (n 18, 33, 39, 41, 62, 78, 126, 181, 217): six queued at normal priority (Carlisle, Rough Notes, Bridges, Peters, Holliday, Miller); Tilley (Ganesha reprint) and Chapin (mixed: an editorial “we” and much compiled history) queued at lower priority; Laird `waiting` (the only scans are Google's, and vol. II has a smeared text page). |
| 2026-11-28 | *“Round the World.”* (Fogg, 1872; n 32) published from the UC scan, transcribed afresh though the text is on Wikisource: letters to the Cleveland Leader, Japan in seven letters (Yokohama, Kamakura, Yeddo, the Inland Sea, Nagasaki); 28 mounted photographs with handwritten captions; the printed errata applied; no Japanese script. Next due: two other books, then JATSI. |
| 2026-11-27 | *Impressions of Japan* (Rittner, 1904; n 171) published from the UC scan: eleven topical chapters, 33 photographs; macrons as printed (Nikkō and Nikko both occur); no Japanese script. |
| 2026-11-27 | *This Goodly Frame the Earth* (Tiffany, 1895; n 118) published from the Boston Public Library scan: a journey round the world, Japan in the first third; no Japanese script. Its marginal section numerals are small headings and the printed section titles are contents entries. |
| 2026-11-26 | *Sunny Lands and Seas* (Wilkinson, 1883; n 65) published from the Cornell scan, p. 2 from the Google copy: letters from a round-the-world cruise of 1881–82, Japan in Chapters XII–XV (Nagasaki, Kobé, Kioto, Yokohama, a hara-kiri account); romanized words as printed (Kiôto and Kioto); no Japanese script. Next due: two other books, then JATSI. |
| 2026-11-26 | *From Japan to Jerusalem* (Ingham, 1911; n 237) published from the UC scan: a CMS bishop’s eight months of 1909–10, Japan in about fifty pages (Hokkaido to Kyushu); romanized names as printed (Kiu-Shiu); no Japanese script. Next due: two other books, then JATSI. |
| 2026-11-22 | *Japan for a Week* (Thompson, 1911; n 238) published from the UC scan: a week in Japan on the way round by Siberia; romanized words as printed (Tennō and Tenno); no Japanese script. Next due: two other books, then JATSI. |
| 2026-11-22 | Twelve narratives vetted by three Opus subagents (n 12, 19, 20, 29, 43, 72, 76, 89, 205, 236, 238, 239): seven queued at normal priority (Thompson, Seitz, Maus, Lawrence, Fowler — rule 3 to settle —, Taylor, Floyd-Jones); Smith, D'Almeida, Maclay and Cornwallis reprinted by Ganesha (Cornwallis also Google-only with poor plates), Aubertin's map missing from both Google scans: `vetted` in `jatsi.json`. *Japan for a Week* (Thompson, n 238) started. |
| 2026-11-22 | *Present-Day Japan* (Davidson, 1904; n 179) published from the UC scan: letters arranged by place and subject; Japanese script only inside pictures (a kakemono, styles of writing, a katakana chart kept as a picture). Next due: two other books, then JATSI. |
| 2026-11-21 | *The Eastern Seas* (Bax, 1875; n 40) published from the Cornell scan: Japan is about a third (Kobé, Nagasaki, Fusi-yama, Yesso), the rest China, Formosa and Siberia; romanized names as printed (Haconé and Hacone both); no Japanese script. *Sketches of Life in Japan* (Knollys, n 73) set `waiting`: the only scan has lost parts of ten pages. Next due: two other books, then JATSI. |
| 2026-11-20 | *Japan: A Sailor’s Visit to the Island Empire* (Cook, 1891; n 83) published from the BYU scan: no Japanese script, romanized words without accents (one Ōtani). Next due: two other books, then JATSI. |
| 2026-11-20 | Fourth JATSI book published: *A Jaunt in Japan* (n 142; Jackson, 1899), Cornell scan; errata slip applied; no Japanese script. Next due: two other books, then JATSI. |
| 2026-11-20 | Third JATSI book published: *A Cruise in the U.S. Steam Frigate Mississippi* (n 14; Gragg, 1860), LoC scan with the cut last page from the UC (Google) scan. Romanized names as printed (Nangasaki, Simoda, Hakodadi, Jeddo, Kanagarva); no Japanese script. Next due: two other books, then JATSI. |
| 2026-11-20 | Second JATSI book published: *On Short Leave to Japan* (n 98), from the UC scan (500 ppi; the Cornell scan JATSI links not needed). No Japanese script in the text (some on a signboard in one photograph). Next due: two other books, then JATSI. |
| 2026-11-20 | First JATSI book published: *Rambles through Japan without a Guide* (n 86). One leaf missing from the UC scan, supplied from the Michigan (Google) scan; its engraving is blank there and is left out. Next due: two other books, then JATSI. |
| 2026-11-20 | Tom's answers: the pace confirmed; rule 5 lifted for JATSI; Gutenberg and non-narrative books lower priority but to be done, afresh; round-the-world books by the general criteria. Eight more rows queued (Sheldon, Kothari, Swainson, Davidson, Fisher, Murray, McLean, Bickersteth): 21 in all. |
| 2026-11-20 | List taken from the Sources page (247 entries); IA metadata and a Gutenberg catalogue match for all; `kind` assigned from the one-line summaries (narrative 105, mixed 39, other 103); 26 narratives vetted by Opus subagents: 13 queued (8 meet all five rules; 5 meet all but rule 3, having a Ganesha, Elibron or Cambridge reprint), the other 13 have what was found under `vetted` in `data/jatsi.json` (most are held by an author's unknown dates). First in line: *Rambles through Japan without a Guide* (n 86). Session run on Fable by Tom's choice. |
