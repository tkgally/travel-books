# Workflow (current method)

`$R` = repo root, `$S` = session scratchpad, `$W` = `$R/wip/<slug>`, `$B` = `$S/<slug>` (bulky files).
Started 2026-11-19 from the English pipeline of Tom's private pdf-to-epub project; that project's evidence
is cited as "p2e".

## Choosing the pipeline

| Stage | Who | Why |
|---|---|---|
| Draft, every page | Opus, headless, `prompts/transcribe.md` | most accurate single reader in p2e's benchmarks |
| Second reading, every page | Tesseract (`tools/tess_compare.py`: passages, words, type size, empty pages) | differently biased and free; catches lost and doubled passages and many misreadings |
| Spot-read | Opus subagent, on the pages and items of stage 4 | settles the lists on crops |
| Corrections pass + judge, **hard books only** (below) | Sonnet, then Opus on the spots | a second model reading where the print is difficult |
| Re-transcription check, `config.json` `book_check_pages` random pages (now 40) | Opus, fresh calls: a new reading of each page from the image alone, then a blind decision of every difference; the rest confirmed on crops | finds the errors the pipeline left, counted per 1,000 words (`quality.md`; replaced the planted-error audit 2026-12-06) |

**The corrections pass was dropped for ordinary books on 2026-12-23** (Tom allowed the test and acting on it).
Over 206 books (71,647 pages) it and the judge cost about $2,500, a third of model cost. In a blind reading of 60
surviving changes on the scans it was mostly right, but the survivors come to only about 0.02 errors per 1,000 words,
against 0.17 left in published books, and many of its word changes had been undone later. A tesseract comparison
sent to the judge would have cost about as much as the pass. Accepted loss: of 44 single-word catches in the sample,
`tess_compare`'s word list would list 8. Details: `metrics.md` §Calibration.

**Hard books keep the two readings** (stage 3b): printed before 1830; a scan the scan check calls faint, overexposed,
badly speckled or otherwise hard to read; a draft with 〓 on more than a few pages; or a re-transcription check that
finds 3 or more errors outside catalogue pages (run stage 3b then, over the whole book, before publishing, and check
fresh pages). Such a book says so in its log.

Calibration on this project's first scan (1880 London printing, 6 pages, 2026-11-19): proofreading with planted
errors, Opus found 30/30, Sonnet 27/30 (missed two dropped small words and one punctuation mark); the Sonnet
corrections pass proposed no change to the Opus draft, and the audit found no real error. So on clean
Victorian printing the draft is nearly right and the later stages are a net, not a rewrite.
API-equivalent cost per page: draft ≈ $0.07, corrections ≈ $0.035; the re-transcription check ≈ $0.11 per checked page (Opus with halves, 2026-12-06) plus the decisions.

