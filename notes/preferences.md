# Tom's decisions

## 2026-11-19 (project set-up)

- **Purpose:** a long-term, open-ended public project: highly accurate and readable digital versions of
  first-person nonfiction travel books written and published in English before 1914, given to the public
  domain; a resource for modern readers to discover such books, enjoy them, learn from them and do research.
  No fixed goal; months or years (since 2026-12-24 a tentative target of 1,500 books: that date, below). He will publicise it after a few weeks and may then get a domain name
  (so: relative links everywhere).
- **Selection:** the four conditions in `selection.md`, "for the time being". Books are chosen by Claude,
  usually alone by its own judgement and taste, sometimes after consulting him. Priority: a variety of
  interesting, readable books not easily available except in libraries or scans.
- **Print-on-demand facsimile reprints do not count** as post-1914 editions; real new editions do.
- **Text:** faithful; clear misprints corrected and recorded; line-end hyphenation resolved; illustrations and
  captions included; footnotes linked; **modern conventions for spacing around punctuation**.
- **Licence:** CC0 for everything — texts, JSON, site text, tools, prompts, notes.
- **Models:** Claude models through his subscription. Routine runs on Opus, which may give work to Haiku,
  Sonnet or Opus subagents or headless instances. **Fable only with his explicit permission** (the set-up
  session ran on Fable by his choice). Other companies' models through OpenRouter only for a second opinion on
  difficult scans, **at most $3.00 a day**.
- **Workflow:** starts from the English workflow of his pdf-to-epub project and is improved continuously and
  independently here, including the improvement process itself. That repository is private and is not
  attached to routine sessions: nothing here may depend on it.
- **Revisions:** published books may be revised when errors are found, and redone when a cleaner scan turns
  up, the workflow has improved enough to correct a significant number of errors, or the style rules have
  changed enough that the difference shows.
- **Site:** landing page with the published books and the queue; a page per book (bibliography, brief
  summary, EPUB and ODT downloads, HTML by chapter, link to IA and a page viewer if possible, link to the
  JSON); the JSON is the base of the other formats and holds the parts left out of them; the same text and
  paragraph styles for all books, with additions per book only when needed; shared CSS (and JS only if
  needed); no external dependencies; plain, minimal text with nothing that sounds like publicity; a
  straightforward, accessible, easily navigable, responsive design that does not try to catch the eye.
  Later perhaps: a topical index, other features.
