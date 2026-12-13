# Quality: sampled re-transcription

Tom, 2026-12-06 (`preferences.md`): the measure of the texts' accuracy is no longer the planted-error audit
(`tools/audit_sample.py`, retired), which measured how many planted errors a proofreader caught, not how many
real errors were left. For 180 books it reported 26/27 to 30/30 and "0 real errors in 6 pages", while
*The Antipodes and Round the World* v2, compared word by word with v1, showed 33 faults that draft, corrections
pass and judge had passed in 184,000 words (about 0.18 per 1,000 words; half of them apostrophes, italics and
small capitals, which that audit did not compare at all). Six pages are about 1,500 words: at such a rate the
expected find was 0.3 errors, so "0" said nothing.

The measure now: pages are **transcribed again from the image by a fresh call that never sees the text**, compared
word by word, every difference decided on the scan, and the text's confirmed errors counted per 1,000 words.
One tool does it all: `tools/quality_audit.py` (its docstring has every command).

| Use | When | Pages | Run directory | Result |
|---|---|---|---|---|
| Weekly audit of published books | the routine session after 7 days (`ledger.py` says "QUALITY AUDIT DUE") | 240, stratified | `data/quality/runs/<date>/` | `data/quality/audits.jsonl`, `errors.json`, the site's `quality.html` |
| Check of a book before publishing | every book, workflow §7 | `config.json` `book_check_pages` | `wip/<slug>/check/` | `book.json` `audit` (preflight enforces), `data/quality/book_checks.jsonl` |

## The weekly audit: a proofreading-only session

When `ledger.py` says **QUALITY AUDIT DUE** or **QUALITY AUDIT IN PROGRESS**, the session does this and nothing else:
no new book, no stages of a book in progress, no vetting of candidates, no errata, and the confirmed errors are not
applied (later sessions do that: RESUME.md §2). It may stop at any step and commit; the next session continues.

```bash
R=<repo>; S=<scratch>; D=$(date +%F); RUN=$R/data/quality/runs/$D; IMG=$S/qa/img
python3 $R/tools/quality_audit.py scans --images $S/qa          # scan kind of books published since the last run (Drive, one page each)
python3 $R/tools/quality_audit.py sample $RUN                   # strata, seed, 240 pages -> sample.json: COMMIT AND PUSH NOW
python3 $R/tools/quality_audit.py fetch $RUN --images $IMG      # Drive cache parts holding the pages (scratch only)
python3 $R/tools/quality_audit.py read $RUN --images $IMG > $S/qa/read.log 2>&1   # background; readers as sample.json says
python3 $R/tools/quality_audit.py compare $RUN
python3 $R/tools/quality_audit.py decide $RUN --images $IMG     # one blind call per page with spots (Opus)
python3 $R/tools/quality_audit.py todo $RUN --images $IMG --crops $S/qa/crops
# confirm every row of todo.tsv on the scan (below), then:
python3 $R/tools/quality_audit.py report $RUN --final
```
- **Sample.** Pages with at least 100 words of every published book; strata = the period in which the book's text was
  made (the books cut into three runs of about equal words by their `audit.date`) × the scan kind
  (`data/quality/scans.json`: `grey`, `black-white` (pure white paper: bilevel or very high-contrast scans), `dark`
  (microfilm, browned paper)), measured from one text page's histogram; proportional to words, at least 15 pages a
  stratum. Seed `weekly <date>` unless given; sample.json holds the seed, its integer, the strata and the pages. A
  sample is drawn once: never draw again to get another result.
- **Re-reading.** `ocr_claude.py --halves` with `prompts/transcribe.md` (the whole page plus its halves enlarged:
  the published drafts were mostly made from the whole page, so the new reading is less likely to repeat a misreading),
  then `normalize.py`. The re-readings are committed under `read/<reader>/` (text only; images and halves stay in
  scratch). A page refused by the output filter is not retried and not typed: it is left out and named in the report.
  A page whose re-reading is less than 80% like the text (another page read, notes in another order) is left out too.
