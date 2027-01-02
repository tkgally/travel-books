# Lessons — a checklist keyed to what the book has

Read **Always**, then only the sections whose trigger matches the book. Every line is something that went wrong
once, here or in pdf-to-epub ("p2e", the private project this pipeline came from). Rules for this file: a
lesson a script can check goes into `tools/preflight.py` or a test instead, and is listed under "Now checked by
tools"; otherwise one or two lines under the right trigger; when a section passes ~12 items, merge or delete.

## Now checked by tools

| What went wrong | Caught by |
|---|---|
| Markup showing in the book; `〓` left in | preflight `markup`, `stray-markup` |
| Straight quotes | compiler; preflight `straight-quotes` |
| Notes without references and the reverse | compiler; preflight `compile` |
| Text lost or reordered between page files and an edition | preflight `conservation` |
| A missing `[[cont]]` at a page top | preflight `joins` (observe; its other half, "[[cont]] after a closed sentence", was dropped at the review of 2026-11-20: 65 alarms, 0 real) |
| Misread or misprinted page numbers | preflight `folios` (observe) |
| Headings that differ from the printed contents | preflight `contents` (observe) |
| Small capitals typed as capitals; old spacing left in | `normalize.py`; preflight `sc-caps`, `spacing` |
| A builder change breaking an earlier book | test `Books` |
| An invisible character in a page file (a judge’s soft hyphen in “Mac\u00adDonnell”, *The Antipodes* v2) | preflight `invisible` (observe, review of 2026-12-07) |
| A compound split at a line end typed closed up (“sightseeing” where the book prints “sight-seeing”; *From Hong-Kong to the Himalayas*, three) | preflight `closed-compounds` (observe, 2026-12-07): settle each on the scan in the spot-read |
| A sentence running on after a verse or quotation left without `[[cont]]` (spot-reads found 8–25 a book) | preflight `after-block` (observe, review of 2026-12-07): paragraphs after a block that start in lower case |
| Lines above the `#` heading of a left-out division (a catalogue's address, a date) ending the last reading page; catalogue `#` parts without a divisions entry becoming reading chapters (*Picnic Party*, *Finland*, *Canaries*, *Jamaica*) | preflight `omitted-edges` (observe; review after 125 books) |
| Headings, chapter titles or captions left in capitals | preflight `heading-caps` |
| A missing illustration file crashing the EPUB build [found by the tests, 2026-11-19] | compiler warning; test |
| A finished book failing `conservation` because the compiler moved a plate or a captioned frontispiece [*Sketches Awheel*, 2026-11-19] | preflight compares image captions apart from the text; test `MovedImages` |
| A draft page refused by the output filter and left out unnoticed | `ocr_claude.py` says so at the end of the run; `ocr_fallback.py`; preflight `leaves` |
| A frontispiece left in the front matter, so missing from the reading editions [first book, 2026-11-19] | book.json `frontispiece`; test (set it whenever the book has one) |
| `setup_env.sh`'s https rewrite of the apt mirrors matched nothing (`\|` inside `s|…|`), so apt hung on plain http for 20 min [2026-11-19] | fixed; test `SetupEnv` |
| `drive_cache.py fetch --pages p2029b` refused leaves with a letter (added from another scan) [*Embassy*, 2026-11-20] | accepted; test `DrivePages` |
| `drive_cache.py fetch --pages a,b,c` read the list as one name and fetched the wrong parts without a word [2026-11-19] | lists and ranges accepted, anything else refused; test `DrivePages` |
| A part title with a `[[subtitle]]` ("Flying Leaves. / From the East.") taken for a chapter, so its chapters did not nest under it [*Flying Leaves*, found 2026-11-19] | compiler; test `Contents` |
| Side-notes (marginal notes) lost between page files and JSON, or shown in the editions [*Embassy to China*, 2026-11-20, before the first run] | preflight `conservation` (side-notes apart); test `SideNotes` |
| A paragraph moved by the verifier (before a picture → after its caption) judged one way at one end and the other way at the other, so `judge.py` dropped it [*Rambles*, p0092, 2026-11-20] | `judge.py` keeps the verifier's reading at both ends; test `test_judge_move_judged_both_ways_keeps_text` |
| A paragraph interrupted by an engraving in the middle of a page split in two (`[[cont]]` dropped) [*South by West*, 2026-11-19] | compiler joins it; test `ImageInParagraph` |
| A paragraph cut in two by an engraving mid-sentence: no `[[cont]]` after the caption, so the compiler cannot join it [*South by West* v1, four pages, found at the review of 2026-11-20] | preflight `image-splits` (enforce since the review after fifteen books); test `ImageSplits` |
| Straight apostrophes in book.json text written by hand (summary, subtitle, contents titles), shown on the site as written [*West Coast of Africa*, 2026-11-20; three earlier books] | preflight `site-text` (enforce since the review after twenty books); test `SiteText` |
| A word spelled with different accents in different places, misread by every stage [*Land of the North Wind*, 35 pages, 2026-11-20] | preflight `accents` (observe: a list of groups to look at on the scan); test `Accents` |
| The verifier dropped a letter's heading at a page top and the judge agreed, sure, taking it for a running head, so the spot never reached report.txt [*Summer Greetings from Japan*, 2026-11-20] | `judge.py` always reports a spot that touches a `#` line; test `test_judge_heading_spot_always_reported` |
| A footnote's table and second paragraph typed after the note on lines of their own, so set as body text [*My Life in Mongolia and Siberia*, 2026-11-20: caught only by the rendered look] | preflight `note-tail` (observe); test `NoteTail` |
| A correction on an unnumbered page listed by its leaf name on the book page | the division's title ("Contents, unnumbered page"); test `CorrectionPage` |
| The verifier left out a picture and the judge agreed, "sure: medium" [*Zephyrus* p0171, 2026-11-20] | `judge.py` keeps the draft's `[[image:]]` line unless the verifier put it elsewhere, and reports the spot; test `test_judge_never_drops_a_picture` |
| The verifier left out a plate's caption line and the judge agreed [*Western Wanderings* p0312, 2026-11-22] | `judge.py` keeps `[[caption]]` lines like pictures; test `JudgeKeepsCaptions` |
| Captions with a straight apostrophe or a leading tag made `conservation` (captions) fail though nothing was lost [*Alaska*, 2026-11-20] | captions sorted by their squashed text; test `CaptionOrder` |
| A stanza ending at a page foot joined to the next page's first stanza by `[[cont]]` [*Twelve Years in Canterbury*, 2026-11-20: caught by the rendered look] | preflight `verse-joins` (observe: stanza lengths on both sides); test `VerseJoins` |
| A book without `images/cover.jpg` | preflight `cover` (enforce since the review after thirty books) |
| The verifier dropped two page-top `[[cont]]` marks, applied unjudged as a markup change [*Nile without a Dragoman*, 2026-11-21]; its `[[cont]]` changes were wrong 13 times in 15 by the review after 110 books | `corrections.py` does not apply a change that only adds or removes `[[cont]]`; `review.py` lists the proposals and every other `[[cont]]` change; tests `test_review_cont_changes`, `test_corrections_keep_draft_cont`, `test_review_lists_unapplied_cont` |
| A printed turned or wrong letter in a common word (“ean” for “can”, “aud”, “iu”, “conld”) copied faithfully by draft, verifier and judge and never marked [*Trans-Caspia*, a reader, 2026-11-21; 7 more in 6 books; “iustead”, “wc”, “ofl ive” in *The Bridal and the Bridle*, found only by the spot-read, 2026-11-22]; “th” for “the” at a line end, *Cordillera and Pampa* and *Bridal*, a reader, issue #169 | preflight `misprints` (observe: every item looked at on the scan); test `Misprints` |
| A letter printed three times running (“villlages”, “acccount”), copied faithfully by every stage and never marked: 42 in 34 books (a reader, issue #589) | preflight `misprints` (observe); test `test_tripled_letters` |
| Printed misprints in less common words (“hnndred”, “numher”, “entranee”, “pertorm”) kept faithfully and never marked: 15 in 11 books [review after forty books]; a dropped or transposed letter (“magificent”, “clegyman”): 36 in 22 books [review after fifty-five books] | preflight `rare-forms` (observe: the collection as dictionary; confusable letters, and for words seen once a dropped or transposed letter); test `RareForms` |
| A picture's lettered title put only in its description, and cropped away [*To the Golden East*, 9 sketches, 2026-11-29] | preflight `image-titles` (observe; review after 140 books); test `ImageTitles` |
| A word repeated across a line end (“of | of”), copied by every stage [*A Journey to Marocco*, seven, found by a spot-read's sweep, 2026-11-28] | preflight `doubled-words` (observe; review after 135 books); test `DoubledWords` |
| A full stop left out in print (“hard work and privation His orders”) copied faithfully by every stage and never marked [*The Golden Dagon*, a reader, issue #117, 2026-11-21; 15 more in 12 books] | preflight `missing-stop` (observe: every item looked at on the scan); test `MissingStop` |
| A plate's cross-reference (“[*See* page 107.”) or “To face p. N” typed as a line of its own after the caption, so the next page's `[[cont]]` text was right-aligned under the picture [*Uganda for a Holiday*, 3 plates; *Argentine Plains*, 26 lines: caught by the rendered look] | preflight `caption-tail` (observe); test `CaptionTail` |
| A picture printed above a chapter's title on the same page put at the end of the division before [*Present-Day Japan*, six chapters, 2026-11-22: caught by the rendered look] | preflight `image-before-heading` (observe: move the picture after the title and subtitle); test `ImageBeforeHeading` |
| Chapter openings typed in small capitals where the print has full capitals (or the reverse) [*Mexican Trails* 2, *Japan As We Saw It* 5, 2026-11-26] | preflight `openings` (observe: every item looked at on the scan); test `Openings` |
| Printed misprints silently corrected by every model (“scentific”, “disre-pect”), misreadings, and whole pages of small-type quotation typed as body text (*Round about Armenia* 3, *From Japan to Jerusalem* 2, *Gentle Japs* 4): found by hand-written tesseract and line-pitch scripts in the spot-reads [2026-11-22 to 2026-11-26] | `tools/tess_compare.py` (lists for the spot-read; on *Armenia* pp. 140–270: all 7 small-type pages, no false pitch item); test `TessCompare` |
| Part pages of quotation one size smaller (pitch 42 against 45) typed as body text, missed by the page pitch test [*Islam Lands*, 5 pages, found by the spot-read's own measure, 2026-11-26] | `tess_compare.py` runs of close lines (review after a hundred books: on *Islam Lands* with the blockquotes taken out, 13 of its 18 blockquote pages listed, 1 false item in the chapters); test `test_run_items` |
| A table running over a page shown as two tables (the last row alone) [*Five Months in Labrador* p0092, caught by the rendered look, 2026-11-27] | `[[cont]]` before the first row on the next page (compiler; test `TableAcrossPages`) |
| A stray line break splitting a paragraph in two [*Five Months in Labrador* p0029, caught by the rendered look, 2026-11-27] | preflight `line-breaks` (observe); test `LineBreaks` |
| A blank verso with show-through typed by the draft as a whole page of contents (made-up entries), kept by the corrections pass and the judge [*Five Months in Labrador* p0016, found by the spot-read, 2026-11-27] | `tess_compare.py` lists pages tesseract finds nearly empty (0 items on *Islam Lands*); test `test_empty_items` |
| The corrections pass filled 12 blank plate versos with pictures it saw through the leaf (*Our Neighbourhood*, 2026-11-27; the length outliers showed it) | `corrections.py` does not replace a `[[blank]]`; `review.py` lists the proposal; test `test_corrections_keep_blank` |
| Pictures typed mid-paragraph by the corrections pass or the draft (four books, by hand) | `tools/move_pictures.py` (run in stage 3); test `MovePictures` |
| Two figures set by the corrections pass inside a word split at a line end (“en-” \| figures \| “[[cont]]able”), left by `move_pictures.py`, which looked for text right after one picture [*To the River Plate and Back* p0134, 2026-12-19, found on the judge report] | `move_pictures.py` takes a run of pictures and joins a split word without its hyphen; test `test_two_pictures_inside_a_hyphenated_word` |
| The compiler crashed (KeyError `leaf_end`) on a stray `[[caption]]` (a plate's credit line typed as a second caption) followed by the next page's `[[cont]]` [*Islam Lands*, 2026-11-26] | fixed; test `StrayCaptionThenCont`. Credit lines go in the one `[[caption]]`, after the caption and a full stop (as in *An Autumn Tour in Western Persia*) |
| A part page with an epigraph (verse or a quotation under `# Part I` and its `[[subtitle]]`) compiled as a chapter, so the contents were flat [*The Burden of the Balkans*, 2026-11-29: caught by the rendered look] | compiler (a part when a chapter follows); test `test_part_with_epigraph` |
| A word split at a page break inside italics or small capitals (“<i>Sun-</i>” \| “<i>day</i>”) shown as “Sun- day” (*Recollections of Four Years in Venezuela*, *Casuals in the Caucasus*, *A Visit to India, China, and Japan*; 38 places in 33 published books) | compiler `hyphen_outside` (review after 231 books); test `ItalicHyphenJoin`. A compound still needs `keep_hyphens` |
| A `compile` waiver passed preflight, but test `Books` failed once the book was merged and stopped the deploy of the site; the cause was two footnote tables set as body text (preflight `note-tail`, read and not acted on) [*Brown Men and Women* v1, 2026-11-22] | `publish.py` refuses compile warnings other than hyphen joins; test `test_publish_refuses_compile_warnings`. A table in a footnote is made one line of its note |
| A sentence split by a picture whose second half begins with a capital, a dash or a quotation mark (“which once inhabited \| picture \| Argentina”, *To the River Plate and Back* p0283; *Assam*, *By Fell and Fjord*, *Copping*, *Parsons*: all caught only by the rendered look) | preflight `image-splits-open` (observe; review after 250 books); test `ImageSplitsOpen` |

## Tables inside footnotes, with their own notes

- A table printed in a footnote is run on within the note (`[[fn para]]` lines). Notes on the table itself are typed there as plain * and †: `[[fnref]]` inside a note fails `conservation` (*The Mikado’s Empire* p0281, 2026-12-30).
- A chapter summary that follows a verse motto is left out of the contents entry: give that division a `toc_title` (*The United States and Cuba*, ch. IX).
- Verse quoted inside a footnote is typed one printed line to a `[[fn para]]` line; a `<verse>` block after the notes is set as body text (preflight `note-tail`; *A Vacation in Brittany*, three pages, 2026-12-31).
- Chapter head-pieces that are views with captions, printed above the chapter heading: move picture and caption after the heading and subtitle (preflight `image-before-heading`; the same book, 19 chapters).

## Always

- When The Online Books Page lists a book outside HathiTrust, read the format note and the link before queuing it (Clutterbuck, *About Ceylon and Borneo*, had an HTML edition; found only at the start, 2027-01-01).
- A blank leaf inside the drafted range needs a page file of two lines, `[[page ?]]` then `[[blank]]` (preflight `markup` caught 17 written without the first, *A Voyage in the ‘Sunbeam’*, 2026-12-31).
- A former owner’s ink corrections can run through a whole copy, not only where the scan check saw them (*Coos-coo-soo*, 2026-12-31: accents, commas, and words changed or rubbed out on many pages). When any are seen, tell the spot-reader to search every page for gray ink and to type what is printed.
- Death dates are not looked up, but one that is known to be recent counts: where life plus 70 years ends only on a coming 1 January, hold the book until then (assumed; *A Summer and Winter on Hudson Bay*, C. K. Leith d. 1956, 2026-12-29). Say it in the queue row’s `waiting_for`.
- Long-s printing (before about 1800): a draft can read a long s as f and make a real word (“fingers” for “singers”, *Letters from Italy*, 2026-12-28), which the spot-read, the re-transcription check, and preflight passed. Have a reader search every word with f for a likelier word with s.
- Black or blank plate versos (a scan that shows them solid black): the draft may write a comment about the page instead of `[[blank]]` (*A War Photographer in Thrace*, 23 pages, 2026-12-28; preflight `markup` caught it). Set those page files to `[[blank]]` before preflight.
- A carelessly printed book: *Letters from East Longitudes* (2026-12-23) had 35 misprints marked by the spot-read and about 30 more found only when the rendered-look reader read the whole built text for sense. When the spot-read finds many, have the rendered look (or one more subagent) read all of the built text.
- A picture bound inside a left-out division (a map after the contents, a portrait after the preface): move its `[[image:]]` and `[[caption]]` lines after the next chapter's heading and rename the file to that page's id (*Paraguay*, *Perry journal*, 2026-12-22).
- A subagent can send a first report before it has finished, and that report can be wrong or invented (a page map with plates and titles that do not exist; a queue row "written" that was not), or it can go on editing page files (nested `[[corr]]` marks). Wait for its completion, check its claims against the files, and have a long job told to finish before replying (2026-12-22).
- Detached (`nohup`) runs send no notice and an idle container can restart under them (2026-12-29, both runs stopped unnoticed): wait in a background Bash command (`until` loop on the output files), which keeps the session awake and reports; after a restart, start the same command again (it resumes).
- A Haiku upload subagent has twice called `add_repo` with a made-up name although told not to (2026-12-28, 2026-12-29); it failed both times. Watch for it in the hand-back.
- Wait for model runs by counting output files, not with a `pgrep -f <script>` loop: in a background command `pgrep` may see nothing, or match the loop’s own command line and never end (2026-12-22, 2026-12-27).
- `pagemap.md` does not go to `books/` with the book, and seven published logs point to it (2026-12-25): put the page offset, the leaf ranges, and anything odd in the `log.md` itself before publishing (the old files are in the git history under `wip/`).
- A scan fetched from IA is cached in Drive at once, even if the book then goes to `waiting` or is rejected: *Niphon* was fetched twice (2026-11-23 and 2026-11-25).
- **Never publish an unchecked transcription.** Drafts run away, truncate, drop first lines, duplicate passages
  [p2e]: every page is compared with Tesseract (`tess_compare.py`) and every passage item is settled on the scan;
  hard books also get the two-reading pipeline (`workflow.md` §"Choosing the pipeline").
- Without the corrections pass (2026-12-23): handwriting on a title page or in a margin (inked quotation marks, *Our
  Neighbourhood*) can be typed as print: the spot-read looks for it.
- **Models silently restore what they think the text should be**: modern spellings, familiar place-names,
  regular grammar. A familiar title too: “Ta-ra-ra-ra-boom-de-ay” typed with three “ra” by every stage (*A Woman Alone*, 2026-11-22; found by the spot-read's tesseract comparison). The check is a second reading with a different bias, never the same model again [p2e].
- A spot-reader's own `[[corr]]` marks are read by the session before they stand: in *West African Islands* (2026-12-03) it marked a comma after the year on the
  title page, a comma in the contents and a colon in the catalogue, none unmistakable; taken out (`style.md`: only unmistakable errors).
- **Readers and judges are wrong about 1 time in 6–30** on the changes they propose [p2e]. A proposed change
  to a letter is looked at on a crop before it is accepted, above all one towards the more usual form.
- A page whose two readings differ in length by more than 5% needs a look (`review.py`): crop it before `pages/` is made. *Vacation Days* p0058: the Sonnet pass dropped two lines after a picture, the judge sided with it, and only the rendered look caught it (2026-11-22). Before publishing, compare each page's length in `draft/` and `pages/` by script. Do it also straight after `pages/` is made from the judge: *A Hoosier in Honduras* p0051 (2026-12-09) lost the end of a paragraph that wrapped round a picture (the verifier moved the text below the picture; the judge took the verifier's empty reading at one end and the draft's at the other); the subagent settling the judge spots found it.
- A picture the verifier moved into mid-paragraph can come out of the judge twice (its spot keeps the draft's picture, another takes the verifier's): *My Trip in the John Williams* p0058 and p0147 (2026-12-10). After `move_pictures.py`, count `[[image:` lines per page in `pages/` against `draft/`.
- A short word that begins a line after a line ending in a look-alike word is dropped by every stage (“Russian was | as limited”, *The Real Siberia* p0347, 2026-12-12: found only by the re-transcription check). Not checkable by a script without the line breaks; the re-transcription check is the net.
- `review.py`'s "not applied" corrections are unjudged and can be real: a dropped word (*Gentle Jehu* p0089 “are”) and a
  misread word (*Nile* p0206 “outang”). Crop every one.
- A judge spot that adds a hyphen at a line end (“sign-” | “setting forth”) is read with the next line: the verifier and the judge took a speck for a hyphen twice in *The Footpath and Highway* (2026-11-30), which would have joined two words.
- More reasoning effort is not better OCR; text-only clean-up without the image is not worth doing [p2e].
- Take the bibliographic facts from the title page, not from IA's record.
- Start the model runs first and do page-map work while they run — but only after the scan check has come back (a missing or damaged page found after the draft wastes it).
- Screenshots are for layout only; preflight and the audit are for the text.
- A split division whose `#` heading is followed by a line before the first entry's block (a centred note under a part title): put the first `toc_entries` entry at that line, or the division's first page is its heading alone (*From Saranac to the Marquesas*, Part II, 2026-11-30: caught by the rendered look).
- Read the generated contents as a reader would before publishing: the first three books went out with
  chapter entries unlike one another (long summaries dropped) and a 90-page diary as one entry; Tom asked for
  contents decided book by book (`workflow.md` stage 4 "Contents") [2026-11-19].
- Centred italic subheadings inside chapters: the Sonnet pass dropped five as if running heads, and the judge's “could not undo” left them out of `judge/`; when `report.txt` says so, start `pages/` from the draft and re-apply the other spots by hand (*A Woman Alone*, 2026-11-22).
- Running heads that repeat the chapter title: the Sonnet pass dropped 26 chapter headings as running heads, the judge restored 17 and “could not undo” 9 (*Japan for a Week*, 2026-11-22); same remedy: `pages/` from the draft. A running head kept as a heading at a page top is listed by preflight `running-heads` (since 2026-11-28; *Fair Lusitania*’s “# Contents.”).
- A running head that repeats a chapter's `[[subtitle]]` (not its `#` heading) is not listed by preflight `running-heads`: *Samoa ‘Uma* p. 153 (2026-12-17), “# The Palolo Anniversary.” mid-chapter, settled by the spot-read. A candidate for the check: compare page-top headings with the chapter's subtitle too.
- A running head that names a topic of each page (a different capitals heading on every page, no folio beside it: *Camp and Tramp in African Wilds*, 2026-12-18) was typed by the draft as a `##` or `#` section on five pages and kept by the judge; look at two page tops on the scan before taking a page-top heading in such a book as a section.
- List every `#` and `##` line after the judge: drafts type an odd running head (a chapter title on one page, "Index" on
  index pages, "List of Illustrations" on its second page) as a heading (*Path of the Conquistadores*: 4, 2026-11-20).
- A plate or map bound after the contents (after the title page): `frontispiece` puts it at the top of the first chapter, above its heading, not after the title page (*Travels in the Sandwich and Society Islands*, *On Trek in the Transvaal*, 2026-12-06: both maps; said so in `notes_on_text`). A candidate for the compiler: place such a picture after the title page.
- **Publishers’ catalogues and advertisements** hold most of the errors the checks find (*On Trek in the Transvaal* 5 of 6, *Through Norway with a Knapsack* 17 of 17 and 33 more on a proofreading, the weekly audit of 2026-12-13 31 of 36: figures inside italics, run-over title lines in small capitals typed as capitals, initials in small capitals, quotation marks). Every book with such pages: an Opus proofreading of them on PIL crops (tesseract hangs on them) before the check (`workflow.md` §4). The proofreader keeps each printed display line (title, author, edition) a paragraph of its own: *Voyage to Japan*'s proofreading ran them together and the check counted 6 errors (2026-12-14).
- A catalogue whose titles start in a large display size of capitals and run over in the body size of capitals (Longmans, 1905: *Everyday Life among the Head-Hunters*, 2026-12-21): the Opus proofreader measured the run-over lines against the display line, took them for small capitals and changed about 260; the re-transcription check disagreed on all 18 titles of its catalogue page, and a crop showed them as tall as the capitals of the body text (“Five”, “System”) and taller than true small capitals (“J. B<sc>rough</sc>”). Tell the proofreader to compare a run-over line with the capitals and the small capitals of the body type on the same page, never with the display line.
- Summaries drafted by a subagent are checked against the text before use: two of five in a week said what the book does not (*Bermuda*: “Nemo” as her husband; *From Batum to Baghdad*: an argument about Russia and Persia not found by a search). Grep the page files for each claim that is not plain narrative.
- Dates in the logs, `book.json` and the notes are UTC dates, as the sessions have always used (a routine run at 19:40 UTC is the next day in Tokyo; 2026-12-21 evening first wrote 2026-12-22 and was corrected).
- A head-piece printed above a running title that is left out (“the book's title above Chapter I”, kind `front`) is lost with it: put the `[[image:]]` after the title, above `# Chapter I` (*Across Central America*, 2026-11-28: caught by the rendered look). That works only for an ornament (listed in `ornaments`); a drawing or photograph there is still lost: put it after Chapter I's heading and `[[subtitle]]` lines (*Untrodden Paths in Roumania*, 2026-11-29: caught by the rendered look).
- `omitted_from_reading` names only what a division really leaves out: a printer's imprint after “The End” stays in the
  last chapter (*Kothari*, 2026-11-20: caught by the rendered look).
- The scan check follows the roman folios of the front matter too, and reads the join of every pair of front-matter pages: *To the Andes* (2026-12-10) lacked the leaf of preface pp. viii–ix (p. vii, the heading page, has no folio), and a subagent check that followed pp. 1–174 passed it; the spot-read saw that the preface did not run on. Taken from the Toronto copy.
- A Kirtas scan with the outer edge of a leaf lost in a tight binding (the last letters of every line: *Sunny Lands and Seas* p. 2, 2026-11-26) passed a scan check that looked at the feet of the leaves; the draft's 〓 marks showed it. Ask the scan check to look at the outer edge of every leaf as well.
- A blank page with heavy show-through: the Opus draft typed the reversed text of the next page as a page of its own (150 words, *Letters from the West Indies* p0292, 2026-11-30), and the verifier kept it; preflight `folios` listed it by its odd page number and the spot-read set it `[[blank]]`. Look at every leaf the scan check calls blank against its page file. *A Russian Journey* (2026-12-15): the draft typed the show-through of two chapter half-titles on their blank versos as `#` headings, the verifier said `[[blank]]`, and the judge sided with the draft; a book with half-titles: grep the versos for headings after the judge.
- A Kirtas scan can crop a leaf's text block and pad it with white, so the margins look normal (*Across America and Asia*, 2026-12-16: five leaves; the draft marked 〓 on two and guessed the lost letters on three). `tools/text_widths.py` lists leaves narrower than the book's measure; the scan-check prompt now asks for it.
- A page whose line beginnings are hidden in the gutter (*Through Norway with a Knapsack* p. 169, 2026-12-07) passed the scan check, and the draft gave no 〓: it guessed three words (“such” for “all such”, “flies” for “falls”). The tesseract comparison showed it (cut words at the line starts: “gland”, “ish”); read every `tess_compare.py` item that is a word cut at the start of a line as a sign of a damaged leaf.
- A folded page corner (the right ends of the last four lines lost) passed the scan check by a subagent; the draft's 〓 marks showed it (*China and Japan*, p. 105, 2026-11-22). After the draft, `grep -l 〓 draft/*.txt` and look at each page at once: a damaged leaf is taken from another copy while the scan is at hand.
- Tables and multi-line letters inside quotations or footnotes: the markup has neither (a table in `<blockquote>` shows its pipes; lines after a `[[fn]]` become body text). Close the quotation round a table; join a letter in a note into the note line (*Venezuela*, 2026-11-22: preflight `conservation` and `note-tail` caught both).
- A leaf IA stores as an empty jp2 (a few hundred bytes, all black): the Opus draft wrote a note to the user instead of a page (*Japan, the Amoor, and the Pacific* p0155, 2026-12-15; preflight `stray-markup` caught it). `unzip -l` the jp2 zip for files under 5 KB at the scan check: blank versos, or missing pages to take from another copy.
- A leaf fetched from IA's `page/n<N>.jpg` can be one leaf off from our `pNNNN` (*In Bamboo Lands*, 2026-12-16: n385 was p0386); confirm each by its folio before reading it.
- A scan bound with another book (*Bush Life in Australia*, 2026-12-04, with *Western Barbary*): move the other book's page images out of the pages directory before `drive_cache.py pack`, and give the runs `--pages` (leaf numbers, `7-174`, not `p0007`); preflight `leaves` counts only leaves between the first and the last page file.

- A catalogue whose first page prints title lines above its `# Contents` heading: a reading division just before it (a folding map after the index) takes those lines in (*A Woman’s Trek* p0519, 2026-12-22: caught by the rendered look). Type the heading first on that page.

- Printed misprints that are not words (“ol”, “wth”, “Yokohoma”: *Highways and Byeways*, 2026-12-22) can pass draft, verifier, spot-read, and check, all of which copy them faithfully without marking; tell the rendered-look reader and the summary writer to report oddities, and add a recurring form to preflight `MISPRINTS` with a test. A list of words found in no other book would have missed all three (each stands unmarked somewhere else): measured, not built.

- A chapter that prints an epigraph verse between its heading and its summary (*Excursions in Albania* ch. VIII, 2026-12-22): the summary drops out of the contents entry; give the division a `toc_title` (caught by the rendered look).
- Preflight `missing-stop` also lists stops already marked `[[supplied .]]`: check the page file before the scan (*From Egypt to Japan*, 2026-12-22).

- A head-title for the whole narrative above “Chapter I” (*Sea Nile*, “Travels.”): a `front` division of its own at that page (`"n": 2` on the chapter), with the head-title typed as a `#` line (a `[[center]]` line before the only `#` of a page ends the division before), not a centred line after the subtitle (caught by the rendered look; *Hunting Extinct Animals*, 2026-12-27).
- Characters that the markup cannot hold inline (old picture-forms, *In Togo’s Country* p. 94): “[old form]” in the sentence and a picture of the printed lines after the paragraph.

- A scan can be complete and still unusable: *In Togo's Country*'s University of California copy was overexposed, thin strokes lost (“e” as “c”, commas as periods); the Google scan of the same edition was better. Ask the scan check whether the type is safely readable, and compare another copy if not (2026-12-22).

- A preflight `verse-joins` item with equal stanza lengths on both sides is usually a fault, not a note: a stanza ending at the page foot takes no `[[cont]]` (*Recollections of Central America*, 2026-12-22, three poems’ stanzas run together: caught by the rendered look though the check had listed them).
- A heading that ends in a comma, followed by a `[[subtitle]]`, shows “,.” in the contents: give the division a `title` (same book).

- The journey's `period` comes from dates in the narrative, not from the preface's date (*The Real Japan*: preface 1891, journey 1888, caught by the rendered look, 2026-12-24).
- A skipped opening among unnumbered pages (an itinerary) leaves no gap in the page numbers: read across each turn of unnumbered front matter; show-through that matches no page in the scan is the sign (*Three Weeks in Holland*, 2026-12-24).

- A pale Google-style scan can have single openings where the upright strokes are gone (*Across France in a Caravan*, 2026-12-24: four leaves unreadable even in the jp2, no other copy; book `waiting`). Ask the scan check of a pale scan to measure or look at every leaf for lost strokes, not only the pages it samples.
- A part half-title followed by a map or plate bound before Chapter I is not taken for a part (the picture counts as content), so the later parts nest under the first: give each such half-title a `divisions` entry of kind `part` and print the contents tree before the build (*Na Motu*, 2026-12-28: caught by the rendered look).
- A quotation mark that looks mismatched (“Kupanáha!’) may be a nested quotation with its opening ‘ left out: read the whole paragraph before marking which mark is wrong (*Na Motu* v2, 2026-12-28: the first fix was wrong; preflight `quote-balance` showed it).

## Trigger: plates (tipped-in leaves) and a frontispiece

- A small picture between two paragraphs, the text after it starting a new sentence: a draft’s `[[cont]]` there moves the picture after that paragraph (*Gleanings in Buddha-Fields* p. 95, typed `[[cont]]Then` with no space; 2027-01-02). After fixing a rendered-look item, grep that the edit took effect before publishing.
- `frontispiece` moves a picture only from a division left out of the reading editions: one bound inside a chapter stays there. Move its leaf before the title page’s neighbours with `leaf_order` (a list of the leaves in reading order), and look at `01.html` (*Glimpses of East Africa*, 2026-12-30).
- A plate bound between a sentence ending “like this:” and the drawing it introduces: `leaf_order` reads the plate’s leaf earlier (*Camping in Crete* p. 159, 2026-12-24: caught by the rendered look).
- A text page missing next to a plate can hide in the numbering: the scan check counted an unnumbered plate as the missing page (*Orchid Hunter* p. 10, 2026-12-23; preflight `folios` passed it too; found by the rendered look, where the sentence did not run on). Compare each plate with the List of Illustrations' “To face page”, and read the join across every plate.
- Plate leaves cut out of the IA copy (*Motoring in the Balkans*, 2026-12-10: frontispiece and three leaves) can come from a Google scan of the same edition, but its page JPEGs (`/page/nN.jpg`) are bilevel and show photographs blank: take the plate from the item's PDF, which has a colour layer at 300 ppi.
- A torn leaf replaced from another copy gets a letter (`p0101a`, `workflow.md` step 4), not the torn leaf's own id: *Noto* (2026-12-25) kept the ids p0101, p0102, p0135, p0136, so the Drive cache has the torn page as `pNNNN.jpg` and the good one as `repl-pNNNN.jpg`. If an audit samples one of these four, copy the `repl-` file over it before the reading.
- A leaf taken from another scan (`extra_leaves`): look at that one leaf alone before using it. A strip of several leaves sorted wrongly put the title verso in place of the dedication (*From Saranac to the Marquesas*, 2026-11-30); the draft's `[[blank]]` showed it.
- A picture's id is its leaf (`pNNNN-k`): it cannot be moved to the next page file to stand after a verse there; leave it at the page end (*Journal of a Lady’s Travels*, 2026-11-29: preflight caught the missing image).
- A map bound after the list of illustrations falls into that division and is left out of the reading editions: give it to `frontispiece` (it then opens the first chapter) (*Clark*, 2026-11-27: caught by the rendered look). Since 2026-11-29 preflight `omitted-edges` lists such a plate (*Wanderings in a Wild Country*: a reading division “Map” of its own).
- A map or plate bound after the index falls into the index division and is left out of the reading editions: give it a division of its own (`{"kind": "back", "title": "Map", "reading": true}`) (*A Summer Ride through Western Tibet*, 2026-12-16: caught by the rendered look).
- A folding chart bound before the title page falls into the front matter and is left out of the reading editions: list it in `frontispiece` (two halves: the right half first, as each goes to the same place) (*Whittingham*, 2026-11-27: caught by the rendered look).
- Pictures printed on the contents or list-of-illustrations pages go wherever those pages go (left out of the reading editions): say so in `omitted_from_reading` (*Present-Day Japan*, 2026-11-22). Not yet said in *The Burden of the Balkans* (Skenderbeg’s Helmet, p. xii) and *Via Rhodesia* (p. xiii): at their next versions.
- A half-title before a late chapter (a contributed letter) with the chapter's portrait two leaves later: as `front` it takes the portrait out of every edition; make it a reading `part` (the chapter nests under it) with a short `title` (*Polar Gleams*, 2026-12-02: preflight crashed on it, fixed). A section half-title with nothing after it (“Appendices”) is better left out (`front`) than a page with only its heading.
- A plate's numbered key (1. … 2. …) typed as paragraphs after the caption would take the next page's `[[cont]]` and split the text: put the key in the `[[caption]]` line (*Jungle Trails*, 2026-11-30: three plates; with the two-line captions joined by script).
- `ocr_claude.py --pages` takes leaf numbers (`7-355`), not names.
- A plate whose picture is missing (blank in the scan) with only its caption as text: the caption lines on the plate leaf take in the paragraph continued on the next page (`[[cont]]` joins to the last block before it). Move them after that paragraph on the next text page and leave the plate leaf empty (*Winter Wanderings*, 2026-12-06: 18 plates; caught by the rendered look).
- Tissue guards: the draft transcribes what shows through them (the whole title page; the frontispiece as an `[[image:]]` with its caption), so the text appears twice (*Sunny Australia*, 2026-11-23: seen as a length change on p0010). Empty those leaves to `[[page ?]]` and say so in `notes_on_text`; better, leave them out of `--pages` when the scan check names them.
- Captions printed in small capitals: drafts type some as `<sc>…</sc>` in lower case and the rest in upper and lower
  case; grep `[[caption]] <sc>` and make all upper and lower case (12 of 148 in *Via Rhodesia*).

- A picture printed beside or above the `#` heading of a division left out of the reading editions (advertisements,
  title page) belongs after that heading in the page file; before it, it ends the previous chapter (*West Coast of
  Africa*: the royal arms of the advertisements showed at the end of the last chapter).
- A cut at the foot of a page whose last paragraph runs on into a verse on the next page ends up between the sentence and its verse (the compiler places it after the joined paragraph): move the cut above the page’s last paragraph (*Notes in Japan* p0127, 2026-12-18: caught by the rendered look).
- A plate bound in the middle of a sentence that goes on after a verse on the next page (the compiler cannot join prose across the verse) splits the sentence: `leaf_order` reads the page after the plate first (*The Antipodes and Round the World*, p0218, 2026-12-04: caught by the rendered look).
- A plate bound just before the page it faces, where a letter or section begins, ends the division before; `leaf_order` reads it after that page (*A Trip to Mexico*: 3 plates; caught by the rendered look).
- Tissue guards over plates show the plate or the facing text through: leave them out of the draft (they invite ghost text) and waive each in `leaves`.
- A picture printed above a chapter's `#` heading (a head-piece photograph) ends the previous chapter unless it is an ornament: put its `[[image:]]` after the heading (*Trans-Caspia* p0166: caught by the rendered look); and after the `[[subtitle]]` line, or the chapter's title drops out of the contents (*An Artist in the Himalayas*: 8 chapters, caught by reading the compiled contents).
- A `toc_title` written by hand is plain text: its italics are lost.
- A book with a head-piece over every chapter: the draft left out two of 33 and the crop subagents, working from the draft's image lines, did not see it; the spot-read did (*China and Japan*, 2026-12-02). Count the head-pieces against the chapters by script (`grep -B3 '^# '`).
- An “ornament” that is the title itself in decorated letters (*Sea-Girt Yezo*'s title page, 2026-12-17) shows the title twice beside the typed lines: leave it out; a view printed across two pages is one picture (join the halves side by side; a picture cannot move to another leaf's file). Both caught by the rendered look.
- Decorative chapter head-pieces and tail-pieces: drafts mark each as `[[image:]]`; keep them, crop them, list them
  in `book.json` `ornaments` (shown small; Tom, 2026-11-20).
- A picture can split a sentence before a capitalized word ("chief of the | Easterlings", *By Fell and Fjord* p0224):
  preflight `image-splits` looks only for lower case after the picture; read the text before each picture (for the review). *A Tea Planter’s Life in Assam* p. 10 (2026-12-17): “temple of | Buddha” across three pictures, the paragraph after them without `[[cont]]`; caught by the rendered look. Listed by preflight `image-splits-open` since the review after 250 books.
- A frontispiece printed sideways has no caption to show which way: crop it, look at both turns.
- A photograph printed sideways can be described as some other picture by the draft (*Lands of Summer* p0020: “a river with a moored boat” for a road below Etna; caught by the rendered look). Ask the crop subagent to compare each `[[image:]]` description with its upright crop.
- A sideways plate with two pictures, turned upright, puts the picture printed lower on the leaf on the left: the joined caption follows the upright picture left to right. One of eight was typed the other way (*A Circuit of the Globe* p0434, 2026-11-30: caught by the rendered look); ask the crop subagent which picture is on the left and compare. Pictures put together outside `crop_image.py` (two photographs stacked in PIL) were saved above quality 75: run `crop_image.py --shrink` on the images folder after such crops (test `ImageLimits` caught ten).
- A plate number printed apart from the caption (“PLATE IV.” at the top, the caption below): the drafts type it as a `[[right]]`, `[[center]]` or separate `[[caption]]` line, varying plate by plate; a paragraph line on a plate leaf breaks the `[[cont]]` join of the text across it (preflight `joins`) and scrambles `conservation`'s caption order. Put it in the caption line: `[[caption]] Plate IV. …` (*Impressions of America*, 42 plates, by script, 2026-12-10).
- Plates printed sideways: `crop_image.py --rotate 270` when the caption reads bottom to top along the right edge.
- A footnote that is itself music (“Sometimes sung thus” and two bars, its mark inside the music above: *A Girl’s Winter in India* p. 185): make the bars an `[[image:]]` with the note as its `[[caption]]` (mark ¹ kept), not `[[fn]]`, which has no reference in the text.
- A book illustrated by photographs issued separately (*Jephson’s Brittany*: ninety stereographs “contained in box”) lists them like plates: they are not missing from the scan.
- Printed music (*Aloha!*, a line and a full page): a picture (`[[image:]]`, crop with the words under the notes); the description gives the words as printed, and is checked on the scan like text.
- “To face p. N” under a plate: not transcribed (the earlier books never kept it; the prompt says so since 2026-11-21). *Argentine Plains* kept 26, and the paragraph a plate interrupts was joined to that line, right-aligned (caught by the rendered look).
- Pen sketches with hand-lettered titles: the draft put the title in the `[[image:]]` description, not a `[[caption]]`, and the crop left it out, so the title was in no edition (*To the Golden East*, 9 of 32 sketches, 2026-11-29: caught by the rendered look). Ask the crop subagent whether each title is inside the crop, and give every titled picture a `[[caption]]`; preflight `image-titles` lists such pictures (since the review after 140 books).
- Two drawings printed overlapping under one caption (*A Collector’s Rambles* p. 113): two crops (the overlap painted out) showed as a captioned picture with a white notch and an unrelated uncaptioned one. Crop them as one picture, as printed, painting out only the text beside them (caught by the rendered look).
- A plate with two or three pictures and one printed caption: the draft made one `[[image:]]` for all of them and typed a title shared by two captioned pictures as a `[[center]]` line (preflight `conservation`, captions, caught it). One `[[image:]]` per crop; a shared title joins the last caption after a full stop (*The Newest Way Round the World*, 2026-11-29).
- A small figure drawn inside a line of text (a zigzag in “by a sharp ⁄ the engine”, *Along the Andes* p. 63): the markup has no inline picture, and the draft's `[[image:]]` mid-sentence shows as markup (preflight `stray-markup`). Split the paragraph there and start the rest as a new paragraph without `[[cont]]` (a `[[cont]]` paragraph is joined across the picture, which then goes after the whole paragraph, so the text reads “like this The poles …”: *Vignettes from Finland* p. 88, 2026-12-17, caught by the rendered look); say so in `notes_on_text`; check that the paragraph after a picture that ends a sentence with “thus:—” keeps its `[[cont]]` (caught by the rendered look).
- Leaves IA hides that are second shots of text pages (*Notes on Colombia* p0218–p0219, pp. 198–199 again) are drafted when `--pages` spans them: delete their page files (preflight `folios` shows the repeat) or leave them out of `--pages`.
- Tissue guards shot as extra leaves: IA usually hides them; copy `hidden_leaves` from `leaves.json` into `book.json` `source` before preflight instead of waiving each leaf (*Along the Andes*: 50).
- Set `frontispiece` in book.json, with or without a caption (preflight follows moved images since 2026-11-19).
- A plate with a label or sub-captions on separate lines: one `[[caption]]`, parts separated by full stops; several
  `[[caption]]` lines fail preflight `conservation` (it compares caption lines; the compiler joins them) [*Corona and Coronet*, 2026-11-19].
- A folding map shot in two halves: crop each half; try joining them only if the shots overlap (they did not in
  *Corona and Coronet*: a strip at the fold was missing, said in `notes_on_text`).

- A cut at the top of a page with the paragraph from the page before running on under it: the verifier types `[[image]]`, caption, then `[[cont]]` text, which the compiler drops (“[[cont]] not at the top of a page”; *Camps in the Caribbees*: ten pages). Move the picture after the continued paragraph, which is where the editions would put it.

- A plate caption printed as a title and a descriptive sentence is one `[[caption]]` line: the drafts type two, the compiler joins them, and preflight `conservation` (captions compared line by line) fails (*A British Officer in the Balkans*, 2026-11-23: 26 plates).
- A plan's key printed on a leaf bound inside a paragraph (*Meeting the Sun*, 2026-11-30: two plans) splits that paragraph and the next page join: move the key's text into the page file after the end of the interrupted paragraph (`leaf_order` only moves the fault to the next join). Caught by the rendered look.
- Leaves scanned all black (blank pages masked by the scanner, Digital Library of India): the Opus draft writes a note to the reader instead of `[[blank]]`; review.py lists them as length outliers; set them `[[blank]]` after the scan check confirms they fall where blanks belong (*A Residence at Nagasaki*, 2026-11-23); by script where the leaf's mean brightness is 0 (*Meeting the Sun*, 67 leaves, 2026-11-30).

- Tinted or lithographed plates carry the publisher’s and printer’s lines in small type under the picture: the drafts type them as `[[caption]]` lines beside the title, in varying order (*The Cruise of the R.Y.S. Eva*, 2026-12-22): leave them out and write each plate page as one picture and one caption, and say so in `notes_on_text`.
- Plate blanks left out of the model runs need a page file (`[[page ?]]`, `[[blank]]`), or preflight `leaves` fails.

## Trigger: eighteenth-century printing

- Quotations with “ repeated at every line start: models keep the repeats, which then stand mid-sentence once lines
  are joined; `tools/running_quotes.py` after the judge, its list looked at (*Embassy*, 2026-11-20). A listed mark
  just after `[[cont]]` at a page top, inside a quotation still open, is a repeat: *Journal of a Residence* v1 kept two
  as "real opening marks" (fixed in v2, review 2026-11-20). In a book without the convention the list is of real marks
  (*South by West*'s six, checked on the scan at the review).
- Drafts set a page-top continuation of a running-quoted passage as `<blockquote>` (21 pages of *Embassy*); the book
  sets no quotation off, so the compiler found "[[cont]] with nothing to continue". Running marks also stand at the
  start of each row of a quoted table; `running_quotes.py` does not look in tables (*Embassy*, 2026-11-20).
- A leaf taken from another scan (`/page/nN.jpg`): open it at full size before using it. *Western Wanderings* took the plate's blank verso (n141 for n140, from a misread contact sheet), drafted and cached it; the crop subagent found it.
- Scans of old multi-volume sets: the scan check found a missing first page of text and a missing frontispiece
  (UC copy) that IA's own page numbers did not show; another library's scan supplied them page by page.

## Trigger: a carelessly printed book
- A figure “1” printed for the pronoun “I” (wrong sort) is typed faithfully by every stage and listed by no check (*A Nile Journal*, three times, 2026-12-14: found by the rendered look). In the spot-read, look at every “ 1 ” between words.
- A syllable printed twice across a line-end hyphen (“abso-|solutely”, *Voyage to Japan* p0082, 2026-12-14) is joined by every stage into a non-word that no list caught; the rendered look's reader saw it. A candidate for preflight (a word of the form X+Y where Y is a common word starting with the end of X).
- Words run together by tight setting (“atstated”, “andjudicial”, “fall,and”) are copied by every stage and missed by the spot-read; the rendered look found them (*Travels and Experiences in Canada*, 2026-12-11). Grep the page files for `[a-z][,;][a-z]` and for common words joined (`\b(and|at|the|of|to)[a-z]{4,}\b` not in the collection) before the build.
- A spot-reader given `rare-forms` in such a book marks every misspelling (*A Hoosier in Honduras*, 2026-12-09: 75 marks, 41 of them spellings that could be the author's: stiring, intelect, marraige, govenor twice, burrying twice). Tell it the rule of `style.md` (turned, wrong or dropped letters, doubled words: marked; consonant doubling, ie/ei and other spellings: as printed), and read its list before it stands.
- *Round the World in 1870* (2026-11-29, about 30 printed misprints): two spot-readers at once, one on `tess_compare.py`'s list and one on everything else, each told to edit only its own items, finished in ten minutes; they overlapped on two pages and differed once (p0416), so grep for a doubled `[[corr` and crop any page both touched.
- A copy whose owner inked in the errata: the corrections pass typed the ink, not the print (*Round the World*, p0308, p0337, 2026-11-28; the spot-read undid it). Name the inked pages in the scan check and give them to the spot-read; the errata go in as `[[corr]]`.
  Applying the errata showed 23 more places where draft, corrections pass and judge had typed the owner's ink (“Dual” for printed “Duel”, “in olden” for “iden”, “pots” for “peats”): in an inked copy, apply the errata early, with each entry's printed word checked on a crop, and treat every errata word already “right” in the file as a misreading.

- *Scouting for Stanley* (1890): 14 printed misprints, 11 of them transposed or dropped letters (“themsleves”, “argeed”, “vegtables”) that neither `misprints` nor `rare-forms` lists; the spot-read's tesseract comparison of every page found them. When preflight lists two or more misprints, ask the spot-read for a full-page tesseract comparison (and a check for such words is a candidate for the next review).
- The tesseract comparison is `tools/tess_compare.py` since the review after ninety-five books (it lists; the spot-read settles on crops).
- An italic word hyphenated across a page break (`<i>Bagh-</i>` | `<i>dad,</i>`) is not joined: put the hyphen outside the closing tag.

- A misprint split by a line-end hyphen (“disre-|pect”) is silently corrected by the draft, the verifier and the judge alike (*Surface Japan* p. 29); only the spot-read's tesseract comparison found it. “Tranquilty” on the same page was listed by no check (no “tranquility” in the collection to compare with).

- A book set with many turned n (“geueral”, “minntes”, “uot”: *Japan in Yezo*, about 20): a turned n shows the u's spur at the top right; a worn n does not. Look at doubtful ones on the full-resolution leaf (`prep_pages.py --full`).

- Misspellings in such a book (Tom, 2026-12-09, *A Hoosier in Honduras* v2): list the book's words found in no other published book (the collection as a dictionary, plus a grep for common misspellings), pair each with its usual form, count both in the book; a misspelling the book uses consistently (twice or more, the usual form never or rarely: “occured” 19×) is the author's and stays, every other one is `[[corr]]` once its print is confirmed on a crop. 214 occurrences, all as printed; about 20 were plain turned or wrong letters (“tnree”, “ccffins”) that v1's spot-read had missed.

## Trigger: broken type
- Letters that failed to print are a printer's error (`An [[corr ly|early]] start`); a letter hidden by a reader's ink blot is `[[supplied]]`, settled where possible by another copy's OCR text (no image download needed: `<id>_djvu.txt`) (*A Family Tour*, 2026-12-04).
- A ligature dropped out of the type (“twenty-|ve” for “twenty-five”, *Whittingham* p0143): every stage typed the fragment; only the rendered look saw it. grep `-ve\b`, ` ve `, `-nd\b` for fragments of fi, fl, ff.
- A printer who scattered stray accents over English words (“globé”, “thé”, *From Europe to Paraguay*, 1877: 56): the drafts copy some and drop most; tesseract misses them. A page-by-page pass for marks over x-height letters (connected components, then the JP2 at 5–8x) found half of them; a second copy of the edition settles whether a mark is printed or a speck.

- A torn lower corner (eight line ends lost, *A Collector’s Rambles* p. 202, 2026-12-02) passed a scan check told to look at every leaf's edges, and the draft typed the words whole with no 〓; `tess_compare.py`'s word items bunched on that one page showed it to the spot-read. A page with several word items is looked at whole; the letters came from another IA scan's `/page/nN.jpg`.
- A damaged corner or edge (*Around the World through Japan* p. 95): draft, verifier, judge and a spot-read all filled the lost words with plausible ones (“away” for *free*, “little” for *shade*); only the two letters typed 〓 showed it. Read such lines from another scan or edition of the same setting (IA OCR text is enough to find the page); otherwise `[[supplied]]`/`[[gap]]`.
- A comma whose tail did not print looks like a full stop; both readers and the judge took "refreshing. and" as printed
  (*Journal of a Residence* p0271); a full stop before a lower-case word is worth a crop (grep `[a-z]\. [a-z]`).
- A letter dropped out of the type leaves a gap at the line start (*Short Leave* p0214 " anguage"): mark it `[[corr]]`
  even inside a quotation of broken English; the gap is the evidence.
- A worn or broken letter (an *n* whose stroke has gone, so it looks like *r*) is read by judges as the letter it looks like (*Asia Minor* p0119 "rame"). Look for the same break elsewhere on the page before calling it a misprint; a broken letter is transcribed as the letter set, not marked `[[corr]]`.

- An opening quotation mark left out in print (a reply set as “guns, They’re dreaming, Sir,”): preflight `quote-balance` lists it; look on the scan and mark `[[corr They’re|“They’re]]` (*Letters from China & Japan*, 2 places).

- Faint print (hairlines lost on many rectos, *Seas and Lands*, 2026-12-22): spot-readers mark misprints where a letter is only broken. Have every new `[[corr]]` checked on a full-resolution leaf by a second reader (37 of 37 stood); a full stop before a lower-case word in such a book is usually a comma whose tail did not print.

- Worn stereotype plates (*From Egypt to Japan*, 19th printing, 2026-12-22): a full stop with no trace on the page is text lost in the print, not a printer's error: `[[supplied .]]`, not `[[corr]]` (49 such; a spot-reader first marked them `[[corr]]`, which would have listed them all as misprints). The models silently supply many; a broken letter still recognizable is transcribed as set.

## Trigger: accented names and foreign words (many diacritics)
- The judge sided with the verifier's small capitals at seven chapter openings printed as a drop capital and full capitals (*Motoring in the Balkans*, 2026-12-10); preflight `openings` listed them and the spot-read settled them. It also took ž for a printed ź and č for ć (Croatian names): every diacritic group on crops.
- Grave and acute read as circumflex: in *A Journey to Guatemala* (2026-12-08) the Opus draft typed “â Kempis”, “rêveille”, “Bogotâ” where the 1839 print has à, é, à; the Sonnet pass had them right and the judge sided with the draft all three times; the same day “Khayyâm” for Khayyám in *Adventures beyond the Zambesi*. Every judge spot on an accent is read on a full-size crop (`prep_pages.py --full`), not the 1800 px page.
- A mark over a consonant or vowel is read by its shape on a crop, not by habit: in *Camping among Cannibals* (2026-12-05) the draft and the judge typed “Sağapolu” (breve) where the scan has a flat macron (ḡ, 17 times), and “faă” where it has a diaeresis; the session's own brief to the spot-reader (“the printing uses breves”) had passed the error on. Do not tell a checker what to expect.

- Preflight `accents` lists every word spelled with different accents (or with and without); send the groups to an Opus
  subagent with crops (one leaf of each rarer form): in *Land of the North Wind* 23 groups, 35 pages wrong. A wide circumflex printed over two
  letters ("oû") was read as an acute, grave or breve on one of them; the Sonnet pass and the judge did not settle it.
- Not only foreign words: a speck or blot over a letter of an ordinary word was taken for an accent in four published
  books (“potatoës”, “Dŭrbar”, “gaïshas”); the `accents` list shows them beside the plain form. Read it for every book.

- A printer may set an unusual accented letter throughout (o with a ring, o̊, for ö in Swedish names: *A Summer Tour in Finland*, about 60 places): drafts and judges type ö, ô or õ by turns. Crop every member of the `accents` groups enlarged; type the letter as printed (combining U+030A) and say so in `notes_on_text`.
- Early printers’ italic ô has a slanted circumflex that the models read as an acute (“Hóte” for “Hôte”, *A Ride in France*, 2026-12-25, eleven places, found only by the rendered look). Enlarge one before accepting an acute on “Hôtel”.

## Trigger: drop capitals at chapter openings
- A chapter opening whose first word has two letters (“As”, “To”, “No”) is typed plain by every stage where the print sets a capital and a small capital (A<sc>s</sc>): *Travels of a Naturalist*, 2 of 22 (2026-12-07); preflight `openings` lists such openings since then.
- The drafts and the corrections pass type the capitals after a drop initial half as full capitals and half as small capitals, page by page (*A New Ride to Khiva*, 2026-11-29: 16 of 31 openings in small capitals, the print full capitals throughout): look at one opening on the scan and make them all alike by script after the judge.

- Pictorial initials: the draft marked 6 of 11 as `[[image:]]` and typed the rest as plain capitals (*A Girl in the Karpathians*, 2026-11-27); the crop subagent found the others by looking at every chapter opening. Ask it to every time.
- Pictures with the text wrapped round them: a rectangle takes in the wrapped lines; the crop subagent painted them out in paper grey before cropping (23 of 37 in *A Girl in the Karpathians*) and said where a few strokes were lost. Look at each such crop.

- Drafts type the capitals after a drop capital as small capitals (`T<sc>he</sc>`) on some chapters and as capitals
  on others; in both books so far the print had full capitals. Look at two openings on the scan and make all agree.

## Trigger: a printed contents with chapter summaries
- Preflight `contents` lists a printed summary with no matching `[[subtitle]]`: read each such item against the chapter opening, not as noise. *Highways and Homes of Japan* (2026-12-11): the draft had lost half of Ch. V’s synopsis (and left it without `[[subtitle]]`); the list showed it, the spot-read found it.
- A contents set in columns (numeral, title, leaders, page) was drafted with each numeral as a centred line of its own (*The Japs at Home*: 22 of the re-transcription check’s 23 errors). Look at the contents page file against the scan in the spot-read: one paragraph per printed entry.
- A chapter with two `[[subtitle]]` lines (a short place title and the summary): the contents entry takes the first; set the division's `toc_title` to the summary the printed contents gives (*Wanderings in a Wild Country*, ch. IV, 2026-11-29: caught by the rendered look; again in six chapters of *A Naturalist in the Guianas*, 2026-12-26: now preflight `two-subtitles`, observe; where the printed line is a chapter title, give title and summary).

- A chapter summary printed after an epigraph (heading, verse, then summary) is not taken as the chapter's `[[subtitle]]` by the compiler: give that chapter a `toc_title` from the printed contents (*Peters*, Chapter I, 2026-11-28).
- Headnotes set in small capitals: drafts type proper names inside `<sc>` in lower case (“british sportsmen”, “mr. burrows”), which the editions' contents then show in lower case; two spot-reads passed them. Compare the capitals of each headnote with the printed contents (*A Summer in Norway*, 2026-11-25: five names, found by the rendered look).
- `[[corr]]` inside a `[[subtitle]]` line is not rendered: the editions showed the markup (*A Land of Mosques*, “Amiranté”, preflight `stray-markup`). Leave a heading as printed, or fix the compiler with a test.
- Drafts type such contents page by page differently (again in *Japan As We Saw It* and *Around the World through Japan*, three layouts in eight pages; the prompt asks for one layout since the review after fifty books: check that it holds): `##` headings and `[[subtitle]]`s on some pages, tables on
  others; and `[[cont]]` lands mid-page after a heading. Make it plain lines as printed (`[[center]]` number and
  title, the topics as a paragraph ending in `<pref>`), drop "PAGE" heads and dot leaders [*South by West*, 2026-11-19].
- A page that starts flush left after a closed sentence is still a continuation (`joins` lists it): look at the indent.

- A head-piece printed above such a half-title goes after the half-title's `#` line, just above the chapter's: before it, it falls into the omitted division and the chapter opens without it (*A Summer in Prairie-Land*: caught by the rendered look).
- A half-title printed above Chapter I on the same leaf: two `#` divisions at one `at`; `n` counts from 1, so the chapter is `"n": 2`. Without it the chapter's `toc_title` went to the half-title, which became a part with every chapter under it (*From West Africa to Palestine*, caught by the rendered look).

- Chapters opened by a divisional leaf (number, title, summary) and then a page repeating number and title above an epigraph: the divisional leaf is the heading, the repeat is left out as a head-title (*A Sportswoman in India*, 2026-11-27); a drafted summary can come out as body text on one leaf (p0247): list the `[[subtitle]]` lines per leaf.
- Sections numbered by a roman numeral set into their first lines, titled only in the contents (*This Goodly Frame the Earth*, 2026-11-27): the draft typed the numerals four ways (`## I.`, `[[side: I.]]`, run-in “I.”, `[[center]]`); make them one form by script and check that each chapter's run has no gap. The printed section titles become `toc_entries` (`"editor": false`); where a chapter numeral “I.” stands just above section “I.”, point the entry at the first words of the paragraph, or it lands on the chapter heading.

- Chapters with no title but a long printed summary (*Around the World via Siberia*, 2026-12-03): `toc.subtitles: all` makes entries of 5–8 lines at 1280 px for the longest
  (the rendered look called the contents too long); kept as printed in v1. A later version may give short `toc_title`s of the editor's (places), said in `notes_on_text`.

- A book whose chapters print only long summaries may still have short chapter titles in its printed contents (*Two Years in Three Continents*, 2026-12-03: a log planned editor's titles before anyone read the contents page): give each chapter that title as `toc_title` (“Chapter N. Title”), by script from the contents table.

- A printed contents numbered with bare roman numerals (“IX. …”) is listed whole by preflight `contents` (it strips “Chapter IX”, not “IX.”): an observe item to read past (*Kennedy at the Cape*, 2026-12-22); a candidate for the check at the next review.
- Chapters that each have a leaf of their own with number, title, and summary, repeated over the first text page: start the chapter at that leaf and take out the repeated heading (*Japan To-Day*); a bare half-title with no summary is a `front` division instead (*The Model Settlement*).

## Trigger: no printed contents, chapters without titles

- Numbered sections without titles made pages by `toc_entries`: anchor each entry on the numeral heading (`"starts": "IV"`), not on the first words of the text, or each numeral is left at the end of the page before (*Sunny Australia*, 2026-11-23: caught by the rendered look).

- Contents entries of the editor's: places and dates per chapter, proposed by a Sonnet subagent reading the draft text
  (no scans), checked at each chapter opening, said in `notes_on_text` (*Autumn Tour in Western Persia*, 2026-11-20).

## Trigger: quotations set in the text type
- A list of short lines (a menu, a list of flats) typed inside `<blockquote>` as one paragraph a line renders with the first line flush and the rest indented: type it as `<verse>` (*A Year on the Irrawaddy*, 2026-11-28: caught by the rendered look). The same for such a list typed as plain paragraphs (an appendix's own contents, names printed in two columns): the editions justify and indent them (*Our Home in Cyprus*, 2026-11-29: caught by the rendered look; a candidate for a preflight list at the review).
- Speeches or letters printed full width in italic are italic paragraphs, not `<blockquote>`: the drafts wrap some pages' parts and not others (*Our Journey to Japan*, 2026-11-23: caught by the rendered look). Check the indent on the scan before keeping a blockquote.

- The spot-read itself can make the mistake: it wrapped a Spanish newspaper extract in body type at full width in `<blockquote>`, while reporting that it was printed full width (*Along the Andes*, 2026-11-29). Read its edits that add or remove a blockquote against the scan.
- Letters, reports and newspaper extracts printed in the text type with a little space round them: drafts make some of
  them `<blockquote>` and not others, and a `[[cont]]` at the top of the next page then has nothing to continue (compile
  warning). Look at the scan: same type and measure → plain paragraphs throughout (*Via Rhodesia*, 2026-11-20).

- Quotations in smaller type mixed with dialogue in the text type (yarns told in a smoking room, *Brown Men and Women* ch. II): drafts
  set about a fifth of them as `<blockquote>`. Line pitch tells the sizes apart where the eye cannot on a thumbnail: tesseract
  hOCR of every page (`OMP_THREAD_LIMIT=1`, 6 at a time: 300 pages in ~10 min), the y-step between lines (here 37 px text,
  30 px quotations, 24 px notes at 1800 px), each paragraph matched to its lines by word trigrams. Look at the pages it flags
  on the scan: a whole section set small for space (Reeves ch. X) is the author's text, not a quotation.

- A whole page of a smaller-type quotation (no line of body type on it) is typed as body text by draft and verifier alike: preflight's compile warning “[[cont]] with nothing to continue” on the next page is the sign; `tess_compare.py` lists such pages by line pitch (*Round about Armenia* 3 pages, *From Japan to Jerusalem* 2, 2026-11-26). It misses type only slightly smaller (*Islam Lands*: 42 px against 45, 34 lines a page against 32; five pages found by the spot-read measuring by hand): a candidate for a lines-per-page test at the next review.
- Plate numbers printed under photographs (roman numerals): drafts type them as folios, caption prefixes or lines of their own, inconsistently; strip them by script after the judge (*Yankee on the Yangtze*: 82 plate pages).
- A leaf of text bound inside a paragraph (an unnumbered insert, the Sacred Edict in *Yankee on the Yangtze*): the next page's `[[cont]]` joins the insert's last line. Move the insert's text after the end of the interrupted paragraph and say so in the log (caught by the rendered look).
- `move_pictures.py` moves a picture only where the text after it has `[[cont]]`: when the corrections pass put a cut mid-sentence without one, the paragraph stays split (*West India Pickles* p0056, p0151: one found by preflight `image-splits`, one only by the rendered look, the continuation beginning “they came”). After the tool, read the line after every caption that starts in lower case.
- Pictures set into the text column (halftones, wood engravings, sketches): the Sonnet pass moves them to the exact line with `[[cont]]` after the caption, mid-sentence, and the judge agrees (*Vacation Days* 34, *Sunny Lands and Seas* 13, *Norway Nights* 4, *The Land of the Muskeg* 24); drafts sometimes leave them mid-paragraph too (*Muskeg* 7). Run `tools/move_pictures.py $W/pages` after `pages/` is made: it joins the halves and puts each picture after its paragraph (on *Muskeg* it gave the draft's pages exactly). Preflight `image-splits` misses a continuation that opens with a quotation mark (‘string,’ — *Muskeg* p0102, found by the rendered look; the tool handles it): a candidate for the check at the next review.

- A catalogue whose own index has a `#` heading: that heading opens a new division which is read unless `divisions` gives it kind `advertisements` too (*Among the Malagasy*, 2026-12-30: the index showed as the book’s last chapter, preflight passed, the rendered look caught it).

## Trigger: footnotes
- A picture printed inside a footnote cannot go in the note: put it after the paragraph and say so in `notes_on_text` (*The Land of the Morning*, a diagram of scales, 2026-12-27).
- `[[cont]]` after centred lines inside a blockquote shows as markup (preflight `stray-markup`): drop it; the text then starts a new paragraph (same book).
- Two lines of verse quoted in a footnote go in the note’s one line: typed with `[[fn para]]` they become two paragraphs (*Life in Tuscany*, 2026-12-24).
- Endnote numbers in the text (`<sup>N</sup>`): list them by script for a gap or a repeat. In *From Saranac to the Marquesas* (2026-11-30) the gap was a misread (37 typed 87), and one repeat was printed (88 twice): settle each on the scan.

- A chapter that ends on a page where the next one begins (two-column books, *Japan in Yezo*: 7 pages): its notes, typed at the page end, fall into the next chapter and nothing pairs. Put such a `[[fn]]` line just before the next chapter's `#` heading on that page (the compiler accepts it there).
- A table inside a footnote (a ship's log) ends the page as a body block, so the next page's `[[cont]]` has nothing to
  continue: set the table as one line of the note, entries separated by semicolons, and say so (*W.S.W.*, 2026-11-20).

- A note continued over the page arrives as a note with a new mark and no reference: make it `[[fn cont]]`.
- A long note that fills the foot of the next pages in small type (no rule above it) was set as `<blockquote>` by the verifier and kept by the judge (*A Journey from Merut* p0233, 2026-11-29; the draft had `[[fn cont]]`): a judge spot that turns `[[fn cont]]` into a blockquote is looked at on the scan.
- A signature under a note goes inside the note.
- A summary of 80 characters or less goes into the chapter's title (pager, breadcrumb, page title) while longer ones stay
  in `toc_title`, so titles differ in length; with `"toc": {"subtitles": "all"}` the compiler keeps every title short (since 2026-11-21).
- A sub-note referenced inside a footnote (“(a)” in the note, “(a) Dr. Holland’s MS. Journal” under it: *A Visit to Iceland*, three): the compiler links only marks in the text. Type the reference as `<sup>(a)</sup>` inside the note and the sub-note as `[[fn para]] <sup>(a)</sup> …` of the same note.
- Two marks in the text for one printed note: the second is `[[fnref * again]]` (the compiler warns "has no note" otherwise).


## Trigger: appendices, documents, quoted articles
- Lettered notes or appendices under one `#` heading: the draft typed two of eleven as `#` (*The Southern World*, Notes F and G, 2026-12-03), which made them divisions of their own and hid the notes after them from the contents; preflight passed, the rendered look caught it. `grep '^# ' ` the back matter and compare with the printed contents; give each its `toc_entries` line.
- A table running over several pages with its column heads printed again at each page top: drop the repeated head row and start the next page's rows with `[[cont]]`, or the editions show one table per page with different widths (*Notes on Colombia*, departments, caught by the rendered look).

- A printed bracket joining several table rows to one remark comes out as a lone “}” in each cell (*Journal of a Voyage to Peru*, 2026-12-27, caught by the rendered look): leave the braces out and say so in `notes_on_text`.
- Each appendix as `## I. Title` in one Appendix division: `[[subtitle]]` after `##` renders as a plain paragraph.
- Drafts type running heads ("APPENDIX.") as `#` headings on every page: list all `#` lines and delete them.
- Tell the spot-reader to keep turned “ ditto marks as printed and waive `spacing` for those pages: it changed them to „ to quiet the check (*A Trip to Alaska*, 2026-12-26).
- Ditto marks in tables: type them as printed (low „ or turned “) in their own cell or place; preflight `spacing` reads a
  “ ditto as a quotation mark (waive the page, after looking), „ passes (*Journal of a Residence*, 2026-11-20).
- Spot-read every table and verse page against the scan: an Opus subagent given the page files and images, reporting
  differences only, did 38 pages in ten minutes and found a printer's error and a wrong join the pipeline had passed.
- Wide tables with blank cells (no dash) among dashed ones: drafts shift whole columns up or down a row (*Embassy* p2658,
  21 columns). Sum each column against the printed total by script, and read the blanks and dashes on a rotated crop.
- Tables printed sideways (*Through Fanteeland*, 11 pages of route tables, 2026-11-29): make upright copies of those leaves in the scratchpad and give them to the draft, the corrections pass (`--images` that folder, `--pages` those leaves) and the judge (a folder of links to all leaves with the upright ones in their place); the drafts were then clean. Ditto marks came out as ” and ,, — set them as „ (preflight `spacing` lists the ” forms).
- Inscriptions in capitals without word spaces (Greek, *Across Persia*, 2026-11-27) overflow a 390 px screen: type them as `<verse>` (one printed line a line) and give the book `css_extra` `.book .verse .line { overflow-wrap: anywhere; }`; the rendered look measures `scrollWidth`.

- A glossary of pronunciations in dictionary marks (macron, breve, circumflex, primes; *A Flight for Life*, 35 pages): the draft and the corrections pass differed on breve against macron in 20 spots, and the judge took the macron by habit. An Opus subagent reading every mark on 3x crops of the full-resolution leaves changed about 120 marks in all directions (and 61 stress marks typed as ' or ’). Give such pages that pass every time; the 1800 px leaves are not enough.
- A publisher’s catalogue after a folding map or plate: the lines above the catalogue’s `#` heading (address, date) are set under the map on a reading page; put the `#` above them (*Yedo and Peking*, 2026-12-23, found by the rendered look).

## Trigger: quotations in another language

- Greek with a letter the printer dropped (“σεναγμοις” for στεναγμοις) is restored silently by the draft and passed by the spot-read and the judge: only the re-transcription check saw it (*Monson*, 2027-01-01). Give the spot-reader each Greek word letter by letter on full-size crops.

- Greek type of the period has no separate italic: the drafts put 8 of about 410 Greek words in `<i>` (*Greek Vignettes*, 2026-12-21; the re-transcription check found two). In a book with Greek script, unwrap `<i>` round Greek-only spans by script after the judge, and give every Greek word to an Opus subagent on full-resolution crops (accents, breathings; it found 21 faults and 7 printer’s errors there).

- Upright figures inside an italic quotation (a year in a Spanish inscription, *The Man Who Likes Mexico* p. 252, 2026-12-07) were typed inside the italics by every stage, the kind of error the first weekly audit found 18 times: the re-transcription check caught it. Look at the figures of every italic passage on the spot-read.

- Drafts close up the printed space after an elided Italian article ("l’ affare" → "l’affare") in some places and keep it
  in others (*Journey through the Caucasus*, 3 of about 20): a spot-read on the scan finds them; make them all as printed.

## Trigger: verse and quotations over page breaks

- A book that never indents a page’s first line (the draft cannot see the break): the draft marks new paragraphs `[[cont]]` (*In Argolis*, 13, the worst between speeches, 2026-12-30: found by the rendered look). In the spot-read, check each `[[cont]]` against the previous page’s last line: short means a new paragraph.
- A spot-reader told to look at `after-block` items may add `[[cont]]` before every flush paragraph after verse, new sentences with a capital included (*A Nile Journal*, three of five, 2026-12-09): `[[cont]]` only where the sentence runs on; the editions set a paragraph after a block flush anyway.

- A stanza that ends at a page foot: drafts put `[[cont]]` on the next page's first stanza, so the editions run two stanzas together (*Twelve Years in Canterbury*): preflight `verse-joins` lists each such join with the stanza lengths; look at every item on the scan.
- `[[cont]]` goes on the first line inside the second block, not before `<blockquote>`.
- A sentence that runs on after verse in the middle of a page (next line set flush): no draft marks it `[[cont]]` (*Travels in the Sandwich and Society Islands*, 2026-12-06: 8 such lines, all found by the spot-read). Give the spot-read every verse page and ask for the indent of the line after each block.
- Again in *Our Journey Around the World* (2026-12-06): 10 run-ons after verse, none marked by draft, corrections or judge. A candidate for preflight: list every paragraph after `</verse>` mid-page that starts in lower case or with a conjunction, for a look on the scan.
- A sentence that resumes after a set-off block at a page top must not get `[[cont]]`: it would be joined to
  the paragraph before the block [p2e].
- A table (or any block on its own leaves) that falls inside a sentence: the next page’s `[[cont]]` joins the last block before it, not the sentence (*Japan To-Day* pp. 23–26, 2026-12-25, caught by the rendered look). Move the blocks in the page files to after the continuing paragraph and say so in `notes_on_text`.

## Trigger: index or in-book page references

- Drafts already tag some numbers: a blanket regex double-wraps them. Do not tag years.
- Set `[[page N]]` to the true number where the folio is misprinted, and say so in the log.

## Trigger: a book about Japan (the JATSI books)

- A scan check by a subagent said chapter openings were “a drop capital and a word in small capitals”; measured on crops they were full capitals (*Japan & the Japanese*, 2026-12-21). An `openings` decision is made on the spot-read’s crops, not on the scan check’s description. The same book’s “(continued)” chapter titles were typed in `<sc>` on four pages (the check found one): grep `[[subtitle]] .*<sc>` after the judge.

- First one (*Rambles through Japan*, 1892, 2026-11-20): Kioto, Ozaka, Ko-ya-san, jinrikisha, *saké* all kept as
  printed; the only judge spot on such a word (*saké* vs *sakè*) the verifier had right on the crop; audit 30/30, 0
  candidates. Keep cropping every judge spot and audit candidate on a romanized word; Japanese script: none in it
  (`workflow.md` §"Not yet solved").
- Second (*On Short Leave to Japan*, 1894): no romanized word reached the judge; the judge's only wrong call was a
  closing quote the verifier added (p0046). A plate the List of Illustrations places in the text may be bound as the
  frontispiece in every copy: check a second scan before moving it.
- Third (*Cruise in the Mississippi*, 1860): a leaf cut at the edge in the chosen scan is replaced by the other scan's leaf as
  `pNNNNa` (`source.extra_leaves`); preflight `leaves` then counts the cut leaf as done, so no waiver. Dense small type on a
  large page: `--halves` on the draft; Sonnet changed only 3 words in 75 pages and the audit was 30/30.
- A book of letters with a photograph bound before each letter (*Summer Greetings from Japan*): the plate would end the previous
  letter; move the letter's `#` heading onto the plate leaf and say so in `notes_on_text`. Compare the `#` lines of draft and
  judge (`grep -c '^#'`) after the judge: the verifier dropped two letter headings.
- A book that prints two marks for the long vowel (ō and a tilde-like õ, even in the same word): the draft made most õ into ō (*Land of the Tatami*: 8, and the audit found a ninth). Send the `accents` groups and every õ/ō word to a subagent with enlarged crops.
- A long quotation in small type that fills whole pages: drafts set the full pages as body text and the part pages as `<blockquote>` (*Gentle Japs*: 4 pages; the compiler warned “[[cont]] with nothing to continue”). Look at each such warning on the scan.
- Preflight `misprints` lists “iu”: in a Japanese phrase it is a real word (*Gentle Japs* p. 117).
- Romanized compounds hyphenated in print (“Ara-mi-tama”) are closed up by every stage where the hyphen falls at a line end, and preflight `closed-compounds` lists only words in lower case (*Behind the Screens*, the re-transcription check, 2026-12-10): in the spot-read, look on the scan at every line-end join of a capitalized romanized word the book hyphenates elsewhere.
- Marginal decorations on every page (a bamboo frame and figure sketches “after Hokusai”, *Surface Japan*): the draft marks each as `[[image:]]` (158 in 157 pages), inconsistently; remove them after the judge with a script that keeps the plates by leaf, and say so in `notes_on_text` (Tom asked whether to show them: `preferences.md`).
- The year of the journey is often not printed: work it out from weekdays given with dates and from what the
  traveller could use (railways), and say in the summary that it is inferred.

- Official documents in smaller type running over page breaks (letters, treaty articles) were typed as body text on one page and `<blockquote>` on the next, so the compiler's `[[cont]]` had nothing to continue (*The Japan Expedition*, 2026-12-19: six places): the spot-read sets every page of each document alike, by its type size.

## Trigger: Chinese or Japanese script in the text

- Chinese printed right to left (proverbs at chapter heads, *A Yankee on the Yangtze*, 2026-11-22): stored in reading order. The draft reversed most, the verifier "corrected" some back, and the judge sided both ways: 6 of 24 were left in printed order. Have the spot-read check every line's characters and direction on enlarged crops (it also found 天 typed 大, and a printed 宗 for 崇 to mark `[[corr]]`); say the rule in `notes_on_text`.
- The renderers tag Han and kana runs with `lang` (zh, or ja with kana); the site and EPUB show them with the readers' system fonts (checked in Chromium, 2026-11-22).

## Trigger: Google scan (`…goog` identifiers)
- A handwritten owner's inscription (a couplet on the half-title versos of both volumes of *East by West*, 2026-11-28) was typed by the draft as printed verse and passed the corrections pass; the scan check had called it an inscription. Look at any text on a front-matter verso at full size: handwriting is left out (`[[blank]]`) and named in the log.

- Bitonal: halftones and many engravings come out blank. Good for supplying a missing leaf's text, not its picture
  (*Rambles* p. 114, 2026-11-20). Its page images are small (767 px wide): upscale to the working height.
- Masked corners: the scanner blanked the bottom-right corner of some leaves, losing the ends of the last lines (*Unprotected Females in Sicily*, 2026-11-26: 6 leaves; the scan check called the scan good; the draft’s 〓 showed it). Ask the scan check to look at the foot of every leaf, and after the draft have a subagent compare the damaged areas with the draft (the drafts may fill lost words silently).
- Often bilevel, with folded maps unopened and occasional pages with a hand over the text: the scan check
  must look at every sheet at a size where that would show.

- A page’s asterism in a catalogue is usually *⁎* (two up, one low), not ⁂: look at its shape (*Sporting Adventures*, 2026-12-22).

- Google “image cleaning” can blank the beginnings of the lines on one leaf (*Eight Years in Japan* p. 266, 2026-12-22): the scan check found it; the other Google copy of the printing had them, as a leaf `pNNNNa`.

- A faint colour scan replaced page for page by a bold bilevel Google copy of the same printing (*Semple*, 2026-12-22): specks in the Google copy turn commas into semicolons and full stops into commas, and every stage reads them faithfully. Have the spot-read compare the punctuation with the colour leaves (tesseract on both, differences looked at): 11 changed. Name the substituted pages `pNNNNg.jpg` for `drive_cache.py pack --append` (it takes only `p…` names).

## Trigger: output filter

- "Output blocked by content filtering policy" on a draft page: the refusal follows the page, not the model or
  the time (*South by West* 3 of 413; *Flying Leaves* 5 of 304, refused by Opus twice and by Sonnet). The
  pages are ordinary prose. `tools/ocr_fallback.py` is the route (workflow §2); the tools never retry.
- A session that set out to type such a page itself was ended by the same filter, and every later turn of
  that session failed at once (2026-11-19). Never do it, whoever asks; say why and use the fallback.
- *A Woman’s Trip to Alaska* (2026-11-20): 55 of 224 pages refused (a quarter of the book: ordinary prose about the
  journey, the Tlingit villages and the ship), the most so far; the fallback did all 55 at $0.07 a page and the audit of all
  55 found 273/275 planted errors. A book with many refusals is not a reason to stop: audit every fallback page.
- The corrections pass, the judge and the audit were not refused on those pages.
- *Our Ride through Asia Minor* (2026-11-20): 2 of 418 (p0347–p0348, ruins of Koniah, ordinary prose); the fallback and a 10/10 audit, no other trouble.

## Trigger: OpenRouter

- Check every `log.jsonl` for `finish` other than `stop` (some models' filters truncate silently) [p2e].
- Model names change monthly: read `/api/v1/models` first.

## Environment

- `EPUBCHECK_JAR` does not carry over to the next shell call: export it in every command that runs `preflight.py` or `publish.py` (2026-12-26: a publish failed on it).
- Set shell variables (`slug=…`) in their own command, not in an `a && b && cmd &` chain: the trailing `&` runs the whole chain in a subshell, the variables are lost, and `wip/$slug` became `wip/` (2026-11-22).
- Several tesseract processes at once (subagents' `crop_spot.py`, `ocr_fallback.py`, a bulk run) each take four threads
  and slowed one page to 15 minutes (2026-11-20): `OMP_THREAD_LIMIT=1` and at most four at a time. `crop_spot.py` and `tess_compare.py` set it themselves (2026-12-10, test `CropSpotThreads`); put it in every
  subagent brief that runs tesseract any other way: without it two spot-reads and the session's own crops stalled while three model runs went (2026-11-27).
- A subagent's reading of a single accent is a claim, not a check: the scan check said “chargè” was printed with a grave, and
  the session wrote it down as printed; a later spot-read found an acute (*Sheepshanks* p0141). Crop every `accents` group yourself or send it with crops.
- A subagent's page map can be one leaf off (*The Eastern Seas*: frontispiece, title and Chapter I each given one leaf late, so the frontispiece was not drafted): open the images of the frontispiece, title page and Chapter I yourself before setting the draft's `--pages`.
- A subagent's report of lost text is checked with `grep` on the page file before anything is re-run (*Land of the
  North Wind* p0317: "11 lines missing" were there; its view of the line was cut).

- A subagent that found its tesseract calls slow ran `pkill tesseract`, killing another subagent's crops (2026-12-14, Herbert and Taylor spot-reads at once); that one re-ran them. Put “never kill processes you did not start” in every brief that runs tesseract alongside another agent.
- Never `git stash` while a subagent is writing a file in the repo (Drive `setid`, a spot-read): the stash took four part ids and the subagent's later writes went to the reverted file; merged by hand (2026-12-03). Commit with `git add` instead.
- CI (`pages.yml`) installs only Pillow before the tests: a test that needs another package must add it there (a test importing `crop_image` broke the deploy on 2026-11-19).
- `sleep` in a foreground command is blocked: run long commands in the background and do other work meanwhile.
- `publish.py` runs preflight again: `export EPUBCHECK_JAR=…` in the same command, or it fails on epubcheck.
- `tools/setup_env.sh` first (it switches apt to https mirrors: plain-http mirrors hang behind the session proxy). It
  takes a few minutes; preflight and the tests need only epubcheck and Pillow, so run it in the background. Headless calls: `claude -p` with only the Read tool (`ocr_claude.py`).
- Drive: uploads from a session are refused above about 3 MB per call (tested 2026-11-19: 2.86 MB went
  through; 9.9 MB and 40 MB did not). Downloads by `curl` with the file id work for any size because the
  folder is shared by link. The connector lists a folder a few files at a time: follow `nextPageToken`.
- www.gutenberg.org answers 503 to scripts; use the catalogue file. The Wikisource API rate-limits.
- IA: one download at a time; a 126 MB page-image zip took 14 seconds.
- `prep_pages.py` on 270 leaves: about a minute on 4 cores; 52 MB at the default size (19 Drive parts).

- A Google scan whose page images show the photographs blank can have them in IA's PDF (*Kapurthala*, 2026-12-22: all but two plates): rendering the PDF page keeps the grey picture and the black-and-white layer together.

- A real-word misprint (“auburn air” for hair, *The Great Silver River*, 2026-12-22) passes every stage and list: tell the summary writer and the rendered-look reader to report anything that reads oddly.