Pages printed in two columns of small type (*Japan in Yezo*, 2026-12-03): page images at `--height 3000` and `ocr_claude.py --quarters` (the whole page plus each column's top and bottom halves). On four sample pages it differed from a whole-page draft of the same 3000 px images in three words, and was right each time on the scan (a printed “detatched” and a stray accent that the whole-page draft normalized); cost about $0.21 a page against $0.11.

To try when a book is harder (older type, poor scan, heavy italics): two independent drafts (Opus and Sonnet)
with Opus judging every difference (p2e's method for eighteenth-century books), or `--halves` on the draft.
Before changing who does what for all books: 12–16 pages, both pipelines, `tools/score.py`, result in
`metrics.md`. Never a single-model text; never the same model as writer and only checker; never Fable.

## Verification (why the steps are what they are)

| Mechanism | What it guards | Where |
|---|---|---|
| Tests — seconds, no model calls | the tools; every published book still compiles | `tools/run_tests.sh` |
| Preflight — one command, every mechanical check | the book: nothing lost between page files, JSON, HTML, EPUB and ODT; markup, spacing, quotes, notes, links, epubcheck, LibreOffice | `tools/preflight.py` |
| Re-transcription check of each book before publishing; audit of 240 published pages every two weeks | the errors left in the text: a new reading from the scan, compared word by word, every difference decided on the scan | `tools/quality_audit.py`, `notes/quality.md` |
| Source of truth in git | corrections and rebuilds need no model calls | `books/<slug>/pages/` |
| Records | the method itself, over time | `errata.md`, `metrics.md`, `lessons.md` |

Rules: (1) a check is not changed by the work it judges — see "When a check is wrong" below; (2) three
attempts at a cause, then the book goes to `waiting`; (3) new checks start in `observe` and
are promoted when `metrics.md` shows their alarms are mostly real; (4) every miss becomes a check, a test,
or a line in `lessons.md`, in that order of preference, in the session where it is found; (5) prune: lessons
a tool enforces are deleted; (6) tools change only with tests; (7) cheap checks first.

### When a check is wrong

Two of the first three books were held up by a preflight item that was the check's mistake (a second mark for
one note; plates moved by the compiler). What to do, so that neither the book nor the session is stuck:

1. Be sure it is the check: the page files say what the scan says, and the difference comes from something the
   tools do on purpose.
2. One item → a waiver in `book.json` (`check`, `match`, `why`) and publish; note it in `metrics.md`.
3. A kind of book (a waiver would be wide or would hide other items) → finish the book's other steps (audit,
   rendered look as far as possible), write "ready to publish when check X is fixed" and the cause in its
   log, leave the queue row `in progress`. Then, in the same session if there is time:
   - write a test with invented text that shows the false alarm (it fails), and where possible one showing
     that the fault the check exists for is still caught;
   - change the check; `tools/run_tests.sh` OK; `preflight.py` on every book in `books/` gives the same
     verdict as its stored stamp;
   - commit the check and its test on their own, with a row in `metrics.md` §"Preflight checks".
4. The session that changed the check does not publish the book it was changed for. The next session runs
   preflight and publishes.

## 0. Environment (once per container)

```bash
$R/tools/setup_env.sh $S/epubcheck          # tesseract, epubcheck 5.1.0, Pillow
export EPUBCHECK_JAR=$S/epubcheck/epubcheck-5.1.0/epubcheck.jar
$R/tools/run_tests.sh                       # must say OK
```
LibreOffice (`soffice`) is in the image; preflight needs it for the ODT check.

## 1. Start a book

1. Choose it (RESUME.md §2; `python3 tools/ledger.py` says whether a JATSI book or another is due) and re-check
   eligibility (`selection.md` §"Before starting"). Set its queue row to `in progress` with `"started": "<date>"`.
2. `mkdir -p $W`; write `$W/book.json` (keys: `book-json.md`; version 1) and `$W/log.md` from the template in
   `book-json.md`; `$W/source.json` = `{"ia_identifier": "…"}`.
3. Fetch once from IA into a directory of its own, make the working page images (then copy `hidden_leaves` from
   `$B/pages/leaves.json` into `book.json` `source`, `[]` if none: preflight `hidden-leaves`):
   ```bash
   python3 $R/tools/ia.py meta <identifier>
   python3 $R/tools/ia.py fetch <identifier> $B/src
   python3 $R/tools/prep_pages.py $B/src $B/pages           # pNNNN.jpg, 1800 px high, grey; leaves.json
   python3 $R/tools/contact_sheets.py $B/pages $B/sheets
   ```
   No `_jp2.zip`/`.tar` → another scan of the same edition, or the book is not eligible.