- **What is compared** (and what not): the tool's docstring. The comparison is of the printed form (`[[corr]]` →
  the printed reading); quotes are curled as the compiler does.
- **Decision.** For each page with differences, one Opus call sees the page and its enlarged halves and, for each spot,
  the readings labelled A/B(/C) in a shuffled order (which is the text's is not told). A spot where it picks the text's
  reading with high or medium certainty is the re-reading's error. **Every other spot is confirmed on the scan.**
- **Confirming** (`todo.tsv`: the readings, the decision, the image and a crop made by `crop_spot.py`): Opus subagents,
  about 25 spots each (all the spots of one page in the same batch: in the first run two subagents given halves of one
  page disagreed on whether its figures were italic), look at each crop (and the page where the crop missed) and return spot, verdict (`text` = the
  published text is wrong, `reread`, `ambiguous` = the print cannot settle it), the printed reading for `text`, and the
  kind. The session records each with `quality_audit.py confirm RUN SPOT VERDICT --printed … --kind … --by subagent`,
  and itself looks at every `text` verdict that would change a proper name, a foreign word or an accent, at every
  spot a subagent doubts, and at a few others per batch (RESUME.md §3 "Spare the context"). As with judge spots:
  the printed reading wins, a misprint in the print is not an error of the text (it may need a `[[corr]]` mark: say
  so in `--note`). Never type out more of a page than the few words of a spot.
- **Report.** `report.md` in the run: the rate per 1,000 words weighted by the strata's share of the words, with a 95%
  interval (the wider of a bootstrap over pages within strata, since errors cluster, and the exact Poisson interval on
  the count); by stratum, by book (wide intervals: a book has only a few pages in one run), by kind; the re-readings'
  own errors by kind; with two readers the capture–recapture estimate. `--final` refuses while any spot is
  unconfirmed; then it appends the run to `audits.jsonl`, the errors to `errors.json` (`"status": "to apply"`), and
  sets `config.json` `book_check_pages` from the last four runs (two errors expected per book check, 10 to 40 pages).
- **After the report:** a row in the log below; every kind of error that came up more than once in this run or the last
  ones goes into the transcription or proofreading instructions (`prompts/_rules.md`, `_verify-task.md`,
  `tools/make_prompts.sh`), a preflight check (observe), or `lessons.md`, as `improvement.md` says; tests, commit, PR,
  merge, check the deploy (the site's page changes) and open `quality.html` once.
- **Cost** (first measured 2026-12-06 on two pages of *The Antipodes*: Opus with halves $0.106 a page, 8 seconds a
  call): 240 pages ≈ $25 per reader in API-equivalent terms and a few minutes with 6 workers; decisions a few dollars;
  then the confirming by subagents, which takes most of the session's time. Write the first run's real figures here.

**The first run** reads every page twice, with Opus and with Sonnet (sample.json `readers`, set because no run is
logged yet), to measure what one reader misses: the report gives each reader's finds and the Chapman estimate of the
total. **Sonnet joins the weekly run** (`config.json` `readers`) if it finds a fifth or more of the confirmed errors
on its own (the second reader's `only_second` over all errors found), or if the estimate says one reader misses more
than a quarter of the errors; otherwise the weekly run stays with Opus alone. The session writes the decision and the
numbers here.

**Decision, 2026-12-06 (first run):** Sonnet found 6 of the 20 confirmed errors, all also found by Opus (`only_second` 0);
the Chapman estimate is 20.0, so one reader (Opus) missed none that two found. `config.json` `readers` stays `["opus"]`.
Real figures: Opus reading $24.96 (240 pages, 375 s with 6 workers), Sonnet $12.31 (279 s), decisions $3.78; the
confirming of 112 spots by five Opus subagents took about 2 minutes, and the session's own looks (the doubts, the
accent, a disagreement between two subagents on one page) about 15 minutes.

## Known gaps

- **Pages without a cached image are not sampled** (`sample.json` `not_cached` counts them). The two caches found incomplete on
  2026-12-06 (*Here and There among the Alps*: 58 of 216 leaves; *A Summer Tour in Finland*: its three leaves from a second
  scan) were completed the same day with Tom's leave (`preferences.md`): every published page is now cached. A new gap is a
  question for Tom.

## Confirmed errors: applying them (later sessions)

`data/quality/errors.json` holds each confirmed error: book, leaf, the text's reading, the printed reading, the words
before and after, kind, run. A normal session (RESUME.md §2) applies those of a book together as a new version: a
small edit of each page file (find the words before and after; check each against the page file, and the crop if the
page file differs from what the entry says), `version` + 1, a `history` entry ("N errors found by the weekly check
corrected"), the audit record copied with the new version and a `"note"`, preflight, `publish.py`; then each entry's
`status` set to `applied` with `"version"`. An entry that turns out wrong: `status` `not applied` with the reason.

## The check of a book before publishing

Workflow §7. The same steps on the book's own pages: `sample $W/check --book $W` (seed `<id> v<version>`, pages as
`config.json` says), `read`, `compare`, `decide`, `todo`, the confirming, `report --final`, which prints the
`book.json` `audit` record and the fixes. Fix every error in the page files, set `"fixed"` to their number (preflight
`audit` requires `fixed` = `errors`), re-run preflight. The book check's errors are fixed before publication, so
they are not in the weekly rate; `book_checks.jsonl` keeps them, for the reviews (what the pipeline leaves).

## Assessment for Tom

Due after three weekly runs or on 2027-01-03, whichever is first (`ledger.py` says so): how well the method works
(the rates and their intervals, what kinds of error it found and what changed because of it, what the first run's
two readers showed, the time and cost per run, the book checks' finds against their cost), and a recommendation
(keep, change the sample size or interval, change readers, stop). Write it here, under this heading, and **repeat it
in every session's final message until Tom answers**; his answer goes in `preferences.md` under a heading containing
"answer on the quality assessment", which silences the reminder.

## Log

| Run | Pages (books) | Words | Readers | Spots | Errors of the text | Rate per 1,000 words (95%) | Kinds | Cost $ | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-06 | 240 (126) | 59,924 | Opus, Sonnet | 228 (116 settled by the blind decision, 112 on crops by five Opus subagents; 1 ambiguous) | 20 | 0.31 (0.04–0.76) | italics 18 (figures put inside the italics of “8vo”, “27th”), punctuation 1, diacritics 1 | 41.0 (Opus reading 24.96, Sonnet 12.31, decisions 3.78) | 13 of the 20 on one page, a publisher's catalogue at the end of *Wanderings and Wonderings* (Aubertin, p0531: 8 upright in “8vo”); without it 7 errors, about 0.12. Italic figures added to `_rules.md`. Sonnet found no error alone: the weekly run stays with Opus. Readings took 6 minutes; the whole run about 1 hour |
| 2026-12-13 | 240 (143; 238 compared, 2 re-readings under 80% alike) | 63,157 | Opus | 106 (49 settled by the blind decision, 57 on crops by three Opus subagents; 4 ambiguous) | 36 | 0.53 (0.05–1.15) | italics or small capitals 34, diacritics 1, quotation mark 1 | 27.35 (Opus reading 25.29, decisions 2.07) | 31 of the 36 on two publishers' catalogue pages: *Wanderings and Wonderings* p0499 (16: upright figures put inside the italics of “8vo”, “12mo”, the same fault as p0531 in the last run) and *Our Home in Cyprus* p0389 (15: run-over lines of titles in small capitals typed as full capitals). Without them 5 errors, about 0.08. Both books' other catalogue pages probably have the same faults: the session that applies the errors looks at all of them. Run-over small capitals added to `_rules.md`. `confirm` now takes `--printed ''` (nothing printed); `compare` skips a table's separator row (it was counted as printed dashes). Whole run about 40 minutes |
