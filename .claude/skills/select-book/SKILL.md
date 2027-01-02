---
name: select-book
description: Find and vet candidate travel books for the travel-books project (pre-1914, English, first-person, good Internet Archive scan, no other digital text, no real reprint after 1950) and add them to data/queue.json. Use when the queue is short or Tom asks for candidates.
---

# Select books

Criteria, sources to search and how to choose: `notes/selection.md`. Read it first; this is the procedure.

0. `python3 tools/ledger.py` shows which queue is short. For more **JATSI** books the candidates are already
   listed: `data/jatsi.json`, in the order of priority and recorded as
   `notes/jatsi.md` says; steps 3–6 below apply to them unchanged, and their rows get `"from": "jatsi"`,
   `"jatsi": <n>`. The rest of this procedure is for the other books.
1. Look at what is published and queued (`data/queue.json`) so that no one kind of author, nationality or
   destination comes to dominate; search widely. Never choose or pass over a book for the author's gender
   (Tom, 2026-11-19: a wide range, no group preferred). Read the `rejected` list so nothing is checked twice.
2. Find candidates: `tools/ia.py search '<query>'` (subjects such as "description and travel", "voyages and
   travels", a region, a decade; sort by few downloads), bibliographies of travel writing, references in
   books already done. Well-known titles are almost always on Project Gutenberg: look for the lesser-known. A text in EEBO-TCP, ECCO-TCP or a
   subscription database does not rule a book out (`selection.md` rule 2, Tom 2026-11-20): early books are open again.
3. For each: `tools/ia.py meta <id>` (page-image archive present? library scan? size?), then the five checks
   of `notes/selection.md`, then **read twenty pages from the middle** of IA's OCR text
   (`https://archive.org/download/<id>/<id>_djvu.txt`). Queue it only if you would want to go on reading.
   Follow the folios and running heads through the OCR text: of four candidates that passed vetting on 2026-11-29, three
   failed the scan check (a missing page, plates never photographed whole, a gathering of another book bound in with
   the same page numbers — *Leaves from a Journal*). A running head that changes to another title is the sign.
   Count the plates: the printed list of illustrations against the plate leaves in the OCR text or `leaves.json`
   (a scanned copy may have lost plates: *Korea from Its Capital*, 10 of 25 gone, found only at the start, 2026-11-25).
   Search the whole OCR text for passages that describe children in sexual terms (`selection.md` §"Choosing"): such a
   book is not queued (from 2027-01-01; not JATSI books: `jatsi.md` §“Content”). Read the format note and the link of any Online Books Page listing outside HathiTrust.
4. Be polite to servers: about one request a second to any host; no large downloads at this stage.
5. Add the row to `data/queue.json` (`status: queued`): IA identifier, proposed slug, title, author, year,
   place, publisher, images, `checked` date, `eligibility` (what was searched, what was found, what could
   not be checked), `note` (scan quality, plates, anything the transcriber should know). Failures go under
   `rejected` with the reason. No death dates are needed: every author, artist and photographer of a pre-1914 book is assumed dead more than 70 years (Tom, 2026-11-26; `notes/selection.md` rule 5). A doubtful case (uncertain reprint) → `waiting` and a
   question in `notes/preferences.md`.
6. Subagents (Opus or Sonnet, never Fable) can vet a list in parallel; give them the criteria and the sources
   in full and ask for what they could not verify. Check a sample of what they return. They cannot write
   report files (the harness refuses): ask for the report as their reply. Five agents at once got the
   Wikisource API rate-limited for all of them; three at a time, and tell each to fetch `pg_catalog.csv`
   whole (about 21 MB) before trusting a "no match".
   Check every returned candidate against `data/queue.json` (books and `rejected`) yourself before queuing: on 2026-12-11 three of
   six returned were already published or rejected though each agent had the list.
7. `python3 tools/ledger.py check` (also in the tests) before committing.