- **Files:** IA files are fetched once and kept in his Google Drive folder "Travel Books" to spare IA's
  servers and the repository; working set in parts of at most 3 MB (the connector's limit).
- **Routine:** a scheduled routine points a session at `RESUME.md`, once or twice a day at first; he adjusts
  the frequency after watching token use — so say what each session cost.

## 2026-11-19 (answers after set-up)

- **Exclude books still in copyright where the term is life plus 70 years** (his example: in copyright until
  2037). Rule as recorded in `selection.md`: every author dead more than 70 years. *A Sportswoman in India*
  (Savory, d. 1966) moved to `rejected`.
- **Regularize the capitalization of titles to upper and lower case** (headings such as CHAPTER IV. →
  Chapter IV.). Recorded in `style.md`; I extended it to chapter summaries and captions printed in capitals
  (assumed).

## 2026-11-19 (later the same day)

- Confirmed: captions and chapter summaries in upper and lower case too; the embedded IA page viewer is fine.
- **Italics:** preserve them in the JSON, but in the built versions render them as roman in long extended
  passages, such as entire paragraphs or tables of contents. Rule and thresholds: `style.md` §Editions.

## 2026-11-19 (answer on the Rajah of Kolhapoor diary)

- **Publish *Diary of the Late Rajah of Kolhapoor*.** And as a standing rule: **a person whose date of death is
  unknown is assumed to have died before the age of 100.** Recorded in `selection.md` rule 5 (with my reading:
  the birth year must still be known or bounded, e.g. from a career; otherwise the book is left out).

## 2026-11-19 (during the South by West session)

- **Skip *South by West* (Rose Kingsley) for the time being, and try it again in the future.** A problem had
  occurred: the output filter refused three pages of the draft. Queue row `waiting`; resume steps in its log.
- **Do not choose books by the author's gender.** The queue has come to have mostly women authors; those books
  can all stay, but from now on choose without preferring any group: the aim is a wide range of authors,
  nationalities and destinations, with no particular ones preferred. Recorded in `selection.md` §"Choosing among
  those that qualify" and in the `select-book` skill.
- **Next session: take the next book from the queue as normal** (asked whether to first look for candidates by
  other kinds of authors, since five of the twelve queued books are by women: no).

## 2026-11-19 (answer on the refused pages; recorded later from the session transcript)

- Asked whether a session may type the pages the output filter refused, Tom answered: **"Yes, try typing those
  pages, both in this book and the previous one that got blocked."** The session that received this died trying
  (the filter ends a session that types such a page), and its note of the answer was never committed. What stands
  from the answer: both *Flying Leaves* and *South by West* are to be finished, not left waiting; their queue rows
  are `in progress` again. How: `tools/ocr_fallback.py`, not typing (CLAUDE.md, the output filter).

## 2026-11-19 (diagnosis of the first routine sessions)

- Tom asked a session (run on Fable by his choice) to look at the day's Opus sessions, find what caused their
  problems and redesign the workflow to avoid them. What was found and changed: `improvement.md` review log.
  Two changes touch rules he set, for him to confirm or reverse (below).

## 2026-11-19 (answers to the three questions of the diagnosis session: yes to all)

- **The checks rule as rewritten stands:** a session may fix a check that is wrong about a kind of book (test with
  invented text first) but does not publish that book; the next session does. (CLAUDE.md.)
- **Pages the output filter refuses may be published from the fallback:** tesseract's reading corrected by Opus,
  then the Sonnet pass, the judge and the audit; the book says which pages in its notes on the text.
- **The death-date rule keeps the added condition:** unknown date of death = died before age 100, provided the
  birth year is known or bounded (e.g. from a career); otherwise the book is left out. (`selection.md` rule 5.)

## 2026-11-19 (tables of contents)

- **Tables of contents are decided book by book.** Basic policy: follow the format of the printed book's contents,
  but deviate from it where the digital version would be easier to read with a different format. The same
  principle applies to the HTML, the EPUB and the ODT. Entries are consistent within a book (his example:
  *Sketches Awheel* gave the chapter number and places for some chapters and only the number for others), and
  neither too many nor too few. Where the print has a single entry for a long text (his example: the body of the
  *Rajah of Kolhapoor* diary), the editions may add entries of the editor's own, such as spans of dates and the
  places visited. How: `workflow.md` stage 4 "Contents", `book-json.md` (`toc`, `toc_entries`).

## 2026-11-19 (Staunton's *Authentic Account of an Embassy … to the Emperor of China*, 1797)

- **Add the three IA items of Sir George Staunton's *An Authentic Account of an Embassy from the King of Great Britain
  to the Emperor of China* (London: G. Nicol, 1797) to the top of the queue**: `authenticaccount01stau` (vol. I),
  `authenticaccount02stau` (vol. II), `gri_33125008481562` (the folio volume of plates, Getty). They are long; several
  sessions may be needed.
- **Combine all three volumes into a single digital volume** (one book; the volumes as parts, the plates placed as the
  book directs or as a section of their own: decide when the plate volume has been looked at).
- **Leave out the marginal titles** (side-notes naming the place etc.) **in the built versions** (HTML, EPUB, ODT); as
  everywhere, the JSON keeps them.
- **An exception to the selection rules, by Tom's choice** ("these books might not meet the guidelines for inclusion
  in this project, but I have enjoyed reading it so we can make an exception"): not to be rejected for a reprint, an
  existing digital text, or for being compiled by Staunton from Macartney's and others' papers rather than a plain
  first-person narrative. The life-plus-70 rule is met (Staunton d. 1801; Macartney d. 1806; Gower d. 1814; the
  engravers and William Alexander, the draughtsman, all died long before 1955).

## 2026-11-20 (answer on running quotation marks, *Embassy to China*)

- **Running quotation marks:** in books where the opening quotation mark of a long quotation is repeated at the start
  of each line (common in 18th-century and earlier books), follow modern practice: keep only the opening and closing
  marks of the whole quotation.
- **Quotations of several paragraphs marked with quotation marks** (not set off by indenting or other formatting):
  follow standard modern practice: an opening mark at the start of each paragraph, a closing mark only at the end
  of the whole quotation.

## 2026-11-20 (answers on the *Embassy to China* assumptions, and text lost in the scan)

- **Confirmed** the session-2 assumptions for *Embassy to China*: engravers' and publishers' lines on plates left out;
  the letters lost at the fold of the coastal-views plate supplied; "pratique-boat" keeps its hyphen; the part title
  "The Folio Volume of Plates".
- **Text lost or obscured in the scan** (a short piece, typically a word or less), when no other scan or edition
  settles it — a standing rule for all books:
  - **cannot be inferred:** the gap is marked, in the JSON and in the built versions (e.g. square brackets);
  - **can be inferred reasonably well from the context:** the JSON marks the gap and says the letters are inferred;
    the built versions show only the inferred letters, with no sign that the scan was unclear or that they were
    guessed — for smooth reading.

## 2026-11-20 (the books of "Japan As They Saw It" join the project; session run on Fable by Tom's choice)

Tom gave a session the Sources page of his earlier project "Japan As They Saw It" (JATSI: descriptions of Japan by
American and British visitors, 1855–1912; 247 books, each with links to its Internet Archive scans). JATSI was
an initial inspiration for Travel Books. His instructions:

- **The JATSI books are to be added to Travel Books gradually, one at a time, at about one JATSI book for every
  three books added to the project.**
- **Say which books came from JATSI**, on the site, so that people who come across it know why the project will
  have a growing imbalance towards books about Japan (the imbalance itself is fine).
- **A separate, stored list of all the JATSI books** (bibliographic information and IA links). From it, a dozen or
  so **that meet most or all of the project's criteria** go into the main queue shown on the home page.
- **Non-JATSI books** are chosen for the queue by the policies already established.
- **The text policy is the same** for JATSI and non-JATSI books.
- Notes where appropriate that Tom Gally decided to add the JATSI books gradually.
- The same session: assess the state of the project and its workflows, improve where needed, and plan how the
  landing page is organized as the number of books grows. That session does not do the routine work of
  `RESUME.md`; the normal run resumes in the next session, on Opus as usual.

How this was carried out: `notes/jatsi.md`.

## 2026-11-20 (answers on the JATSI questions, and on links)

- **Links.** Wherever the project "Japan As They Saw It" is mentioned on the site, the name links to
  <https://www.gally.net/jatsi/index.html>. **Every link to an outside page (IA and all others) opens in a new
  tab or window; only links within the site stay in the same one.**
- **The pace is as understood:** JATSI, other, other.
- **JATSI books already on Project Gutenberg will be added eventually, digitized afresh by this project** (Gutenberg's
  data is not used). They can have lower priority than the others.
- **The non-narrative JATSI books also have lower priority.**
- **Round-the-world books with a short Japan section are treated like any other book of this project:** if they meet
  the project's criteria in other ways they are queued with normal priority (and marked as JATSI); if they do not
  meet the general criteria, lower priority, still to be done eventually.
- **The JATSI books are exempt from the 70-year rule** ("they should all be in the public domain in the US and Japan,
  and I want to be able to add links to our new digitized versions from the JATSI Sources page sooner rather than later").
- **The Thompson drawing is to be added to *Corona and Coronet*.** (So: a minor illustrator whose death date is not
  found does not keep a drawing out.) **The Sheldon book is exempt too** (its two-page introductory letter by Anna
  C. Hartshorne, d. 1957) and goes in the queue as appropriate.
- **The pace of the regular sessions may be picked up**, depending on how many tokens the project uses and on the
  models' efficiency in the months ahead: "I hope that the maturation of this project will not be 'years away'."
  (So nothing in the notes should plan on the lower-priority JATSI books being far off.)

## 2026-11-20 (answer on decorative head-pieces and tail-pieces)

- **Include the decorative head-pieces and tail-pieces as small images in the built versions** (asked after
  *Rambles through Japan* left them out). A standing rule for all books: ornaments printed at chapter openings and
  ends are cropped and shown small, not left out. *Rambles through Japan* gets them in a new version.

## 2026-11-20 (longer sessions; session run on Fable by Tom's choice)

- **Each routine session is to run longer: more than one book per session where possible, up to a reasonable
  fraction of the context window.** ("This project seems to be going ahead smoothly now.") `RESUME.md` and the
  other files are to make such sessions normal.
- He will run the new `RESUME.md` by hand a few times to see how much clock time a session takes, and then set the
  routine's interval so that sessions do not overlap and cause merge conflicts — so every session says when it
  started and ended (`notes/sessions.md`, and the final message).
- The routine sessions stay on **Opus 5.5**.

How this was carried out: `RESUME.md` §"How long a session runs", `tools/session_meter.py`, `improvement.md` review log.

## 2026-11-20 (answer on texts in databases)

- **Books whose text is in a subscription library database are eligible** (his answer on *A Woman's Trip to Alaska*, whose
  text is in Alexander Street's "North American Women's Letters and Diaries"). **So are books in online databases such as
  EEBO and ECCO whose texts are not formatted for immersive reading.** "Please revise the guidelines accordingly."
  How: `selection.md` rule 2.

## 2026-11-20 (display settings for the book text pages)

- Tom asked what controls could be added to the HTML pages of the book texts so that readers can set how the text
  is shown (font, size, weight, light/dark, colours, line height, justification, margins, pagination, animated
  scrolling or page turning), saved in the browser for all book pages (not necessarily the index pages).
- **Conditions for any such feature:** no external dependencies; falls back gracefully when JavaScript is blocked;
  an unobtrusive interface; no problems for readers using screen readers or other assistive devices or plugins.

- **Decided (same day): build them.** Font size, line height, justification, column width, serif / sans serif /
  browser default, letter spacing, word spacing, paragraph style, hiding the dotted underline on corrections,
  remembering the reader's place in the book, and a setting to turn the underlining of links on and off
  **throughout the site**. **No hosted fonts** (so no named fonts and no font weight). **Preset themes only** for
  colours. **No pagination and no scrolling settings for now.** **The light/dark choice applies to the entire site.**
- **The interface:** a "Display" button in the upper right-hand corner of the chapter pages, to the right of the
  About link. The settings menu has two levels, basic and advanced. Controls simple and self-explanatory,
  "avoiding words if possible (though having text appear as popovers for nontouch interfaces)".
- He will check the result after it is merged and get back.

- **After seeing it (same day):** the Display button goes on **all of the index pages as well**, and the settings
  apply to those pages similarly. **When the font size is changed, the title and navigation text in the page headers
  change too** ("a person with inhibited vision who sets the reading print size very large would have trouble reading
  the still-small navigation text"), **but only up to level 6 of the 9 sizes**: at sizes 7, 8 and 9 the header stays
  at level 6.

- **"Everything works."** One more change (same day): **on `about.html`, use series commas and curly apostrophes.**

- **The label of a JATSI book in the lists** (same day): in the book descriptions on all pages, "from Japan As They
  Saw It" becomes "**JATSI**" (still linked to his project) and "(about these books)" becomes "(**about**)" (still
  linked to this site's page).

- **On `japan-as-they-saw-it.html` the book descriptions have neither link** ("JATSI", "(about)"): they are
  redundant on that page (same day).

## 2026-11-21 (interface: JATSI wording and a reading bar; a session with Claude Fable, by Tom's choice)

- Tom ran this session with Claude Fable himself ("this special Fable session"), for changes to the interface and
  the site text only. The rule against Fable for the books stands.
- **Home page:** "a list of books about Japan that is being added to this site a book at a time" becomes "a list of
  books about Japan that are being added to this site one at a time."
- **The mark of a JATSI book in the lists** is now "**(JATSI)**", the word JATSI linked to
  `japan-as-they-saw-it.html` (before: "JATSI (about)", the word linked to his project).
- **`japan-as-they-saw-it.html` begins** "Japan As They Saw It (JATSI) is an earlier project of Tom Gally": the link
  to his site on the words "Japan As They Saw It" only, not on "(JATSI)".
- **A bar at the top of the chapter pages** (the pages with the text of a book; not the index pages), unobtrusive,
  which appears when the reader scrolls down. No words, only simple icons: on the far left, to the book's own
  page, at the top of its table of contents; in the middle, left and right arrows to the previous and next
  chapter; on the right, the Display settings, so that they can be changed while scrolled down in a page. With
  "Remember my place in each book" on, **the place in each chapter is remembered**, so that going to the next
  chapter and coming back returns to where the reader was. **A setting in the Display panel shows or hides the bar
  on all pages.**

- **After seeing the bar (same day):** when the bar is in view and the reader goes to the previous or next chapter by
  its arrows, the chapter that appears is scrolled either to just above its title or to the reader's earlier place
  in it, and **the bar stays in view**, so that the controls are visible and in the same position.

## 2026-11-21 (a logo and favicon)

- **The site has a logo and favicon: a stack of three books** (candidate 19 of twenty Tom was shown; the
  proposals are in the project files, `logo-proposals/`). One SVG, in the site's own ink and link blue, used as
  the favicon of every page and beside "Travel Books" in the header of every page. It follows the reader's
  light, sepia and dark setting.

## 2026-11-21 (header and navigation simplified)

- **The logo and "Travel Books" in the header are the link to the home page from every page.** The breadcrumb
  line therefore no longer begins "Travel Books ›": on chapter pages it begins with the book's title, and it does
  **not appear at all** on the book index pages, About, the Books page or the JATSI page.
- **"Display" in the header is replaced by the settings icon of the chapter bar**, on all pages, and it is in
  exactly the same position at the top of the page and in the bar when scrolled down, so that it seems fixed.
- **The left-most icon of the chapter bar opens a drop-down menu** (a new simple icon, designed by Claude) of
  three lines: (1) the site logo and "Travel Books" → the home page; (2) an open-book icon and the title of the
  book → the book's index page; a title too long for the menu (mobile) fades out over its last few letters at
  the right edge; (3) the three-line icon and "Contents" → the table of contents on the book's index page.
- **On a book's index page the picture of the cover or title page is a link** to the same page as "Read on this
  site", which stays as it is.
- **A new page "Books"** has the "Books" and "In the queue" sections that were on the home page; "Books" in
  every header links to it. The home page is the header, the title, the two paragraphs and the footer.
- The footer (public domain, report an error) stays on all pages.
- **In the lists of books "(JATSI)" becomes "JATSI"**, without parentheses, linked as before.
- **Less space between a decorative banner above a chapter title and the title** (e.g. *A Yachting Cruise in the
  South Seas*): there was too much.

- **Later the same day, the home page's second paragraph ends:** "Books are also being added from the project
  Japan As They Saw It, so the site has more books about Japan than about other countries." — the name linked
  to `japan-as-they-saw-it.html` on this site (not, here, to his project's own site), in place of "Others come
  from … (about these books); for that reason …".

## 2026-11-21 (a carousel of book covers on the home page; a session with Claude Fable, by Tom's choice)

- **The home page gets a carousel of thumbnails** of the covers or title pages of most or all of the books, to show
  people who happen upon the page a selection of what is on the site. It stands below the header and above the
  title "Travel Books".
- **Random order, shuffled each time the page loads.** Three to five thumbnails are in view, depending on the
  width of the window.
- **Unobtrusive arrows at the left and right sides**; a click scrolls that way and reveals more books. On tablets
  and phones the reader swipes. **Either way the action reveals as many books as were in view and then stops**: the
  scrolling does not go on indefinitely.
- **A click on a book goes to the book's index page.**
- **The picture is the cover if the title is clearly readable on it, otherwise the title page.** A book with
  neither a cover nor a title page with a readable title is not in the carousel.
- **Titles are text only for screen readers**, not visible.
- **The books in the carousel and their thumbnails are brought up to date once every five sessions**, when the
  other maintenance tasks are run.
- **Design: plain and simple, no borders**; the books and the arrows look as though they float slightly above the
  page, with faint shadows. **The motion is smooth, with gradual acceleration and deceleration.**
- **Later the same day, after trying it** (it works in Chrome and Firefox on the Mac and in Safari on the Mac and
  iOS):
  - **No arrows on smartphones and tablets**: readers will notice that they can swipe.
  - **On the desktop the arrows' disks are about 30% more transparent.**
  - **The carousel is continuous on every platform**: it does not end at the last book in either direction; the
    sequence goes on from the beginning. The desktop arrows are therefore always in view.
  - **The picture on a book's index page is the same as the one in the carousel** (they differed for *An Autumn Tour
    in Western Persia*, for example). **For the index pages, retroactively and from now on, the picture is chosen by
    the carousel's rule: the title must be readable** (the cover if it is, otherwise the title page).
  - **A future book with no cover or title page with a readable title: the first page of the first chapter, or a
    similar representative page, for both the index page and the carousel.** (This replaces "is not in the
    carousel" above.)

## 2026-11-21 (answer on *Uganda for a Holiday*)

- **Yes: *Uganda for a Holiday* (Treves, 1910) can be published without its folding map**, which is in neither IA
  scan. The book says that the map is missing from the scans (`notes_on_text`).

## 2026-11-22 (seven changes to the editions and the site; a session with Claude Fable, by Tom's choice)

Tom turned the routine off for this session; later scheduled sessions are Opus as before. What is not finished
goes to the to-do list for those sessions (`RESUME.md`).

1. **A body text without chapter divisions is divided into sections of suitable length, each with a suitable
   title and each a separate web page** (his example: the *Rajah of Kolhapoor* diary, a single chapter, hard to
   navigate on one page; the contents on the book's page already had such entries). The division applies to the
   web, EPUB and ODT versions. **The JSON keeps the original structure** and records the divisions made later.
2. **The picture on a book's index page links to the start of the narrative**: the first chapter, or the first
   page of the body text, not a preface, introduction or dedication; the page is scrolled so that "Chapter I"
   (or whatever it is) is the first line. Retroactively and from now on. **"Read on this site (contents below)"
   stays the link to the first page of the book** (which becomes the title page: 5).
3. **Home page:** after "Each can be read on this site or downloaded as EPUB, ODT or JSON." comes "The site now
   contains XX books, with more being added every day." (XX is always the number on the Books page.) "About the
   project." becomes "More about the project.", a new paragraph below the one ending "…about Japan than about
   other countries." The heading "Travel Books" below the carousel is removed (the name is in the header).
4. **Text written by Claude for the site uses serial commas and curly apostrophes and quotation marks** (not in
   code excerpts, such as on the page about the JSON format). All present pages fixed, the About page and every
   book summary included; the convention holds from now on.
5. **The title page is transcribed in the web, EPUB and ODT versions of every book, as the first page of the
   book**: the full title, the author's name if it is there, the publisher, the city and so on, as printed;
   elements centred on the title page are centred. Readers expect a book to begin with its title page, not a
   preface. **Anything before the title page (half-title, advertisements) stays out of the built versions.**
6. **A paragraph after an illustration is indented if the scan indents it** (his example: "In the Banda Oriental
   there is a fixed maximum amount…" in *Zephyrus* was flush left). Paragraph indents follow the scan unless there
   is a good reason not to.
7. **The routine's wind-down threshold** (40% of the context) may be raised to 50% or 60% if Opus's accuracy is
   in no danger.

## 2026-11-22 (answer on books whose only scan lacks a map)

- **A book may be published when the only thing missing from its scan is a map** (a folding map not opened, or absent): the book page says so in `notes_on_text`. (Asked after *Try Cracow and the Carpathians*; so *Wanderings & Wonderings*, Aubertin, JATSI 89, may be queued.)
- **Other books that would qualify except for one or two missing elements like that: ask Tom whether an exception should be granted**, case by case (record the question here and set the book aside meanwhile).

## 2026-11-22 (answers on *Through Atolls and Islands* and *Surface Japan*)

- **Moss, *Through Atolls and Islands*: yes, publish it** with the pages from the second scan; **if the truncated appendix page would seem strange, leave that appendix out completely** (said in `notes_on_text`).
- ***Surface Japan*: show only a typical page or two with the bamboo border and the marginal sketches, as an illustration near the beginning of the book, with a caption explaining them.** (The sketches are not otherwise shown.)

## 2026-11-23 (answer on *A British Officer in the Balkans*)

- **Publish Henderson's *A British Officer in the Balkans* in the next session, with the photographs** (taken by Mrs. Henderson, whose dates are unknown). The missing map is said in `notes_on_text`.

## 2026-11-23 (“Click to read” beside the picture on each book page)

- **On every book's index page, retroactively and from now on, the text “Click to read” stands to the right of the cover or title-page picture**: smaller than the body text, in italics, on two lines (a line break after “Click”), with the same link as the picture (the start of the narrative). The aim: a visitor who happens on the page sees at once that the picture or the text takes them into the book. Spacing between picture and text as in his phone screenshot (a small gap, the text level with the foot of the picture), the same at other widths.

## 2026-11-23 (the size of the repository and the site)

- **Assumption for enhancements:** the site stays on GitHub Pages, built by Actions from this repository; no database
  servers, sign-in or outside dependencies (`Ideas_for_enhancements.md`, which he asked for and had merged).
- **The illustrations are reduced: longest side at most 1000 px, JPEG quality 75**, all those already in `books/` and
  `wip/`, and every new one (`crop_image.py` defaults; a test refuses larger files). Why: the built site was 2.2 GB
  against GitHub Pages' 1 GB limit, and every session clones the 726 MB of pictures. The full-size pictures are kept
  in his Drive backup `travel-books-main-backup-20261123.zip` (the whole repository as of 2026-11-23, in the folder
  "Travel Books"). Not a new version of any book: the text is unchanged.
- **Then a new repository with a single commit** replaces this one under the same name (he does the GitHub steps,
  guided by Claude; the issues are transferred), so that the old full-size pictures leave the history. Scheduled
  sessions are paused while that is done. **Done the same day:** the old repository is `tkgally/travel-books-old`
  (all history, issues, pull requests); this one began with a single commit of its `main` as of PR #216.

## 2026-11-23 (answer on *Niphon and Pe-che-li*)

- **Publish de Fonblanque's *Niphon and Pe-che-li* (JATSI 22) from the University of California scan** (`niphonpecheliort00deforich`), with the folding map shown only in part, the folding plate of deities only partly opened, and the plates the copy lacks: all said in `notes_on_text`. A task for a future session (queue row `queued` again).

## 2026-11-23 (EPUB and ODT files as GitHub Release downloads)

- **The EPUB and ODT files move off the site to GitHub Releases of this repository**, so that the published site
  stays under GitHub Pages' 1 GB limit (it was 869 MB with 77 books, growing about 11 MB a book, at 5–10 books a
  day). He asked for it to be done at once, in a session with him present.
- **He allows download links to `github.com`** (the release files) — an exception to "the only outside content is
  links to IA" (CLAUDE.md), and **accepts a long list of releases** on the repository's Releases page (one per book).

## 2026-11-25 (help from other companies' models: tried with Gemini, stopped the same day)

- Tom asked for a trial in which Gemini (run by him in the Antigravity app) would do the first transcription, the
  pictures and the JSON of books, with Claude managing, checking and publishing. Two steps were tried in one session.
- **It is stopped** (Tom, the same evening): on the second book Gemini's platform blocked the transcription of most
  pages by an automated recitation (copyright) filter, though the book is of 1909 and in the public domain, and
  Gemini would not work round it. **All the work is done by Claude as before**; the scheduled routine restarts the
  next morning. The changes made to the repository for the trial are taken out again; the Google Drive files are
  left as they are (the folder "Helper model workspace" and what is in it: do not change or delete them).
- He may try something similar with other models in the future. What was tried and found: `notes/improvement.md`
  §"Tried and set aside".

## 2026-11-26 (copyright: the 70-year rule dropped)

- **Assume that any author, artist, or photographer of a book published before 1914 died more than 70 years ago**,
  so the book and its pictures can be published on the site. Death dates of authors, editors, illustrators,
  engravers and photographers are no longer looked up or recorded as a condition of eligibility, and an unidentified
  or undated artist no longer holds a book back. (Replaces rule 5 of `selection.md` and the JATSI exception to it.)

## 2026-11-26 (Melland and Cholmeley)

- **Skip Melland and Cholmeley, *Through the Heart of Africa*** (his answer to the question about the Westphalia Press
  edition of 2016): the book is not to be done.

## 2026-11-28 (answer on *From Monte to Mosul*)

- **Do not add *From Monte to Mosul* unless the missing text can be found elsewhere** (printed p. 124 and the plate facing it, absent from the only IA scan). It stays `waiting` until another copy with that page turns up.

## 2026-11-29 (answers on *Notes on Colombia* and *The Burden of the Balkans*)

- ***Notes on Colombia*** (Bache, 1827): **publish without the missing items** — the two folding plates the only scan has only in part (the house plan and elevation; the plan of Bogotá with its key) are left out, and `notes_on_text` says so; the folding map, whole on hidden leaf p0012, is used.
- ***The Burden of the Balkans*** (Durham, 1905): **take the missing text from the other edition** — printed p. 54 of the Arnold first edition and the letters smeared on p. 250 are supplied from the Nelson reissue (burdenofbalkans0000medu), said in `notes_on_text`; the plate facing p. 54 (“Djoka Vutchotich of Gusinje”), missing from the scan, is left out.

## 2026-11-29 (answer on pages printed in Japanese script)

Tom: “Yes, please type the Japanese.” The pages of *Life in Japan* printed in Japanese script (pp. 83–86: a first-reader page, the katakana syllabary, the Lord’s Prayer set vertically, a hymn with music) get their Japanese text typed, besides the pictures of the printed pages; the same for such pages in later books.

## 2026-12-05 (answer on *The Antipodes and Round the World*)

- **Replace *The Antipodes and Round the World* (Frere, 1870; v1 from the first edition, Cornell scan `cu31924023252616`) with the
  “Second Edition, Corrected”** of the same year, from the University of California scan `antipodesroundwo00frerrich` (or another IA
  scan of that edition), **with the missing pages (pp. 234–235, one leaf: two leaves turned at once in the UC scan) taken from the
  first edition.** A task for a future session: a new version of the book (`notes/errata.md` row, the book's log). The mixing of
  editions for that leaf is Tom's decision; `notes_on_text` says which pages come from the first edition.

## 2026-12-06 (the measure of transcription quality)

Tom: the planted-error audit measures the proofreader's catch rate, not the errors left in published books (the
*Antipodes* redo turned up 33 faults the pipeline had passed while audits reported 0). Replace it, as the main
quality measure, with **sampled re-transcription** of published pages:
- **Weekly, 240 pages**, stratified across books (older and newer, scan kinds), seed and page list recorded; each
  page re-transcribed from the image without seeing the published text; every difference decided on the scan
  (published error / re-transcription error / ambiguous); errors per 1,000 words, overall and per book, with a
  confidence interval, and by kind. **Started by the regular routine prompt; that session does proofreading only**
  (no new books, no screening of candidates).
- **Confirmed errors go on a list** (`data/quality/errors.json`) for later sessions to apply; recurring patterns go
  into the transcription or proofreading instructions.
- A running log of each audit in the repo; the latest rate, its trend and a plain explanation of the method on the site.
- **The per-book planted-error audit is replaced by a re-transcription check of the same kind**; its number of pages
  is set by how many are needed to catch a reasonable number of errors.
- **Sonnet as a second independent re-reader on the first run**, to measure what both readers miss; if it proves
  useful in reducing errors, it joins the weekly run.
- **After three or four weeks**, Claude gives Tom an assessment of the new workflow and a recommendation (keep, modify,
  …), and **repeats that message in every end-of-session report until Tom responds** (he does not see them all).

## 2026-12-06 (answer on the incomplete Drive caches)

Tom: “Yes, a session may fetch the missing leaves for two incomplete Drive caches. Please record that decision and do
those fetches now in this session.” The missing leaves of *Here and There among the Alps* (Plunket) and *A Summer Tour
in Finland* (Waineman) are fetched from IA once more and added to their Drive caches, an exception to “ask IA for a
book's files once” for these two books.

## 2026-12-06 (answer on *Winter Wanderings*)

- **Publish *Winter Wanderings* (Pease, 1910, JATSI) with a note about the missing pictures.** Every halftone in the only IA scan is blank; the text and the printed captions are given, and the book page says that the photographs are missing from the scan.

## 2026-12-09 (answers after the session of 2026-12-09)

- **The exclusion rules will be loosened**: Tom will give the new rules in a future session. Meanwhile **keep *Going Down
  from Jerusalem* (Duncan, 1909) in the queue and process it in a future session** (the 1919 Harper printing does not
  hold it back).
- ***A Hoosier in Honduras*: in a book with so many printing mistakes, misspellings such as “marraige” and “govenor” are
  taken as printer's errors, not the author's, unless the same spelling appears consistently throughout the book.** A
  future session proofreads the book again and corrects (as `[[corr]]`) every misspelling that, judged by the book's
  overall spelling, is reasonably likely to be a printer's error; a new version. (This widens `style.md`'s “anything
  that could be the author's spelling” for such books: the test is the book's own usage.)

## 2026-12-12 (the site moved to Cloudflare)

- **The site moved to Cloudflare** (Tom, 2026-12-12): it is served at https://www.gally.net/travel-books/ and no longer by GitHub Pages, so the 1 GB question above is settled without shrinking the pictures. Cloudflare allows 100,000 files of at most 25 MiB each; the total size is not limited. The routine may publish again.
  This answers the question of 2026-12-10 about GitHub Pages' 1 GB limit (the site had reached it; options were smaller pictures, pictures elsewhere, or the JSON only in the Release files): none of them is needed.

## 2026-12-14 (the looser selection rules)

Tom accepted Claude's draft of looser rules, except that he set the reprint cut-off himself. Recorded in `selection.md`:
- **Rule 1, scan:** missing pictures (maps, plates, photographs) never hold a book back (`notes_on_text` says what is
  missing); missing text pages may come from another copy or edition; a book is held back only when no copy has them.
- **Rule 2, no free reading edition:** unchanged; a partial or unproofread text does not count.
- **Rule 3, reprints** (Tom's own words, on a voice call): “change the date … from 1914 to 1950. … if a book has been
  reprinted before 1950, it is eligible. But if it was reprinted … by a regular publisher, not just as a print on
  demand version, after 1950, then it would no longer count.” This settles the question of 2026-12-09 on *Going Down
  from Jerusalem* (Harper's 1919 printing): no bar.
- **Rule 4, the book:** first-hand nonfiction by someone who travelled or lived away from home, in English or the
  author's own translation, before 1914; journeys, residence accounts, travel letters and diaries, and sketches of
  places seen count if most of the book is the author's own experience. Still not: guidebooks, fiction, compilations,
  or books mainly of history, statistics or politics.
- **Rule 5:** unchanged. **Length:** 100 to about 550 pages.
- **Books rejected under the old rules are looked at again**, a few at a time, readable first, where the only reason
  was one these rules drop.
- **Answer to the question of 2026-11-22 on dating side-notes: yes.** Side-notes that give only a place and date (the
  entries of a letter or diary, as in *Letters from Southern India & Ceylon*, Williams, 1877) are shown in the reading
  editions as a small line at the start of the entry; other side-notes stay in the JSON only. A task for a future
  session: the markup and build change, then a new version of the Williams book.
- **The About page (“Which books”) and the home page describe the new rules** (Tom, 2026-12-14, answering the question
  put the same day), as does the JATSI page's “reprinted since 1950”.

## 2026-12-14 (answer on Elibron/Adamant)

- **Elibron Classics (Adamant Media) facsimiles count as print on demand** (Tom: “Elibron counts as print on demand”). They
  never bar a book under rule 3. So the five re-vetted books that waited on it (Krout, Lamont, Proctor, Copping, Sharp)
  are queued, and `selection.md` rule 3 lists Elibron/Adamant with the print-on-demand reprints. More rejected rows blocked only by Elibron are left for a
  later re-vetting (named by the subagent: White, *From Sphinx to Oracle*; Harris, *From Batum to Baghdad*; Mazuchelli,
  *The Indian Alps*; Child, *The Pearl of Asia*).

## 2026-12-18 (a slower pace: two or three books a session)

- **Each routine session is to publish about two or three books, not five or six** (Tom: “I want to reduce the pace of
  conversion to about two or three books per session instead … in order to devote more of my weekly token budget to
  other projects while continuing to build this Travel Books site”). Production is to be cut about in half; the
  method and its checks stay as they are.

How this was carried out: `RESUME.md` §3 (a cap of three books a session, at most two in flight, a lower context
limit, no extra work once the cap is reached), CLAUDE.md, the routine's prompt (given to Tom in the chat).

## 2026-12-21 (answer on the quality assessment)

Tom accepts the recommendation of the assessment (`notes/quality.md` §"Assessment for Tom", 2026-12-20): keep the
re-transcription audit with Opus as the one reader and 240 pages, but run it **every two weeks** instead of weekly;
keep the check of each book before publishing; show on `quality.html` the rate both with and without publishers'
catalogue pages. "Please implement it as you suggest."

## 2026-12-21 (answer on *Oriental Acquaintance*, De Forest)

Tom: he cannot tell whether the recent editions of *Oriental Acquaintance* (De Forest, 1856) listed on Amazon are
facsimiles (then the book could be included) or resettings (then it should not), so **leave this book out of the
queue for the time being**. Its row stays `waiting` (not to be taken up by any session) until Tom says otherwise.

## 2026-12-22 (answer on D'Ewes and the State Library EPUB)

Claude asked whether the free EPUB of *China, Australia and the Pacific Islands* (D'Ewes, 1857) at the State Library of
New South Wales, whose text looks like OCR with little or no correction, counts as a digital reading edition elsewhere,
and suggested counting it as unproofread and doing the book. Tom: “Yes, we can do that book.”

## 2026-12-23 (answer on the corrections pass)

Asked whether a session may test on a sample whether the Sonnet corrections pass can be dropped or replaced by
something cheaper, and act on the result (the question noted that it is the only second reading of most pages, against
the rule that no text has a single model as writer and checker): **"Yes, a session may do as you suggest."**

Done the same day: the pass and the judge are dropped for ordinary books and kept for hard ones; every page is
compared with Tesseract, with a new check for lost or doubled passages (`workflow.md` §"Choosing the pipeline").

## 2026-12-23 (answer on *An Englishman in Ireland*)

Asked whether publishing R. A. Scott-James (1878–1959) under the rule that authors of pre-1914 books are assumed to
have died more than 70 years ago was all right: **"We've already published the book, so let's leave it as it is. But
treat this as an exception to the rule, which still stands."** So the book stays. Rule 5 of `selection.md` is
unchanged, and this case is not a precedent for publishing another author known to have died less than 70 years ago.

## 2026-12-24 (a tentative target of 1,500 books)

- **The tentative target is 1,500 published books, all the JATSI books included.** It replaces “no fixed goal” of 2026-11-19.
  It follows an estimate made the same day of how many eligible books the Internet Archive still holds: enough to
  reach the target.
- **When the project starts to approach the target, Claude asks Tom how long he wants to continue.** How: `RESUME.md`
  §2, “The target”.
- **No end date.** Tom will change the rate at which books are added from time to time, to suit his token budget; no
  date is to be given or worked out in these files or on the site.
- **The hosting limit is taken as flexible.** Tom expects to be able to raise the number of files allowed (100,000 now) by
  changing his plan at Cloudflare. It is no reason to stop adding books, or to choose books with fewer pictures or files.

## Questions for Tom

- **2026-12-27, Cornwallis, *Two Journeys to Japan* (1859, JATSI 12):** vetting found that scholars hold the journey to be partly
  or wholly invented (J. K. Yamagiwa, “Cornwallis’ Account of Japan: A Forgery and its Exposure”, *Monumenta Nipponica* 4, 1941, seen
  only through summaries; passages are said to be copied from Melville’s *Typee* and accounts of the Perry expedition). JATSI books need
  only a good scan, so it is left unqueued until you say: should it be done, with a note on its page, or left out?
  **Answered 2026-12-27** (Tom): “Remove Cornwallis from the list of books to be done. I will add a note about the claim that it is
  a forgery to my Japan As They Saw It Sources site.” So it is not to be digitized or queued.
  Then, the same day (Tom): “Add a note about the forgery claim and note that the book will not be converted for this Travel
  Books project.” Done on the entry in the list on `japan-as-they-saw-it.html`.

- **2026-12-29, Leith, *A Summer and Winter on Hudson Bay* (1912):** the first author, C. K. Leith, died in September 1956, so in life-plus-70 countries the book is in copyright until 1 January 2027. Claude has held it (drafted, not published) and will finish it on or after that date (assumed). Say if it should be done otherwise.

## 2027-01-01 (Kerbey’s *The Land of To-morrow*)

Claude did not publish it, because it describes real children in sexual terms. Tom: **“Please delete it from this
project. If there is anything I need to do manually to remove related files, let me know.”**


Later the same day Tom asked whether it is ethically all right to leave the git history as it is, the book being on the
Internet Archive still. Claude's answer: yes, reasonably (text only, never on the site, little or nothing added to what
the Archive offers); purging remains his choice. History left as it is; no rewrite is to be done unless he asks.

- **2027-01-01, Nicholas, *Around the Caribbean and Across Panama* (1903), published:** on pp. 47–48 the author declines a village’s offer of twelve wives by saying he will wait for a four-year-old girl to grow up, gives her presents, and names a boy to look after her; one plate is captioned “A marriageable girl offered by her uncles.” Claude read these as not describing a child in sexual terms (`selection.md` §“Choosing”) and published the book. Say if it should be otherwise. **Answered** (Tom, 2027-01-01, in the run’s session): “I agree with you about the Nicholas book.” It stays published.

- **2027-01-02, March, *Sketches and Adventures in Madeira, Portugal, and the Andalusias of Spain* (1856):** rejected at the scan check, before any transcription, under `selection.md` §“Choosing” (no book that describes children in sexual terms): on p. 220 a dancer of some fourteen years is described with attention to the figure and to “voluptuous” movements, not explicitly. Say if it should be done after all.

## 2027-01-02 (March; books that describe children in sexual terms, and the JATSI books)

Tom, answering the question about March: **“Remove the March book from the queue completely. From now one, if similar problems arise with non-JATSI books for this project, use your judgment about whether to exclude them. Regarding JATSI books, I want this project to cover them as completely as possible, including references to prostitution (which was an important social issue at that time). However, if absolutely necessary, we can exclude parts of JATSI books that would run up against your ethical guardrails. Please notify me and consult with me about such cases.”**

- March is not to be done (question closed). Its short entry under `rejected` in `data/queue.json` stays only so that it is not vetted again (assumed).
- Non-JATSI books: Claude decides, without asking.
- JATSI books: not left out for such content, and prostitution is never a reason to leave out a book or a part. Where a passage absolutely cannot be reproduced, only that part may be left out; Tom is notified and consulted about each case (the book waits for his answer).