4. **Completeness and quality check — before anything is spent.** Run `python3 $R/tools/text_widths.py $B/pages --leaves <text range>` and look at every leaf it lists whole (a text block the scanner cropped and padded with white: *Across America and Asia*, 2026-12-16, five leaves the scan check passed). Look at ALL the contact sheets, and at full
   size at a dozen pages spread through the book plus anything that looks odd on the sheets. The scan fails if
   any page is missing (follow the printed page numbers through; `leaves.json` has IA's own numbering),
   duplicated in place of another, cut off, out of focus, hidden by a hand, a fold or a loose slip of paper (IA's page
   numbers count straight through such a leaf: *A Woman's Winter in Africa*, rejected 2026-11-20), or if a folding plate or
   map was not opened. A failed scan → try another IA scan of the same edition; none → queue row `rejected`
   with the reason — except that a missing map alone does not fail it (Tom, 2026-11-22: published without the map,
   said in `notes_on_text`), and a book short of only one or two other elements is put to Tom as a possible exception. A few leaves missing or damaged (a missing first page, a plate cut off at the edge) can be taken from
   another scan of the same edition, page by page, without fetching its whole archive:
   `https://archive.org/download/<id>/page/n<N>.jpg` (n = the viewer's page index); name the leaf after the one it
   follows with a letter (`p2029a`), record it in `book.json` `source.extra_leaves`, and say so in `notes_on_text`
   (*Embassy to China*, 2026-11-20). Write the page map in the log: leaf ranges for cover, front matter, contents, each
   chapter start if easy, plates, appendices, index, advertisements, blanks; printed-page offset.
5. **Cache in Drive**: create the folder `<slug>` in "Travel Books" with the Drive connector, put its id in
   `source.json` as `drive_folder_id`, then
   ```bash
   python3 $R/tools/drive_cache.py pack $B/pages $B/parts --source $W/source.json --extra $B/src/*_djvu.txt
   # leaves added later (a plate volume, a page from another scan): the same with --append (new parts only)
   ```
   (leave out `--extra` if IA's OCR text is over 3 MB) and upload each listed part with the connector
   (`create_file`: `title` = part name, `parentId` = the folder, `contentMimeType: application/zip`,
   `disableConversionToGoogleType: true`, `base64Content` = the `sha256:…:path` string printed), recording
   each returned id: `drive_cache.py setid $W/source.json pages-003.zip <id>`. About 20 uploads for a 300-page
   book. **Give the uploads to a Haiku or Sonnet subagent** (the `todo` list, the folder id, the `setid` command; say that it uses no other tools: one called `add_repo` with made-up names, 2026-12-28): each
   upload costs the session about 700 tokens of context, and 83 uploads done in the session took 15% of the window
   (2026-12-03). Then delete `$B/src/*_jp2.zip` only after the full-size leaves for illustrations are extracted
   (step 6) — or keep it for the session.
   Later sessions: `python3 $R/tools/drive_cache.py fetch $W/source.json $B/pages`.
6. Full-size leaves for every page with an illustration, and for the cover:
   `python3 $R/tools/prep_pages.py $B/src $B/pages --full p0001,p0007,…` → crop now (stage 6 below) so that IA
   need not be asked again. If plates are found later that were missed, fetching from IA a second time is
   allowed; note it in the log.
7. Commit and push `$W` (book.json, source.json, log.md).

## 2. Draft

```bash
python3 $R/tools/ocr_claude.py --model opus --prompt $R/prompts/transcribe.md --images $B/pages --out $W/draft --workers 6
python3 $R/tools/normalize.py $W/draft
```
Leave out leaves that are not part of the book (colour card, covers without text, blank endpapers) with
`--pages a-b`; transcribe everything else, including contents, index and advertisements (they go in the
JSON). After the run: `log.jsonl` has no `error`; every page has a `.txt`; commit and push. The run is
resumable (finished pages are skipped), so a session that is cut off loses little.

**Pages refused by the output filter** (the run says how many; about 1 page in 100 so far, in runs of
consecutive leaves): do not retry and do not type them in the session (CLAUDE.md). Before `normalize.py`:
```bash
python3 $R/tools/ocr_fallback.py --images $B/pages --draft $W/draft     # the refused pages, from draft/log.jsonl
```
Tesseract reads each page and Opus corrects that reading against the image (a corrections list is not
refused). The page then goes through stage 3 like the others. These drafts start without italics, small
capitals, `[[cont]]` or note markup except what the corrector added, so: name the pages in the log
(`draft/fallback.json`), look at the Sonnet pass's changes on them with particular care, check their joins,
and proofread them against the scan: `audit_sample.py --no-seeds --pages …` (a proofreading call, not refused; every difference it lists is checked on a crop). The re-transcription check cannot read them (the filter refuses a re-reading too) and leaves them out. Say in `notes_on_text` which
printed pages were first read by OCR (`site/about.md` promises it). Tested 2026-11-19 on the five
refused pages of *Flying Leaves*: Opus and Sonnet both refused to draft them; both corrected the tesseract
reading without a refusal. A page refused here too stays without a file (preflight `leaves`) and the book
goes to `waiting`.

## 3. Page files and the second reading

```bash
mkdir -p $W/pages && cp $W/draft/p*.txt $W/pages/
python3 $R/tools/move_pictures.py $W/pages          # pictures typed mid-paragraph → after the paragraph
python3 $R/tools/tess_compare.py --pages-dir $W/pages --images $B/pages --out $W/tess.txt   # about a minute for 300 pages
```
- From here `$W/pages/` is the text. Commit and push.
- `tess.txt` goes to the spot-read (stage 4): every **passage** item (lost or doubled lines) is settled, and the
  word, pitch and empty-page items as before.

### 3b. Hard books only (§"Choosing the pipeline"): corrections pass and judge

```bash
python3 $R/tools/ocr_claude.py --model sonnet --prompt $R/prompts/verify.md --images $B/pages --out $W/verify \
        --corrections --context-text $W/draft --workers 6
python3 $R/tools/normalize.py $W/verify
python3 $R/tools/review.py $W/draft $W/verify --out $W/spots.json
python3 $R/tools/judge.py --spots $W/spots.json --verified $W/verify --images $B/pages --out $W/judge
python3 $R/tools/normalize.py $W/judge
mkdir -p $W/pages && cp $W/judge/p*.txt $W/pages/   # if pages/ already has hand edits, apply the judge's changes to them instead
python3 $R/tools/move_pictures.py $W/pages
```
- `review.py`: look at every correction that was not applied, every length outlier, every page with an error,
  and every `[[cont]]` change the verifier proposed. Since the review after 110 books a correction that only adds or
  removes `[[cont]]` is not applied (the verifier was wrong in 13 of 15 such changes): the draft's join stands, and
  review.py lists the proposal; the indent on the scan settles it. A `[[cont]]` change mixed with other changes is
  still applied and listed apart.
- `judge/report.txt`: every "neither", every spot not marked sure, every case where the judge sided with the
  draft, and every change towards a more modern or more usual spelling is looked at on a crop
  (`crop_spot.py $B/pages/pNNNN.jpg 'three words there' $S/c.png`) and the page file in `$W/pages` edited.
  A subagent (Opus) can do a batch of these; it gets the crops, not the conclusion.

## 4. Structure pass (the session, in page order)

Write a first `book.json` (divisions from the scan check’s page map) and run preflight **before** the spot-read, and give the
spot-reader its `look` lists along with `tess.txt`: one reader settles everything (2026-12-27).

- Headings: one `#` per main division, matched against the printed contents; chapter summaries as
  `[[subtitle]]`; running heads gone. Models choose heading levels page by page: make them consistent.
- `book.json` `divisions`: front matter, title page, contents, list of illustrations, index, advertisements
  (kinds and which are left out of the reading editions: `style.md`). **The title page is the first page of the
  editions** (Tom, 2026-11-22): give it kind `titlepage` (its verso goes with it), check its page file against the
  scan line by line (every printed line or phrase a `[[center]]` paragraph, capitals as printed; `[[right]]` where
  set right), and give every `#` heading before the first chapter its kind (preface, introduction …), since the
  picture on the book's page links to the first `chapter` (`book-json.md`). Look at `01.html` in the build.
- **Contents** (Tom, 2026-11-19, `preferences.md`): decided book by book, the same in the web pages, EPUB and
  ODT. Follow the printed contents; deviate where a reader of the digital edition is better served. Compile and
  print the entries (`python3 -c "import json,sys; sys.path.insert(0,'$R/tools'); import compile_book,
  render_html as rh; b,_=compile_book.compile_book('$W'); [print(n[0], len(n[3])) for n in rh.toc_tree(b)]"`)
  and look at them as a reader would:
  - alike within the book: every chapter with its summary or none (`"toc": {"subtitles": "all"}` when the
    printed contents gives them in full; a long summary otherwise drops from the entry);
  - neither too many nor too few: a long text with one entry (a diary, a journal, one long chapter) gets
    entries of the editor's, about one per 5–10 printed pages, at natural breaks: spans of dates and the places
    visited (`toc_entries`); sections the printed contents lists (appendices) get its titles (`"editor": false`);
  - a long division with such entries (over 50,000 characters) is **split**: each entry is a page of its own in the
    web pages and the EPUB and starts a page in the ODT, under its title (Tom, 2026-11-22; `style.md` §Editions).
    Choose the entries as pages: each of a comfortable length (about 5–15 printed pages), beginning at a paragraph
    where a reader could start, with a title that says what it covers. Look at two of the pages in the build;
  - parts nest their chapters; a part title with only a subtitle is still a part.
  Say in `notes_on_text` what the contents add to the print, and in the log what was decided and why.
- Page joins: preflight's `joins` and `hyphen-joins` lists; `keep_hyphens` for real compounds.
- Notes: marks pair up; a note continued over the page is `[[fn cont]]`.
- Printer's errors: `[[corr printed|corrected]]` only for the unmistakable (`style.md`).
- **Pages of marked pronunciations or many accents** (a glossary, a pronunciation key, a vocabulary; review after 165 books): an Opus subagent reads every mark on 3x crops of the full-resolution leaves (`prep_pages.py --full`), not on the 1800 px pages; the judge sides with the more usual mark (*Rambles in Ceylon* “cathedrâ”, *A Flight for Life* about 120 marks in its glossary).
- **A printed errata list** (review after 130 books): apply it right after the judge, by an Opus subagent with crops, each entry's
  printed word checked on the scan (insertions and deletions attached to a neighbouring word: `[[corr sold|sold to them]]`). An errata
  word that the file already has in its corrected form is a silent correction by the models, not a sign that the print is right:
  *Round the World* had 23 (the drafts read the owner's ink and the sense), and the spot-read before had found only 2.
- **Publishers' catalogues and advertisements** (review after 226 books: the largest class of errors left in published books): an Opus subagent proofreads every such page on crops, word for word and mark for mark (figures upright inside italic lines, run-over title lines in small capitals, display lines kept apart), before the check. Small capitals are judged against the capitals and small capitals of the body type on the same page, never against a title’s larger display line (*Everyday Life among the Head-Hunters*, 2026-12-21: 260 run-over lines wrongly made small capitals and undone).
- Spot-read against the scan every page with a table, verse, a letter, an inscription, or anything unusual, and the front
  matter and every page with a footnote: an Opus subagent with the page files and images, reporting differences only
  (review of 2026-11-20: most printer's errors and misread accents of the last books were found here).
  The same subagent (or a second one, for a long book) settles every item of preflight's `misprints`, `rare-forms`, `italic-figures`,
  `missing-stop`, `accents`, `after-block` and `closed-compounds` lists on crops (for `closed-compounds`: hyphenated only where the print splits the word at a line end and the book prints it hyphenated in mid-line), and every item of `tools/tess_compare.py`'s list (run by the session
  first: `--pages-dir $W/pages --images $B/pages --out $W/tess.txt`, about a minute for 300 pages): words tesseract reads
  as a non-word where the file has a common word (`print?`) or the reverse (`misread?`), and pages whose line pitch says
  small type with no `<blockquote>` in the file, or a run of five or more lines set closer than the body (a part page
  of quotation one size smaller: *Islam Lands*, review after a hundred books). Contents, index and appendix pages in small type
  are listed by design: read past them, or give `--leaves` the chapters' range. Review after sixty-nine books: the tesseract comparison found most of the
  printed misprints of books 56–69; made a tool at the review after ninety-five books. Give the subagent the lessons of the book's triggers, above all “quotations set in the text type”: a letter in body type set off only by space is plain paragraphs, not `<blockquote>` (*Masked Tawareks*, 2026-11-28: the spot-read made four letters blockquotes).

## 5. Illustrations and cover

For each `[[image: …]]`: crop from the full-size leaf (`crop_image.py`, box in fractions of the leaf worked out
on the small image), save as `$W/images/pNNNN-k.jpg`, and look at every crop. Engravings and line drawings:
`--gray`. Longest side at most 1000 px, JPEG quality 75 (Tom, 2026-11-23; enforced by `crop_image.py` and test
`ImageLimits`), so a book with 100 plates stays under ~12 MB: every picture is in the site three times (web, EPUB,
ODT), and the site once had to stay under GitHub Pages' 1 GB (on Cloudflare since 2026-12-12: no file over 25 MiB). A large map is therefore not readable in the editions; its page links to the scan. Decorative head-pieces and tail-pieces
(ornamental cuts at chapter openings and ends) are cropped too (`--max 600`) and listed in `book.json` `ornaments`:
the editions show them small (Tom, 2026-11-20). `images/cover.jpg` (Tom, 2026-11-21): the front
cover **if the title is clearly readable on it**, otherwise the title page; if neither has a readable title, the first
page of the first chapter or a similar representative page. It is the picture on the book's page, the cover of the
EPUB and, from the next review, the book's picture in the carousel of the home page (`site.md` §"The carousel"). Alt text = the `[[image: …]]` description: say what is
shown, in a few plain words.

## 6. Metadata

Fill `book.json` (`book-json.md`): bibliographic fields from the title page (not from IA's catalogue record,
which is often wrong about dates and editions), author dates from a reliable source, regions, period of the
journey, the summary (`style.md` §Site text), `omitted_from_reading`, `notes_on_text`, `history`. Every name
in `regions` must be in `data/places.json` (the site's list by place; a test says which is missing); `period`
needs a four-digit year (the list by date). A JATSI book has `"collection": "jatsi"`.

## 7. Build and verify

```bash
python3 $R/tools/preflight.py $W --report $W/preflight.txt
python3 $R/tools/build_site.py --out $S/site --bookdir $W --only <id>   # then look at it (without --only every book is built: several minutes)
C=$W/check
python3 $R/tools/quality_audit.py sample $C --book $W                    # pages from data/quality/config.json
python3 $R/tools/quality_audit.py read $C --images $B/pages > $S/check.log 2>&1   # background
python3 $R/tools/quality_audit.py compare $C
python3 $R/tools/quality_audit.py decide $C --images $B/pages
python3 $R/tools/quality_audit.py todo $C --images $B/pages --crops $B/check-crops
python3 $R/tools/quality_audit.py report $C --final                   # once every spot is confirmed
```
- **Preflight must end PASS.** Fix causes in the page files; waive only what the scan justifies. Read every
  `look` list once: a real item there is fixed like any other. `leaves` is enforced: a refused draft page is never
  published. Leaves IA hides (`source.hidden_leaves`) do not count; any other leaf left out on purpose (an IA
  card) gets a waiver in `book.json` saying what it is, and a line in the log's page map.
- **Rendered look** (Playwright screenshots of `$S/site`): the book page, the first chapter, one with
  illustrations and notes, a late one; narrow and wide. Open the EPUB's chapters the same way if anything in
  the web pages looked wrong. Layout only: screenshots prove nothing about the text.
- **Re-transcription check** (`notes/quality.md`): start `read` as soon as the judge's results are in the page
  files (it needs no build), and do other work meanwhile. Confirm every spot in `todo.tsv` on its crop (Opus
  subagents; the session records each with `quality_audit.py confirm`, and looks itself at names, accents and any
  spot a subagent doubts). Fix every error of the text in the page files (small edits). `report --final` prints the
  record for `book.json`, e.g. `"audit": {"method": "retranscription", "version": 1, "date": "…", "pages": 40,
  "words": 10100, "differences": 23, "errors": 2, "fixed": 2, "seed": "…"}` (set `fixed` when they are fixed:
  preflight requires `fixed` = `errors`). Errors that show a pattern (the same kind twice) → `lessons.md` or a
  prompt line, as for any miss. Five or more errors → check 20 more pages (a second run directory: `sample $W/check2 --book $W --pages 20
  --seed "<id> v<n> more"`; leave out pages already checked) and look for the cause before publishing.
- Re-run preflight after any edit.

## 8. Publish

1. Sum the runs’ `cost` for the log and `metrics.md` first (`publish.py` removes `draft/` and `check/`). Then `python3 $R/tools/publish.py <slug>` (runs preflight again; moves `wip/<slug>` → `books/<slug>`; queue row; for version 1, the time in `data/published.json`, which orders the Books page's Newest — commit it).
2. `log.md`: versions row with the preflight stamp and the audit result; waivers and reasons; known issues.
   `notes/metrics.md`: one row.
3. Tests, commit, push, PR, merge. When the Pages run finishes, open the live book page once.
4. `git fetch origin main && git merge --no-edit origin/main`, run `tools/session_meter.py`, and go on to the
   next piece of work or close the session, as RESUME.md §3 says. Final message as RESUME.md §5.

## New version of a published book

Edit `books/<slug>/pages/` (or images, metadata); `version` + 1, new `date`, a `history` entry saying what
changed; preflight; an audit record for the new version (a new re-transcription check only if the text was
transcribed again — otherwise copy the record with the new version number and `"note": "text unchanged except listed fixes"`);
`publish.py <slug>`; log, metrics, errata status. No model calls needed for corrections.
A book redone from another edition or scan (*The Antipodes and Round the World* v2, 2026-12-05): after the judge, compare the new pages with the old version's word by word (map the leaves by printed page; strip markup; `difflib` on tokens) and have Opus subagents check every difference on the new scan: of 389 differences most were the author's revisions, but 33 were faults of the new text the pipeline had passed (straight apostrophes, a misread stop, a stray accent, italics) and 7 printed misprints came to light. Carry the old version's `[[corr]]` marks over where the new edition prints the same error, and compare the markup per page (notes, blockquotes, verse, centred lines) the same way.
Reasons to redo a whole book (Tom, 2026-11-19): a cleaner scan is found; the workflow has improved enough that
a new pass would correct a significant number of errors; the style rules have changed enough that the book
visibly differs from newer ones.

## Not yet solved

- Marginal notes: solved 2026-11-20 (`[[side: …]]`, `page-markup.md`; tests `SideNotes`).
- Folding maps and large plates scanned in sections; two-page spreads. A large map is shown at the column width,
  where its names cannot be read, and the editions do not link a picture to its full-size file (*Persia*, 2026-11-20).
- Eighteenth-century printing (long s, catchwords): the prompts say "long s → s, omit catchwords", untested
  here. Run the two-draft method on a sample first (p2e found Opus modernizes old spellings when drafting).
- Multi-volume works: one book id per work, volumes as parts; leaves named by item (`source.items` in
  `book-json.md`: vol. I p1000+, vol. II p2000+), tested on invented data only; the book page links and embeds every item.
- Endnotes printed at the end of the book rather than at the foot of the page. Tried in *Snioland* (2026-11-22): a “Notes” division, the numerals kept as `<sup>`, not linked.
- A second stream of small type running along the foot of many pages under the main text (not footnotes: “Excerpts from Tongan Official Documents”, *Brown Men and Women* pp. 268–286): solved 2026-11-22 (`[[stream]]`, `page-markup.md`; test `SecondStream`). It goes after all the other divisions; a stream that should stand elsewhere (after its own chapter, in the middle of a book) is not yet supported.
- A caption of two printed lines: solved at the review after 210 books (consecutive `[[caption]]` lines, `page-markup.md`; test `CaptionLines`). *Going Down from Jerusalem* p0197 and *Persia: The Awakening East* p0145, p0219 had their lines run together.
- A paragraph that runs on after a centred display line (a shop sign quoted in capitals, *The Heart of Japan* pp. 166, 168, 2026-12-08): `[[cont]]` is accepted only at a page top or after a block, so such paragraphs are set as new ones; a candidate for the compiler (with a test). *Travels and Experiences in Canada* (O’Leary, 2026-12-11) prints about 150 catchwords in small capitals as centred lines inside running sentences: typed inline in `<sc>` (assumed), so the editions do not centre them; a markup for a centred phrase inside a paragraph would show them as printed.
- A paragraph that runs on after a quoted verse or block (the next line set flush): solved 2026-11-27 (`[[cont]]` on the
  paragraph after the block → `continues` in the JSON, set without an indent; `page-markup.md`, test `RunOnAfterVerse`). The
  22 earlier books whose logs name such paragraphs as a known issue look the same in the editions already (a paragraph after
  a block is set flush); their JSON can be given the mark when each is next revised.
- A quotation’s paragraph that goes on over a page turn after a full stop is shown as two paragraphs (the compiler cannot tell; *Women of the Orient*, four places, 2026-12-24). A candidate for a markup, with a test.
- A footnote printed in more than one paragraph: solved at the review after 205 books (`[[fn para]]`, `page-markup.md`; test `NoteParagraphs`). Earlier books typed such notes as one paragraph (*Journey through the Caucasus*, *A Journey from Merut*, *The Antipodes and Round the World*, *Ten Weeks in Japan*, *A Scandinavian Summer*): give them the mark when each is next revised.
- Greek, Arabic or other scripts quoted in the text: transcribe in the script. Tried on a few words of Arabic (*A Land of Mosques and Marabouts*, 2026-11-20): Opus drafted them letter for letter, Maghrebi letters included (ڢ, گ, ک), and an Opus spot-read on crops checked them; digits are stored in reading order (a year printed reversed was marked `[[corr]]`). Rendering checked in the browser and the EPUB; a book with long passages is still untested. Open: the renderers do not tag such text with `lang`/`dir` (screen readers may pick the wrong voice): for a later session, with a test. Chinese script: *A Yankee on the Yangtze* (2026-11-22, about 400 characters in proverbs and the Sacred Edict) went through draft, corrections, judge and the builders; renders in the browser and the EPUB; spans tagged `lang` (test `test_han_script_tagged`); see `lessons.md` "Chinese or Japanese script". Japanese script (kanji,
  kana) will come with the JATSI books (`jatsi.md`): before the first book that has more than a few characters, try
  a sample page through draft, corrections and the three builders (does the EPUB reader's font have the
  characters? does LibreOffice's?), and write the result here. *Life in Japan* (2026-11-29, Tom: type the Japanese): four pages (a first-reader page, the katakana syllabary, the Lord’s Prayer set vertically with furigana, a hymn) shown as pictures with their Japanese typed after them in reading order by an Opus subagent on full-size crops and checked by a Sonnet subagent; furigana not typed (no ruby markup: a candidate); renders with `lang="ja"` in the browser build. *Echoes from Japan* (2026-11-27): a boxed page of about 80 katakana in vertical columns (John iii. 16) was drafted by Opus in reading order, one kana corrected on the scan by the spot-read (ヲ → ヱ); renders in the browser build; EPUB and ODT passed preflight (fonts not checked by eye).
- Chapter subtitles printed in italics: `roman_long_italics` sets those of two or more words roman and leaves one-word ones italic, so one book's subtitles can look different from each other (*Three Weeks in Holland*, 2026-12-24). A candidate for the renderer (with a test).
- A dash at a page end before a new word (“of —— | Island”): the compiler joins without a space. Worked round by moving the word to the earlier page file (*Memories of Maoriland*, 2026-12-27); a candidate for a markup, with a test.
