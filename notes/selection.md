# Choosing books

## What qualifies (Tom, 2026-11-19; loosened 2026-12-14 — all five)

1. **Scan.** A high-quality scan is on the Internet Archive with **all the text**: every page of text readable.
   Checked before any transcription (`workflow.md` §1.4). If one scan is inadequate another IA scan of the same
   edition may be used.
   **Missing pictures do not hold a book back** (Tom, 2026-12-14, widening his answer on maps of 2026-11-22): a map,
   plate or photograph absent from every scan, or only partly shown, is left out and the book's `notes_on_text`
   says so. **Missing text pages may be supplied from another copy or another edition** (as for *The Burden of the
   Balkans* and *The Antipodes*), said in `notes_on_text`; a book is held back only when no copy supplies them.
2. **No digital reading edition elsewhere.** No free text of the book made for reading is on the Internet: Project
   Gutenberg, Wikisource, Faded Page, A Celebration of Women Writers, or any other site that offers the whole text
   as a readable edition (web pages, EPUB and the like). Brief excerpts do not count. Nor do (Tom, 2026-11-20):
   - raw OCR, alone or behind page images (IA's own, HathiTrust, Google Books, the Qatar Digital Library);
   - texts in **subscription library databases** (Alexander Street, Adam Matthew, Gale and the like);
   - texts in **online scholarly databases not formatted for immersive reading**, such as EEBO-TCP, ECCO-TCP and
     Evans-TCP, even where they are free.
   - a partial or unproofread text (Tom, 2026-12-14).
   Record such a text in the queue row's `eligibility` when one is found; it is not a reason to reject the book.
   For Australia and the Pacific, search the State Library of New South Wales too: it offers EPUBs of many such books
   (*D’Ewes*, 2026-12-22, missed by the first vetting).
3. **Not reprinted after 1950** (Tom, 2026-12-14; the cut-off was 1914 until then). No real edition after 1950,
   other than brief excerpts. **A reprint or new edition published before 1950 does not count** (so a later
   printing such as Harper's of 1919 of *Going Down from Jerusalem* is no bar). Print-on-demand reprints of the
   scan (Kessinger, Read Books, Forgotten Books, Palala, Nabu, Wentworth, HardPress, Franklin Classics, BiblioLife,
   Creative Media Partners, Legare Street, Hansebooks, Sagwan, Elibron Classics/Adamant Media (Tom, 2026-12-14), CreateSpace replicas and the like) never count. A
   real edition by a regular publisher after 1950 does: reset type, a publisher's or scholarly edition, or a
   facsimile from an established press (Cambridge Library Collection, Gorgias, Arno, Ganesha,
   Routledge, Virago, Eland, Dover …). A translation into another language is not an edition of the English book.
   When the date of a reprint cannot be found, record that in the row and treat it as `waiting`, as before.
4. **The book** (loosened, Tom, 2026-12-14). First-hand nonfiction by someone who travelled or lived away from
   home, written in English (or translated into English by the author), published before 1914. Any era, author, or
   part of the world. **Journeys, residence accounts, travel letters and diaries, and sketches of places seen all
   count, if most of the book is the author's own experience.** Not a guidebook, fiction, or compilation, and not a
   book that is mainly history, statistics or politics; if scholars doubt the journey happened, leave it out.

5. **Public domain** (Tom, 2026-11-26, replacing the rule of 2026-11-19 that every author, editor and illustrator
   be found to have died more than 70 years ago): **every author, artist, engraver and photographer of a book
   published before 1914 is assumed to have died more than 70 years ago**, so the book and its pictures may be
   published. Death dates are not looked up as a condition of eligibility, and an unidentified or undated artist
   does not hold a book back. Dates found on the way may still be recorded (`book.json` `authors`).

**Rejected only under the old rule 5**: all nine vetted again on 2026-11-26 (Opus subagents): queued Savory, Shoemaker
(*Islam Lands*), Bulpett and Z. Colvile; Melland and Cholmeley skipped (a 2016 reprint; Tom, 2026-11-26); rejected Meakin,
Macnab, H. Ward (real reprints) and Ronaldshay (half not travel).

**Two kinds of exception, both Tom's.** A book he asks for by name (so far Staunton's *Embassy to China*; queue
row `"from": "tom"`). And the books of his list "Japan As They Saw It" (2026-11-20; queue rows `"from": "jatsi"`):
only rule 1 is required of them; rules 2–4 are checked and recorded and set the order in which they are done;
rule 5 is met by every book anyway — `jatsi.md`. Everything below about how to check applies to them too. For every
other book all five rules stand.

## How to check (record what was searched in the queue row's `eligibility`)

- **Project Gutenberg**: the site refuses scripted requests; search the catalogue file
  (`pg_catalog.csv`, e.g. from the gutenberg.pglaf.org mirror) by author and title words.
- **The Online Books Page** (`onlinebooks.library.upenn.edu/webbin/book/search?author=…&title=…`): indexes
  Gutenberg and many other free editions; a listing that points only to page images does not disqualify.
- **Wikisource**: title and author search; an index page with no pages transcribed does not disqualify, but
  note it and look again before starting.
- **Faded Page / Distributed Proofreaders Canada** author list; **A Celebration of Women Writers**. For books before
  1800 the **Text Creation Partnership** sets (EEBO-TCP, ECCO-TCP, Evans-TCP) cover nearly every seventeenth-century
  English travel book: a TCP text does not rule a book out (rule 2), but note it in the row.
- **Darwin Online** (darwin-online.org.uk): its Beagle Library and Darwin's reading hold full edited texts of many travel books of 1780–1880, above all on South America and the Pacific; a book there fails rule 2 (Proctor's *Journey across the Cordillera*, 1825, rejected 2026-11-29 at the re-check before starting: the vetting's sentence search had missed it). A title search there, or a web search of the title with “darwin-online”.
- **A web search** of a distinctive sentence from the book (in quotation marks), which finds texts on small
  sites.
- **Reprints**: Open Library, a web search of title + author + "reprint"/"edition"; WorldCat when reachable.
  Hakluyt Society, Broadway Travellers and the like reprinted many early voyages.
- IA: `tools/ia.py search …`, `tools/ia.py meta <id>`; low download counts and library contributors
  (California, Toronto, Library of Congress, Getty, Smithsonian, Boston Public Library) are good signs;
  Google scans (`…goog`) are often bilevel and missing folded plates — look before trusting.

What cannot be checked (Distributed Proofreaders work in progress) is said so in the row.

Read the list of illustrations too, for the scan check (every plate present); the artists need no dates (rule 5).

## Before starting a queued book

Repeat checks 2 and 3 quickly (the catalogue and one web search), look at the Wikisource index if one was
noted, and do the scan check of `workflow.md` §1.4. Then set the row to `in progress`.

## Choosing among those that qualify

Tom's aim: a resource where modern readers find travel books from the past that they can enjoy, learn from
and use for research — books not easily available except in libraries or as scans. Claude chooses, by its own
judgement and taste, sometimes after asking Tom. So:

- **Readable first.** A voice, things seen and people met, a journey with some shape. Read twenty pages of
  IA's OCR text from the middle before queuing a book; a dull book is not rescued by being rare.
- **A wide range across the shelf, with no group preferred** (Tom, 2026-11-19): authors, nationalities,
  destinations, centuries, kinds of journey. Do not choose or pass over a book because of the author's gender
  (or nationality, or any such trait); the books already queued stay. Look at what is published and queued
  before adding, so that no one kind of author or destination comes to dominate.
- **Within the tools' reach**: single volume, **100 to about 550 pages** (Tom, 2026-12-14; was 150–450), plain layout, footnotes at the page foot. Books
  with side-notes, many tables, long passages in other scripts, or hundreds of plates wait until the tools
  handle them (`workflow.md` §"Not yet solved").
- Books of their time contain views that are offensive now. That is not a reason to leave a book out or to
  alter it; the About page says so once. A book whose main matter is abuse is not chosen, and neither is
  one that describes children in sexual terms, however small a part of it that is (Claude, 2027-01-01): say so
  when vetting, and search the OCR text for such passages before any model run. For books not from JATSI this
  is Claude’s judgment, made without asking Tom (Tom, 2027-01-02). **JATSI books are not left out this way**
  (`jatsi.md` §“Content”); the search is still made, to find any passage that has to be put to him.
  A keyword search for children’s words alone misses some: search also for ages (“fourteen years”) and for
  dancers and brides, and have the scan check read the whole OCR text (*March*, 2027-01-02: a dancer of fourteen,
  found only there, after a vetting had passed the book).

The JATSI books will make Japan the largest single destination on the shelf: that is decided and is not a reason
to pass over, or to prefer, a Japan book among the *other* candidates — but with a dozen Japan books queued from
JATSI there is no need to look for more of them elsewhere.

Keep at least six books `queued` that are not from JATSI, and four that are (`python3 tools/ledger.py`). Rejected candidates stay in `data/queue.json` under `rejected` with the
reason, so that nobody checks them twice.

**Re-vetting under the rules of 2026-12-14** (Tom): books rejected only for a reason those rules drop (a reprint
before 1950, “not a journey” for a residence account, letters or sketches, a missing picture, length between 100
and 150 or 450 and 550 pages) are looked at again, **a few at a time, the readable first**, when candidates are
vetted. A row looked at again gets a dated note in `why`. A reprint after 1950 by a regular publisher still rules a
book out.
