#!/usr/bin/env python3
"""Preflight: every mechanical publication check in one command. Run it before publishing any book version.

  preflight.py BOOKDIR [--epubcheck JAR | --skip-epubcheck] [--report FILE] [-v]

BOOKDIR is wip/<slug> or books/<slug>. The book is built into a temporary directory (JSON, HTML, EPUB,
ODT) and the checks in CHECKS are run on the page files and on what was built. Exit status 0 = may be
published, 1 = not.

Two modes per check:
  enforce   every item must be fixed, or waived in book.json with a reason;
  observe   items are listed for a look and counted, but do not block. A new check starts here and is
            promoted once notes/metrics.md shows its alarms are mostly real.

Waivers (book.json):  "waivers": [{"check": "spacing", "match": "p0145", "why": "printed so: a spaced French quotation"}]
  `match` is a substring of the item line; `why` is required. Unused waivers are reported.

Rule (CLAUDE.md): this file is not edited, and no check is moved to observe, in a session that is
publishing a book the check is blocking. Waive with the reason, record the false alarm in
notes/metrics.md, fix the check (with a test) in a later session.

The last line printed is the stamp: copy it into the book's log.md.
"""
import argparse, collections, datetime, difflib, glob, json, os, re, shutil, subprocess, sys, tempfile, unicodedata, zipfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_site, compile_book, inline, render_html as rh  # noqa: E402

CHECKS = collections.OrderedDict([
    ("meta",            ("enforce", "book.json: required fields present and sane")),
    ("markup",          ("enforce", "page files: every [[…]] is a known form, inline tags balanced, no 〓")),
    ("compile",         ("enforce", "compile warnings other than page-break hyphen joins (notes, images, [[cont]], divisions)")),
    ("conservation",    ("enforce", "the words of the page files are in the JSON, and the reading parts in HTML, EPUB and ODT, in order, nothing else")),
    ("stray-markup",    ("enforce", "no markup ([[…]], escaped tags, 〓) shows in the reading editions")),
    ("straight-quotes", ("enforce", "no straight ' or \" in the text")),
    ("spacing",         ("enforce", "modern spacing: no space before ; : ! ? , . or inside quotation marks, no doubled spaces")),
    ("sc-caps",         ("enforce", "text inside <sc> is typed in lower case with real capitals, not in capitals")),
    ("heading-caps",    ("enforce", "headings, chapter titles and captions are in upper and lower case, not all capitals")),
    ("links",           ("enforce", "every link inside the book's web pages and EPUB has a target")),
    ("wellformed",      ("enforce", "HTML pages, EPUB documents and ODT XML parse")),
    ("nav",             ("enforce", "contents: at least one reading division; each has a title and text")),
    ("epubcheck",       ("enforce", "epubcheck: 0 fatals / 0 errors / 0 warnings")),
    ("odt",             ("enforce", "LibreOffice opens the ODT and converts it to PDF")),
    ("audit",           ("enforce", "book.json records the re-transcription check of this version, every error found fixed")),
    ("hyphen-joins",    ("observe", "page-break hyphen joins (hyphen removed) that the book does not settle: read the list once")),
    ("joins",           ("observe", "page joins: missing [[cont]]")),
    ("folios",          ("observe", "printed page numbers that break the sequence")),
    ("leaves",          ("enforce", "no leaf without a page file between the first and the last page file (a draft refused or lost); leaves IA hides do not count")),
    ("quote-balance",   ("observe", "paragraphs with a closing double quote and no opening one, or the reverse at the paragraph end")),
    ("image-splits",    ("enforce", "a paragraph cut in two by a picture: text before it unclosed, text after it in lower case (no [[cont]] after the caption)")),
    ("image-splits-open", ("observe", "a picture after text that ends without a stop (a comma, a hyphen, a word such as “for”), whatever follows: a sentence split before a capital, a dash or a quotation? (review after 250 books)")),
    ("contents",        ("observe", "entries of the printed contents with no matching heading")),
    ("site-text",       ("enforce", "book.json text shown on the site (titles, summary, notes, contents entries): no straight ' or \"")),
    ("copyright-note",  ("observe", "a JATSI book with someone known to have died after 1955, and no note on the copyright term (notes/jatsi.md)")),
    ("site-tags",       ("observe", "book.json text shown on the site: no markup (<i>, [[…]]): the site shows it as typed")),
    ("note-tail",       ("observe", "text after a page's notes that is not a note (a table or paragraph of a note set as body text)")),
    ("caption-tail",    ("observe", "a short line after a picture's caption (a cross-reference, “To face p. N”): part of the caption, or left out?")),
    ("image-before-heading", ("observe", "a picture above a # heading on the same page (not an ornament): it falls into the division before; move it after the heading?")),
    ("openings",        ("observe", "chapter openings typed in a style unlike the book's other chapters (full capitals or small capitals): look at each on the scan")),
    ("verse-joins",     ("observe", "verse continued at a page top ([[cont]]): stanza lengths on both sides, to compare on the scan")),
    ("cover",           ("enforce", "images/cover.jpg (or .png) exists: the front cover if its title is readable, otherwise the title page")),
    ("accents",         ("observe", "words the book spells with different accents (or with and without): look at each group on the scan")),
    ("misprints",       ("observe", "common words with a turned or wrong letter (tbe, aud, iu, conld …) not marked [[corr]]: look at each on the scan")),
    ("rare-forms",      ("observe", "words found once or twice in all the books, a confusable letter (n/u, b/h, c/e, l/i, t/f) away from a common word: look at each on the scan")),
    ("title-page",      ("observe", "the reading editions do not begin with the book's title page (divisions: kind \"titlepage\")")),
    ("serial-commas",   ("observe", "book.json text of ours with a list that may lack the comma before its last and/or (style.md §Site text)")),
    ("line-breaks",     ("observe", "a paragraph line that ends without a stop, followed on the next line by one that starts in lower case: a stray line break splitting a paragraph?")),
    ("lines-above-heading", ("observe", "a picture above a line of text above a chapter heading, after a left-out division: the picture is in no edition")),
    ("omitted-edges",   ("observe", "the edges of a division left out of the reading editions: lines above its # heading on its first page (they end the division before), and # headings after the start of advertisements, index or back matter with no divisions entry (each becomes a reading chapter)")),
    ("running-heads",   ("observe", "a heading at a page top that repeats a heading of the page before: a running head typed as a heading?")),
    ("doubled-words",   ("observe", "a word repeated with nothing between (“of of”), on a page or across a page join: a printer's doubling to mark [[corr]], or a misreading")),
    ("image-titles",    ("observe", "a picture whose description names a lettered title or caption but which has no [[caption]] line: is the title in the crop, and in the text?")),
    ("invisible",       ("observe", "invisible characters in the page files (soft hyphen U+00AD, zero-width spaces and joiners, BOM, other format or control characters): a model's line-end hyphen or a pasted character?")),
    ("closed-compounds", ("observe", "a word typed closed up (“sightseeing”) that the same book also has with a hyphen (“sight-seeing”): a line-end hyphen of a compound dropped by the models? Look at each on the scan")),
    ("after-block",     ("observe", "a paragraph after </verse> or </blockquote> that starts in lower case without [[cont]]: the sentence runs on after the quotation (flush left in print)?")),
    ("italic-figures",  ("observe", "an ordinal or size typed wholly in italics (<i>26th</i>, <i>8vo</i>): the print usually sets the figures upright and only the letters italic; look at each on the scan")),
    ("missing-stop",    ("observe", "a sentence-opening word (The, He, His, It, There …) after a lower-case word with no stop between: look at each on the scan")),
    ("toc-titles",      ("observe", "a chapter with a `title` in book.json and a printed summary, in a book whose contents show summaries (\"toc\": {\"subtitles\": \"all\"}): its entry has no summary; drop the title or give a toc_title")),
    ("two-subtitles",   ("observe", "a chapter with two or more summary paragraphs and no `toc_title`: its contents entry shows only the first")),
    ("images",          ("enforce", "image files not used by any page")),
    ("hidden-leaves",   ("observe", "book.json source has no \"hidden_leaves\": copy the list from prep_pages.py's leaves.json (an empty list if none), or links to the scan can be a page off")),
    ("source",          ("enforce", "source.json: the Drive cache of the page images is recorded")),
])
INLINE_TAGS = inline.INLINE
PAGE_TAG = re.compile(r'</?(?:%s|blockquote|verse)>|<pref(?: to="\w+")?>|</pref>' % "|".join(INLINE_TAGS))


def squash(s):
    s = s.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[\s\-­]+", "", s)


# ---------------------------------------------------------------- text streams

SIDE = re.compile(r"\s*\[\[side(?: date)?:\s*([^\[\]]*?)\s*\]\]\s*")


def page_streams(pages, captions=None, sides=None, streams=None):
    """(main, notes) text of the page files, markup removed. With `captions` (a list), the captions of images
    are collected there instead of in main: the compiler may move an image (a plate inside a paragraph that
    runs over the page goes after the paragraph; the frontispiece goes to the start of the reading text)."""
    main, notes = [], []
    after_image = False          # as the compiler: a caption belongs to an image only directly after it
    prev_caption = False
    for leaf, text in pages:
        for ln in text.splitlines():
            s = ln.strip()
            if re.match(r"\[\[image:", s):
                after_image, prev_caption = True, False
                continue
            if not s or re.fullmatch(r"\[\[(page [^\]]*|blank)\]\]", s):
                continue
            is_caption = s.startswith("[[caption]]") and after_image
            more_lines = is_caption and prev_caption       # a second line of the same caption (compile_book)
            after_image = prev_caption = is_caption
            if s == "[[break]]" or re.fullmatch(r"</?(blockquote|verse)>", s):
                continue
            tgt = captions if is_caption and captions is not None else main
            if s.startswith("[[stream]]"):          # a second stream (compile_book.split_streams): its own division(s)
                s = s[10:].strip()
                tgt = streams if streams is not None else main
            m = re.match(r"\[\[fn ([^\]]+)\]\]\s*(.*)", s)
            if m:
                tgt, s = notes, m.group(2)
            s = re.sub(r"\[\[corr [^|\]]*\|([^\]]*)\]\]", r"\1", s)
            s = re.sub(r"\[\[supplied ([^\]]*)\]\]", r"\1", s).replace("[[gap]]", "[…]")
            if sides is not None:                       # side-notes apart: the JSON keeps them out of plain text
                sides += [re.sub(r"<[^<>]+>", "", x) for x in SIDE.findall(s)]
            s = SIDE.sub(" ", s)
            s = re.sub(r"\[\[fnref [^\]]+\]\]", "", s)
            s = re.sub(r"\[\[(cont|right|center|subtitle|caption)\]\]", "", s)
            s = PAGE_TAG.sub("", s)
            if s.startswith("|") and s.endswith("|"):
                if re.fullmatch(r"\|[-| :]+\|", s):
                    continue
                s = s.replace("|", " ")
            s = re.sub(r"^#{1,3} ", "", s)
            if more_lines and tgt is captions and captions:
                captions[-1] += " " + s
                continue
            tgt.append(s)
    return " ".join(main), " ".join(notes)


def json_streams(book, reading_only=False, captions=None, sides=None, streams=None):
    """With `captions` (a list), image captions are collected there instead of in main (see page_streams);
    with `sides`, the side-notes are collected there (plain text leaves them out)."""
    main, notes = [], []
    for d in book["divisions"]:
        if reading_only and not d.get("reading"):
            continue
        for b in d["blocks"]:
            tgt = captions if captions is not None and b.get("type") == "image" else main
            if streams is not None and d.get("stream"):
                tgt = streams
            tgt += [inline.plain(s) for s in rh.strings(b)]
            if sides is not None:
                sides += [x for s in rh.strings(b) for x in inline.sides(s)]
        notes += [inline.plain(n["text"]) for n in d["notes"]]
    return " ".join(main), " ".join(notes)


def html_datelines(x):
    """The dating side-notes shown as lines of their own (render_html: <p class="dateline">), as text."""
    return [html_text(m) for m in re.findall(r'<p class="dateline">(.*?)</p>', x, flags=re.S)]


def html_text(x):
    x = re.sub(r'<p class="dateline">.*?</p>', " ", x, flags=re.S)     # compared apart (html_datelines)
    x = re.sub(r'<a class="pb"[^>]*>.*?</a>|<span class="pb"[^>]*>.*?</span>', "", x, flags=re.S)
    x = re.sub(r'<a class="note(?:ref|back)"[^>]*>.*?</a>|<span class="noteback">.*?</span>', "", x, flags=re.S)
    x = re.sub(r"</(p|h\d|td|figcaption|span)>|<br/>", " ", x)
    return inline.html.unescape(re.sub(r"<[^>]+>", "", x))


def html_streams(docs):
    """docs = list of body strings of the reading divisions (web article or EPUB section)."""
    main, notes = [], []
    for x in docs:
        a, sep, b = x.partition('<section class="notes"')
        main.append(html_text(a))
        if sep:
            notes.append(html_text("<" + b))
    return " ".join(main), " ".join(notes)


T = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
SKIP_STYLES = {"Title", "Subtitle", "Author", "Imprint", "Edition_20_Note", "Section_20_Break", "VerseEnd",
               # the title of a section made for this edition (render_html.split_division): not book text; it
               # stands outside <article> on the web and outside <section> in the EPUB
               "Added_20_Heading",
               # the generated contents list after the title page (render_odt.contents): not book text
               "Contents_20_Heading", "Contents_20_1", "Contents_20_2", "Contents_20_3",
               # dating side-notes shown as lines of their own: compared apart (odt_datelines)
               "Dateline"}


def odt_streams(data):
    z = zipfile.ZipFile(data)
    root = ET.fromstring(z.read("content.xml"))
    body = root.find(".//{urn:oasis:names:tc:opendocument:xmlns:office:1.0}text")
    main, notes = [], []

    def text_of(el, with_notes=False):
        out = [el.text or ""]
        for c in el:
            if c.tag.endswith("}frame") or c.tag == T + "note-ref":
                pass                     # images; a second mark for a note (cross-reference)
            elif c.tag == T + "note":
                nb = c.find(T + "note-body")
                notes.append(" ".join(text_of(p) for p in nb))
            elif c.tag == T + "s":
                out.append(" " * int(c.get(T + "c", "1")))
            else:
                out.append(text_of(c))
            out.append(c.tail or "")
        return "".join(out)

    def walk(el):
        for c in el:
            if c.tag in (T + "p", T + "h"):
                if c.get(T + "style-name") in SKIP_STYLES:
                    continue
                main.append(text_of(c))
            else:
                walk(c)
    walk(body)
    return " ".join(main), " ".join(notes)


def odt_datelines(data):
    """The text of the ODT's Dateline paragraphs (dating side-notes, render_odt), in order."""
    root = ET.fromstring(zipfile.ZipFile(data).read("content.xml"))
    return ["".join(p.itertext()) for p in root.iter(T + "p") if p.get(T + "style-name") == "Dateline"]


def json_datelines(book):
    """The dating side-notes that open paragraphs of the reading divisions (shown by the editions), as plain text."""
    return [inline.plain(x) for d in rh.reading_divisions(book) for b in d["blocks"] if b.get("type") == "paragraph"
            for x in inline.datelines(b["text"])[0]]


def caption_key(c):
    """The order in which captions are compared (the compiler moves some images, so captions are compared as a
    sorted list): by their squashed text without tags or case, so that a straight apostrophe or a leading <sc>
    does not sort a caption elsewhere and raise a false item (*A Woman’s Trip to Alaska*, 2026-11-20)."""
    return squash(re.sub(r"<[^>]*>", "", c)).lower()


def compare(a, b, label, limit=12):
    a, b = squash(a), squash(b)
    if a == b:
        return []
    items = []
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False) if len(a) + len(b) < 60000 else None
    if sm is None:
        # long texts: cut the common start and end; if what is left is short, list every difference in it
        n = min(len(a), len(b))
        i = next((k for k in range(n) if a[k] != b[k]), n)
        e = next((k for k in range(n - i) if a[len(a) - 1 - k] != b[len(b) - 1 - k]), n - i)
        ma, mb = a[max(0, i - 30):len(a) - e], b[max(0, i - 30):len(b) - e]
        if len(ma) + len(mb) < 60000:
            return compare(ma, mb, label, limit) if ma != mb else []
        return [f"{label}: texts differ from character {i}: …{a[max(0, i - 30):i + 30]}… / …{b[max(0, i - 30):i + 30]}…"]
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            items.append(f"{label}: {op} …{a[max(0, i1 - 20):i1]}[{a[i1:i2][:60]}]→[{b[j1:j2][:60]}]{a[i2:i2 + 20]}…")
            if len(items) >= limit:
                break
    return items


# ---------------------------------------------------------------- checks on the page files

def check_markup(pages):
    items = []
    for leaf, text in pages:
        lines = text.splitlines()
        if not lines or not re.fullmatch(r"\[\[page [^\]]*\]\]", lines[0].strip()):
            items.append(f"{leaf}: first line is not [[page N]]")
        for ln in lines:
            if re.search(r"\S\s*\[\[side date:", ln) and not re.match(r"\s*(\[\[side date:[^\[\]]*\]\]\s*)+\[\[side date:", ln):
                items.append(f"{leaf}: [[side date: …]] not at the start of a paragraph (the editions show it only there): {ln.strip()[:70]!r}")
            rest = compile_book.MARK.sub("", ln)
            if "[[" in rest or "]]" in rest:
                items.append(f"{leaf}: unknown or broken [[…]]: {ln.strip()[:70]!r}")
            if "〓" in ln:
                items.append(f"{leaf}: illegible mark 〓: {ln.strip()[:70]!r}")
            body = PAGE_TAG.sub("", re.sub(r"\[\[corr [^\]]*\]\]", "", ln))
            if re.search(r"</?[A-Za-z][^<>]{0,30}>", body):
                items.append(f"{leaf}: unknown tag: {ln.strip()[:70]!r}")
            for m in re.finditer(r"<sc>(.*?)</sc>", ln):
                pass
            ln = re.sub(r"^\s*\[\[stream\]\]\s*", "", ln)     # a second stream's line may start with a heading
            if re.search(r"(?<!^)(?<!\|)\s#{1,3} \w", ln) and not ln.lstrip().startswith("#"):
                items.append(f"{leaf}: '#' inside a line (heading not on its own line?): {ln.strip()[:70]!r}")
        if re.search(r"\[\[(cont|right|center|subtitle|caption)\]\]\s*$", text, flags=re.M):
            items.append(f"{leaf}: a marker with no text after it")
    return items


def check_invisible(pages):
    """Format (Cf), control (Cc), private-use (Co) and odd space (Zs) characters: none belongs in a page file.
    *The Antipodes and Round the World* v2 (2026-12-05): a judge returned “Mac\u00adDonnell” with a soft hyphen."""
    items = []
    for leaf, text in pages:
        for i, ch in enumerate(text):
            if ch in " \n\t":
                continue
            if unicodedata.category(ch) in ("Cf", "Cc", "Co", "Zs"):
                name = unicodedata.name(ch, "U+%04X" % ord(ch))
                items.append(f"{leaf}: {name} (U+{ord(ch):04X}) in …{text[max(0, i - 20):i + 20]!r}…")
    return items


def check_closed_compounds(pages):
    """*From Hong-Kong to the Himalayas* (2026-12-07): the re-transcription check found “sightseeing” where the print
    has “sight-|seeing” at a line end and the book prints “sight-seeing” in mid-line; a sweep found two more
    (by-gone, sun-stroke) in 15 such words. Lists each closed occurrence (lower case) of a word that the book
    hyphenates at least as often as it closes up."""
    def plain(t):
        t = re.sub(r"\[\[(?:image|caption)[^\]]*\]\]", " ", t)
        t = re.sub(r"\[\[corr ([^|\]]*)\|[^\]]*\]\]", r"\1", t)
        return re.sub(r"<[^>]+>", "", t)
    hyph, closed = collections.Counter(), collections.Counter()
    texts = [(leaf, plain(text)) for leaf, text in pages]
    for _, t in texts:
        for m in re.finditer(r"(?<![-\w])([a-z]{2,})-([a-z]{2,})(?![-\w])", t):
            hyph[m.group(1) + m.group(2)] += 1
    for _, t in texts:
        for m in re.finditer(r"(?<![-\w])([a-z]{5,})(?![-\w])", t):
            if m.group(1) in hyph:
                closed[m.group(1)] += 1
    items = []
    for leaf, t in texts:
        for m in re.finditer(r"(?<![-\w])([a-z]{5,})(?![-\w])", t):
            w = m.group(1)
            if w in hyph and hyph[w] >= closed[w]:
                items.append(f"{leaf}: “{w}” (the book also has it hyphenated, {hyph[w]}×)")
    return items


def check_after_block(pages):
    """A sentence that runs on after a verse or quotation is a paragraph marked `[[cont]]` (page-markup.md); the
    spot-reads of the books 181–188 found 8, 10 and 25 such paragraphs unmarked (review of 2026-12-07)."""
    items, after = [], False
    for leaf, text in pages:
        for ln in text.splitlines():
            s = ln.strip()
            if not s or re.fullmatch(r"\[\[page [^\]]*\]\]", s):
                continue
            if after and re.match(r"[a-z]", s):
                items.append(f"{leaf}: {s[:60]!r}")
            after = s in ("</verse>", "</blockquote>")
    return items


def check_sc(pages):
    items = []
    for leaf, text in pages:
        for m in re.finditer(r"<sc>(.*?)</sc>", text):
            t = re.sub(r"<[^>]+>", "", m.group(1))
            letters = [c for c in t if c.isalpha()]
            if len(letters) > 1 and all(c.isupper() for c in letters):
                items.append(f"{leaf}: <sc>{t[:40]}</sc>")
    return items


def check_heading_caps(pages):
    items = []
    for leaf, text in pages:
        for ln in text.splitlines():
            m = re.match(r"\s*(?:#{1,3} |\[\[(?:subtitle|caption)\]\])(.*)", ln)
            if not m:
                continue
            t = re.sub(r"<[^>]+>|\[\[[^\]]*\]\]", "", m.group(1))
            words = [w for w in re.findall(r"[A-Za-z]{2,}", t) if not re.fullmatch(r"[IVXLCDM]+", w)]
            if words and all(w.isupper() for w in words) and sum(len(w) for w in words) > 3:
                items.append(f"{leaf}: {ln.strip()[:60]!r}")
    return items


def check_running_heads(pages, divisions=()):
    """A heading at the top of a page (the first line after [[page N]]) whose text is also a heading on the page
    before: the running head of a contents or other continued division typed as a heading (*Fair Lusitania*,
    2026-11-27: “# Contents.” on the contents' later pages, by the corrections pass, agreed by the judge).
    Advertisements, index and back matter are not looked at (their headings repeat by design)."""
    stop = min((d["at"] for d in divisions if d.get("kind") in ("advertisements", "index", "back")), default=None)
    def key(ln):
        m = re.match(r"\s*#{1,3} (.*)", ln)
        if not m:
            return None
        k = re.sub(r"[^\w]+", " ", re.sub(r"<[^>]+>|\[\[[^\]]*\]\]", "", m.group(1))).strip().lower()
        return k if len(k) >= 3 and not re.fullmatch(r"[ivxlcdm\d ]+", k) else None
    prev, items = (None, set()), []
    for leaf, text in pages:
        if stop and leaf >= stop:
            break
        lines = [ln for ln in text.splitlines() if ln.strip() and not re.match(r"\[\[page [^\]]*\]\]\s*$", ln.strip())]
        top = key(lines[0]) if lines else None
        if top and top in prev[1]:
            items.append(f"{leaf}: {lines[0].strip()[:60]!r} at the page top, also a heading on {prev[0]}: a running head?")
        prev = (leaf, {k for k in map(key, lines) if k})
    return items


def check_lines_above_heading(pages, divisions=()):
    """A picture above a line of text above the first `#` heading of a reading division, after a left-out one, ends
    that division and is in no edition (*Japanese Life in Town and Country*, 2026-12-24: the head-piece of Chapter
    I, above the book’s title repeated there). The repeated title alone is left out on purpose and not listed."""
    def omitted(d):
        return d.get("reading") is False or (d.get("kind") in compile_book.NOT_READING and d.get("reading") is not True)
    entries = {(d["at"], d.get("n", 1)): d for d in divisions if d.get("at")}
    items, before = [], False           # is the division in hand left out?
    for leaf, text in pages:
        lines = [ln.strip() for ln in text.splitlines()]
        heads = [i for i, ln in enumerate(lines) if ln.startswith("# ")]
        if not heads:
            if (leaf, 1) in entries:
                before = omitted(entries[(leaf, 1)])
            continue
        above = [ln for ln in lines[:heads[0]]
                 if ln and not ln.startswith(("[[page ", "[[caption]]", "[[blank]]", "[[cont]]"))]
        pic = next((i for i, ln in enumerate(above) if ln.startswith("[[image:")), None)
        first = entries.get((leaf, 1))
        if (before and pic is not None and any(not ln.startswith("[[image:") for ln in above[pic:])
                and not (first and omitted(first))):
            items.append(f"{leaf}: a picture and a line of text above the heading, after a left-out division: in no "
                         "edition; move the picture below the line")
        for k in range(1, len(heads) + 1):
            d = entries.get((leaf, k))
            before = bool(d) and omitted(d)
    return items


def check_omitted_edges(pages, divisions=(), ornaments=(), frontispiece=()):
    """The edges of a division left out of the reading editions, where the rendered looks kept finding faults
    (review after 125 books): (a) lines above the first `#` heading on the page where such a division starts end
    the division before — a catalogue's address and date printed above its title showed at the end of the last
    chapter (*Letters from Jamaica*, *A Picnic Party*), a head-piece above a left-out running title was lost
    (*Across Central America*); (b) every `#` heading after the start of advertisements, index or back matter
    opens a new division, a reading chapter unless it has its own `divisions` entry (*In the Canaries with a
    Camera*, *A Summer Tour in Finland*: catalogue parts became chapter pages); (c) a picture, not an ornament,
    inside a `front` division after the title page (the book's title printed above Chapter I) is in no edition;
    (d) a picture on a later leaf of a left-out division after the title page (a folding map bound after the list
    of illustrations: *Clark*, *Whittingham*, *Wanderings in a Wild Country*, 2026-11-29) is in no edition unless
    `frontispiece` moves it; a plate bound after the index is such a leaf too (*A Summer Ride through Western Tibet*,
    2026-12-16: the folding map), but not a picture in the publishers' advertisements."""
    def omitted(d):
        return d.get("reading") is False or (d.get("kind") in compile_book.NOT_READING and d.get("reading") is not True)
    entries = {(d["at"], d.get("n", 1)): d for d in divisions if d.get("at")}
    tails = sorted(d["at"] for d in divisions if d.get("at") and d.get("kind") in ("advertisements", "index", "back")
                   and d.get("reading") is not True)
    ats = sorted({d["at"] for d in divisions if d.get("at")})
    def in_tail(leaf):
        for s in tails:
            nxt = next((a for a in ats if a > s), None)
            if s <= leaf and (nxt is None or leaf < nxt):
                return s
        return None
    title_at = min((d["at"] for d in divisions if d.get("at") and d.get("kind") == "titlepage"), default=None)
    items, prev_omitted, in_front = [], True, False     # matter before the first heading is not read
    if isinstance(frontispiece, str):
        frontispiece = [frontispiece]
    cur = (False, None)                                 # (d): is the division in hand left out, and its first leaf
    for leaf, text in pages:
        lines = text.splitlines()
        heads = [i for i, ln in enumerate(lines) if ln.startswith("# ")]
        if not heads and (leaf, 1) in entries:          # a division with no heading (a title page, a map)
            d = entries[(leaf, 1)]
            cur = (omitted(d) and d.get("kind") not in ("advertisements", "back"), leaf)
        # a leaf with nothing but pictures and their captions: a plate, not a page of the list it is bound in
        plate = not any(ln.strip() and not re.match(r"\[\[(page [^\]]*|image:.*|caption.*|blank)\]?\]?", ln.strip())
                        and not ln.strip().startswith(("[[image:", "[[caption]]")) for ln in lines)
        k, n = 0, 0
        for ln in lines:
            if ln.startswith("# "):
                k += 1
                d = entries.get((leaf, k))
                cur = (bool(d) and omitted(d) and d.get("kind") not in ("advertisements", "back"), leaf)
            elif ln.strip().startswith("[[image:"):
                n += 1
                pid = f"{leaf}-{n}"
                if (plate and cur[0] and cur[1] and leaf > cur[1] and title_at and leaf > title_at
                        and pid not in ornaments and pid not in frontispiece):
                    items.append(f"{leaf}: picture {pid} on a leaf bound inside the left-out division that starts on "
                                 f"{cur[1]}: in no edition; give it a reading division or list it in `frontispiece`")
        # (c) a picture inside a `front` division after the title page (a head-title above Chapter I) is lost
        # from every edition (*Untrodden Paths in Roumania*, 2026-11-29); an ornament there opens the next division.
        # Only on the heading's own leaf: a plate on a later leaf of the division is (d) above (*Polar Gleams*).
        k, n, in_front = 0, 0, False
        for ln in lines:
            if ln.startswith("# "):
                k += 1
                d = entries.get((leaf, k))
                in_front = bool(d and d.get("kind") == "front" and omitted(d) and title_at and leaf > title_at)
            elif ln.strip().startswith("[[image:"):
                n += 1
                if in_front and f"{leaf}-{n}" not in ornaments:
                    items.append(f"{leaf}: picture {leaf}-{n} inside the left-out division {lines[heads[k - 1]][:40]!r}: "
                                 "lost from the editions; put it after the next heading (and its [[subtitle]] lines)")
        for k, i in enumerate(heads, 1):
            d = entries.get((leaf, k))
            om = omitted(d) if d else False
            if k == 1 and d and om and not prev_omitted:
                above, n = [], 0
                for ln in lines[:i]:
                    s = ln.strip()
                    if s.startswith("[[image:"):
                        n += 1
                        if f"{leaf}-{n}" in ornaments:      # an ornament opens the division below it (compile_book)
                            continue
                    if s and not re.match(r"\[\[page [^\]]*\]\]\s*$", s) and not s.startswith("[[caption]]"):
                        above.append(s)
                if above:
                    items.append(f"{leaf}: {len(above)} line(s) above {lines[i][:40]!r} end the reading division before: {above[0][:50]!r}")
            if d is None:
                s = in_tail(leaf)
                if s:
                    items.append(f"{leaf}: {lines[i][:50]!r} inside the matter left out from {s} has no divisions entry: a reading chapter")
                    om = False
            prev_omitted = om
    # (e) running text inside a `front` division after the title page is in no edition: a head-title entry at a
    # chapter's page took the whole chapter with it (*Athos*, 2026-12-23)
    at, words = None, 0
    def over():
        if at and words > FRONT_WORDS:
            items.append(f"{at}: {words} words in the left-out front division that starts here: in no edition; "
                         "is a chapter's own divisions entry or heading missing?")
    for leaf, text in pages:
        lines = text.splitlines()
        def begin(d):
            nonlocal at, words
            over()
            front = bool(d and d.get("kind") == "front" and omitted(d) and title_at and leaf > title_at)
            at, words = (leaf if front else None), 0
        if (leaf, 1) in entries and not any(ln.startswith("# ") for ln in lines):
            begin(entries[(leaf, 1)])
        k = 0
        for ln in lines:
            if ln.startswith("# "):
                k += 1
                begin(entries.get((leaf, k)))
            elif at and not ln.startswith("[["):
                words += len(ln.split())
    over()
    return items


FRONT_WORDS = 150       # a half-title, an epigraph or a head-title is shorter than this


def check_folios(pages):
    items, prev = [], None
    for leaf, text in pages:
        m = re.match(r"\[\[page (\d+)\]\]", text)
        if not m:
            continue
        n = int(m.group(1))
        if prev is not None and not (prev[1] < n <= prev[1] + 6):
            items.append(f"{leaf}: page {n} after page {prev[1]} ({prev[0]})")
        prev = (leaf, n)
    return items


def check_hidden_leaves(source):
    """source.hidden_leaves decides which IA viewer page each scan link opens; it must be stated, even if empty."""
    if source.get("items"):
        return [f"item {i.get('ia_identifier')}: no hidden_leaves" for i in source["items"] if "hidden_leaves" not in i]
    return [] if "hidden_leaves" in source else ["book.json source: no hidden_leaves"]


def check_leaves(pages, hidden=(), items=None):
    """Leaves missing from the run of page files: the folios check cannot see a gap of a few pages.
    Leaves IA's viewer hides (book.json source.hidden_leaves: colour cards, tissue guards) are not missing.
    Anything else left out on purpose (an IA card) is waived in book.json with the reason.
    `items` (compile_book.scan_items) for a book from several IA items: each item's run is checked apart."""
    nums = sorted(int(re.findall(r"\d+", leaf)[-1]) for leaf, _ in pages)
    if not items:
        items = [(0, None, [int(h) for h in hidden])]
    out = []
    for k, (first, _, hid) in enumerate(sorted(items)):
        end = sorted(items)[k + 1][0] if k + 1 < len(items) else float("inf")
        run = [n for n in nums if first <= n < end]
        have = set(run) | {first + h for h in hid}
        out += [f"p{n:04d}: no page file" for n in range(run[0], run[-1] + 1) if n not in have] if run else []
    return out


def first_text(text):
    for ln in text.splitlines():
        s = ln.strip()
        if s and not re.fullmatch(r"\[\[(page [^\]]*|blank)\]\]", s) and not re.fullmatch(r"<(blockquote|verse)>", s):
            return s
    return ""


def last_text(text):
    for ln in reversed(text.splitlines()):
        s = ln.strip()
        if s and not s.startswith("[[fn ") and not re.fullmatch(r"</(blockquote|verse)>", s):
            return s
    return ""


WORD = r"[^\W\d_]+"


def word_forms(pages):
    """How the book prints its words: whole, hyphenated, and the first parts of hyphenated words (lower case)."""
    whole, hyph, first = collections.Counter(), collections.Counter(), collections.Counter()
    for _, t in pages:
        t = re.sub(r"<[^>]+>|\[\[[^\]]*\]\]", " ", t).rstrip()
        t = re.sub(rf"{WORD}-$", " ", t)                       # the broken word at the foot of the page
        for w in re.findall(rf"{WORD}(?:-{WORD})*", t):
            w = w.lower()
            if "-" in w:
                hyph[w] += 1
                first[w.split("-")[0]] += 1
            else:
                whole[w] += 1
    return whole, hyph, first


def base_form(w):
    return "".join(c for c in unicodedata.normalize("NFD", w) if not unicodedata.combining(c))


def check_accents(pages, limit=6):
    """Words printed with accents that the page files spell in more than one way (different accents, or with and
    without): *Land of the North Wind* had 23 such groups and 35 pages wrong, read by drafts, verifier and judge
    alike (2026-11-20). One item a group, with the leaves of each form, for a look on the scan."""
    forms = collections.defaultdict(lambda: collections.defaultdict(list))
    for leaf, t in pages:
        t = re.sub(r"<[^>]+>|\[\[(?!corr )[^\]]*\]\]", " ", t)
        t = re.sub(r"\[\[corr [^|\]]*\|([^\]]*)\]\]", r"\1", t)
        for w in re.findall(WORD, t):
            b = base_form(w).lower()
            forms[b][w.lower()].append(leaf)
    items = []
    for b, f in sorted(forms.items()):
        if len(f) > 1 and any(base_form(w) != w for w in f):
            items.append(f"{b}: " + "; ".join(f"{w} ({', '.join(sorted(set(ls))[:limit])}{'…' if len(set(ls)) > limit else ''})"
                                               for w, ls in sorted(f.items())))
    return items


# Common English words with a turned, wrong-fount or broken letter, as printed or as misread. None is an English
# word. Reported by a reader (*Trans-Caspia* “ean”, issue #100, 2026-11-21); the sweep that followed found six more
# in four published books (five printed, one a misreading), none listed by any stage of the pipeline.
MISPRINTS = {
    "tbe", "tlie", "thc", "tbat", "tliat", "wbich", "wliich", "wben", "tben", "aud", "aiid", "iu", "ean",
    "conld", "wonld", "shonld", "bnt", "uot", "fiom", "frorn", "rnore", "liave", "liis", "witli", "wbo", "wliat",
    "tbis", "tliis", "tbey", "tliey", "tbere", "tliere", "tbeir", "tlieir", "witb", "mncb", "mnch", "verv",
    "aaid", "beeu", "tbem", "tliem", "ouly", "anv", "bave",
    "iustead", "wc", "ofl",                 # *The Bridal and the Bridle* (2026-11-22): found by the spot-read only
    "th",                                   # “depôt of th Pacific” (*Cordillera and Pampa*, a reader, issue #169)
    "wth", "yokohoma",                      # *Highways and Byeways* (2026-12-22): copied faithfully by every stage
}


# A letter exactly three times in a row (“villlages”, a reader, issue #589, 2026-12-29: 42 printed in 34 books, none
# marked). Four or more is a sound written out (“Khhhhh”); roman numerals (“XVIIIth”) are not words.
TRIPLED = re.compile(r"(?i)([^\W\d_])(?<!\1\1)\1\1(?!\1)")
ROMAN_WORD = re.compile(r"(?i)[ivxlcdm]+(th|st|nd|rd|[a-h])?")


def check_misprints(pages):
    """Every word of `MISPRINTS` in the text outside [[corr]]: a misprint the book prints (mark it [[corr]]) or a
    misreading (fix it). The readers copy a printed turned letter faithfully and the judge never sees it."""
    out = []
    for leaf, t in pages:
        t = re.sub(r"\[\[corr [^\]]*\]\]|\[\[[^\]]*\]\]", " ", t)
        t = re.sub(r"<[^>]+>", "", t)                 # M<sc>c</sc>L<sc>ean</sc> is one word
        for m in re.finditer(WORD, t):
            w = m.group(0)
            if w.lower() == "th" and (re.search(r"\d\s*$", t[:m.start()]) or t[m.end():m.end() + 1] in ("’", "'")):
                continue                                # 4<sup>th</sup>, “5 th”; dialect “th’”
            tripled = TRIPLED.search(w) and not ROMAN_WORD.fullmatch(w)
            if tripled or w.lower() in MISPRINTS and w != "Aud":      # Aud the Deeply Wealthy (*By Fell and Fjord*)
                out.append(f"{leaf}: “{m.group(0)}” in …{t[max(0, m.start() - 25):m.end() + 25].strip()}…")
    return out


STARTERS = ("The", "He", "His", "She", "We", "They", "It", "But", "This", "There", "Our", "Then", "When", "After")
# “of His mercy”, “that He has”: a capital pronoun after such a word is the divine one, not a new sentence.
DIVINE_AFTER = {"of", "to", "in", "on", "by", "at", "as", "with", "into", "unto", "upon", "that", "which", "whereby",
                "where", "here", "are", "beneath", "behold", "led", "for", "from", "whom", "and"}
MISSING_STOP = re.compile(r"\b([a-z]{2,})\s+(" + "|".join(STARTERS) + r")\s+([a-z]+)")


def check_missing_stop(pages):
    """A lower-case word followed by a sentence-opening word with no punctuation between, in prose outside verse,
    tables, headings, italics and markup: a full stop left out in print (mark it [[corr]]) or lost in reading.
    *The Golden Dagon* p. 7 “privation His orders” (a reader, issue #117, 2026-11-21). Divine pronouns (“that He
    has”) are listed too: they are looked at and passed."""
    out = []
    for leaf, t in pages:
        t = re.sub(r"<verse>.*?</verse>", "\n", t, flags=re.S)
        t = re.sub(r"<i>.*?</i>", " ; ", t, flags=re.S)
        # a proclamation writes Our and We with capitals throughout: three on a page are the royal plural, not stops
        royal = sum(m.group(2) in ("Our", "We") for m in MISSING_STOP.finditer(t)) >= 3
        for line in t.splitlines():
            if line.lstrip().startswith(("|", "#")):
                continue
            line = re.sub(r"\[\[corr [^\]]*\]\]", " ; ", line)
            line = re.sub(r"\[\[image:[^\]]*\]\]|\[\[side(?: date)?:[^\]]*\]\]", " ; ", line)
            line = re.sub(r"\[\[[^\]]*\]\]", " ", line)
            line = re.sub(r"<[^>]+>", "", line)
            for m in MISSING_STOP.finditer(line):
                if m.group(2) in ("He", "His") and m.group(1) in DIVINE_AFTER:
                    continue
                if royal and m.group(2) in ("Our", "We"):
                    continue
                out.append(f"{leaf}: “{m.group(1)} {m.group(2)}” in …{line[max(0, m.start() - 25):m.end() + 10].strip()}…")
    return out


DOUBLE_OK = {("had", "had"), ("that", "that")}
DOUBLED = re.compile(r"\b(" + WORD + r")(?=(?:[ \t]+|[ \t]*\n[ \t]*)(" + WORD + r")\b)")   # overlapping pairs


def _doubled_plain(t):
    """Prose of a page for the doubled-word list: verse, tables, headings, [[corr]], markup and tags taken out."""
    t = re.sub(r"<verse>.*?</verse>", "\n\n", t, flags=re.S)
    t = "\n".join(l for l in t.split("\n") if not l.lstrip().startswith(("|", "#")))
    t = re.sub(r"\[\[corr [^\]]*\]\]|\[\[image:[^\]]*\]\]|\[\[side(?: date)?:[^\]]*\]\]|\[\[page [^\]]*\]\]", " ; ", t)
    t = re.sub(r"<i>.*?</i>", " ; ", t, flags=re.S)
    t = re.sub(r"\[\[[^\]]*\]\]", "", t)
    return re.sub(r"<[^>]+>", "", t)


ITALIC_FIGURES = re.compile(r"<i>(\d+(?:st|nd|rd|th|d|vo|to|mo))</i>")


def check_italic_figures(pages):
    """An ordinal or a book size typed wholly in italics (“<i>26th</i>”, “<i>8vo</i>”), where the print sets the figures
    upright and only the letters in italics: the transcription rules say so, yet *Letters from Egypt and Syria* had 8 of
    41 typed wholly italic, 3 of them found by its re-transcription check (review after 215 books, 2026-12-12)."""
    out = []
    for leaf, t in pages:
        for m in ITALIC_FIGURES.finditer(t):
            out.append(f"{leaf}: “{m.group(1)}” in …{' '.join(t[max(0, m.start() - 30):m.end() + 15].split())}…")
    return out


def check_doubled_words(pages):
    """A word repeated with nothing between (“of | of” across a line end), in prose, or across a page join made by
    [[cont]]: every stage copies it and no other check lists it (*A Journey to Marocco*: seven, found by a
    spot-read's sweep, 2026-11-28). “had had” and “that that” are good English and not listed."""
    out, last = [], ""
    for leaf, t in pages:
        plain = _doubled_plain(t)
        def found(m, text):
            a, b = m.group(1), m.group(2)
            if a.lower() != b.lower() or (a.lower(), b.lower()) in DOUBLE_OK:
                return
            out.append(f"{leaf}: “{a} {b}” in …{' '.join(text[max(0, m.start() - 25):m.end() + 15].split())}…")
        for m in DOUBLED.finditer(plain):
            found(m, plain)
        body = t.lstrip()
        if body.startswith("[[page"):
            body = body.split("\n", 1)[1].lstrip() if "\n" in body else ""
        if body.startswith("[[cont]]") and last:
            first = re.match(r"\s*(" + WORD + r")", _doubled_plain(body))
            prev = re.search(r"(" + WORD + r")\s*$", last)
            if first and prev:
                joined = prev.group(1) + " " + first.group(1)
                m = DOUBLED.match(joined)
                if m:
                    found(m, joined)
        last = plain.rstrip() if plain.strip() else last
    return out


CONFUSABLE = [("n", "u"), ("u", "n"), ("h", "b"), ("b", "h"), ("e", "c"), ("c", "e"), ("i", "l"), ("t", "f")]


def _plain_words(pages):
    """(leaf, word) for each lower-case word outside italics, notes markup and [[corr]], leaving out the first word
    of a page that continues the last (it may be the end of a hyphenated word) and a word ending in a hyphen."""
    for leaf, t in pages:
        t = re.sub(r"\[\[corr [^\]]*\]\]|\[\[side(?: date)?:[^\]]*\]\]|<i>.*?</i>", " ", t, flags=re.S)
        t = re.sub(r"\[\[cont\]\]\s*\S*", " ", t)
        t = re.sub(r"\[\[[^\]]*\]\]", " ", t)
        t = re.sub(r"<[^>]+>", "", t)
        t = re.sub(r"[^\W\d_]+-\s*$", " ", t)
        for w in re.findall(WORD, t):
            if w.islower():
                yield leaf, w


def corpus_counts(root=None):
    """Lower-case word counts over every published book's page files (the collection is the dictionary)."""
    root = root or os.path.join(os.path.dirname(HERE), "books")
    cnt = collections.Counter()
    for d in sorted(glob.glob(os.path.join(root, "*", "pages"))):
        pages = [(os.path.basename(f)[:-4], open(f, encoding="utf-8").read()) for f in sorted(glob.glob(os.path.join(d, "p*.txt")))]
        cnt.update(w for _, w in _plain_words(pages))
    return cnt


def check_rare_forms(pages, corpus, rare=2, common=40):
    """Words of this book seen at most `rare` times in the whole collection (with this book) that become a word seen
    `common` times or more when one confusable letter is changed: “hnndred”, “numher”, “entranee”, “wili”. The review
    after forty books found 15 such printed misprints (and 2 misreadings) in 11 published books, unmarked; about one
    item in five was real (the rest names, dialect, foreign words)."""
    own = collections.Counter(w for _, w in _plain_words(pages))
    total = corpus + own if corpus is not None else own
    out, seen = [], set()
    for leaf, w in _plain_words(pages):
        if w in seen or total[w] > rare or len(w) < 3:
            continue
        for a, b in CONFUSABLE:
            hits = [w[:m.start()] + b + w[m.end():] for m in re.finditer(a, w)]
            best = max(hits, key=lambda v: total[v], default=None)
            if best and total[best] >= common:
                seen.add(w)
                out.append(f"{leaf}: “{w}” — “{best}” is common ({total[best]})")
                break
        else:
            # a letter dropped or two letters transposed (“vegtables”, “Christain”): words seen once in the whole
            # collection, five letters or more (review after fifty-five books: 11 misprints of *Scouting for
            # Stanley* found only by the spot-read; 228 items in 55 books, about four a book)
            if total[w] > 1 or len(w) < 5 or not w.isalpha():
                continue
            best = max(_letter_edits(w), key=lambda v: total[v])
            if total[best] >= common:
                seen.add(w)
                out.append(f"{leaf}: “{w}” — “{best}” is common ({total[best]}; a letter dropped or transposed?)")
    return out


def _letter_edits(w):
    """Words one dropped letter or one transposition of neighbouring letters away from w."""
    for i in range(len(w) - 1):
        if w[i] != w[i + 1]:
            yield w[:i] + w[i + 1] + w[i] + w[i + 2:]
    for i in range(len(w) + 1):
        for c in "abcdefghijklmnopqrstuvwxyz":
            yield w[:i] + c + w[i:]


def triage_hyphen_joins(items, pages):
    """The hyphen-join look list without the joins that give a word the book itself prints whole elsewhere
    (reviewed 2026-11-19: about three in four items of five books, none of them a compound to keep). A join
    whose hyphenated form, or whose first part with a hyphen (snow-, counter-), the book prints elsewhere is
    marked as a candidate for keep_hyphens; the rest are listed as before."""
    whole, hyph, first = word_forms(pages)
    out, attested = [], 0
    for it in items:
        m = re.search(r"…(.*)\|(.*)… \(hyphen removed", it)
        a = m and re.search(rf"({WORD})-$", re.sub(r"<[^>]+>", "", m.group(1)))
        b = m and re.match(rf"({WORD})", re.sub(r"<[^>]+>|⟦[^⟧]*⟧", "", m.group(2)))
        if not (a and b):
            out.append(it)
            continue
        x, y = a.group(1).lower(), b.group(1).lower()
        if hyph[f"{x}-{y}"]:
            out.append(f"{it} — the book prints “{x}-{y}” elsewhere: keep_hyphens?")
        elif whole[x + y]:
            attested += 1
        elif len(x) >= 4 and first[x]:
            out.append(f"{it} — the book hyphenates other “{x}-” words: keep_hyphens?")
        else:
            out.append(it)
    if attested:
        out.append(f"(and {attested} joins giving a word the book prints whole elsewhere: not listed)")
    return out


def check_note_tail(pages):
    """Lines after a page's first `[[fn` that are not notes. A note printed with a table or a second paragraph was
    typed with them on lines of their own; the compiler took them for body text, so they showed in the chapter
    and broke the sentence continued on the next page (*My Life in Mongolia and Siberia* p. viii, review 2026-11-20)."""
    out = []
    for leaf, text in pages:
        seen = False
        for ln in text.splitlines():
            s = ln.strip()
            if s.startswith("[[fn") and not s.startswith("[[fnref"):
                seen = True
            elif seen and s:
                out.append(f"{leaf}: after the notes: {s[:60]!r}")
                break
    return out


def check_caption_tail(pages):
    """A short line straight after a `[[caption]]` (a `[[right]]` or `[[center]]` line, or under 40 letters of text):
    a cross-reference ("[See page 107.") or "To face p. N" typed as a paragraph of its own. Set apart, it took the
    next page's `[[cont]]` text with it, right-aligned under the picture (*Uganda for a Holiday*, 3 plates;
    *Argentine Plains*, 26 lines): it belongs in the caption line, or is left out ("To face")."""
    out = []
    for leaf, text in pages:
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        for a, b in zip(lines, lines[1:]):
            if not a.startswith("[[caption]]") or b.startswith(("[[image", "[[caption", "[[page", "#", "[[fn", "<")):
                continue
            plain = re.sub(r"\[\[[^\]]*\]\]|<[^>]+>", "", b).strip()
            if b.startswith(("[[right]]", "[[center]]")) or len(plain) < 40:
                out.append(f"{leaf}: after the caption: {b[:60]!r}")
    return out


IMAGE_TITLE = re.compile(r"\b(?:hand-lettered|lettered|titled|with the (?:title|caption|words))\b", re.I)


def check_image_titles(pages):
    """A `[[image: …]]` whose description says the picture carries a lettered title or caption ("hand-lettered title
    “A Leper”") and no `[[caption]]` line after it: the draft took the title for part of the drawing, the crop left it
    out, and it was in no edition (*To the Golden East*, 9 of 32 pen sketches, caught by the rendered look; review
    after 140 books). Give it a `[[caption]]`, or confirm that the title is inside the crop and says nothing more."""
    out = []
    for leaf, text in pages:
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        for i, ln in enumerate(lines):
            m = re.match(r"\[\[image:(.*)\]\]$", ln)
            if not m or not IMAGE_TITLE.search(m.group(1)):
                continue
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if not nxt.startswith("[[caption]]"):
                out.append(f"{leaf}: {m.group(1).strip()[:70]!r}")
    return out


def check_two_subtitles(divisions):
    """A chapter that prints a title line above its summary gets two [[subtitle]] paragraphs, and only the first
    reaches the contents entry (*Wanderings in a Wild Country* 2026-11-29, *A Naturalist in the Guianas* 2026-12-26)."""
    items = []
    for d in divisions:
        if d.get("kind") != "chapter" or d.get("toc_title"):
            continue
        n = sum(1 for b in d.get("blocks", []) if b.get("role") == "subtitle")
        if n > 1:
            items.append(f"{d.get('first_leaf')}: {n} summary paragraphs, the contents entry shows the first")
    return items


def check_toc_titles(cfg, divisions):
    """With "toc": {"subtitles": "all"} the compiler adds a chapter's summary to its contents entry only when it takes
    the title from the heading; a `title` given in book.json leaves that entry without its summary, unlike the others
    (*Sea Nile*, Chapter I, and Haigh, all thirteen chapters, 2026-12-22: both caught by the rendered look)."""
    if (cfg.get("toc") or {}).get("subtitles") != "all":
        return []
    given = {(d.get("at"), d.get("n", 1)) for d in cfg.get("divisions") or [] if d.get("title") and not d.get("toc_title")}
    firsts = {leaf for leaf, _ in given}
    out = []
    for d in divisions:
        if (d.get("kind") == "chapter" and not d.get("toc_title") and d.get("first_leaf") in firsts
                and any(b.get("role") == "subtitle" for b in d.get("blocks") or [])):
            out.append(f"{d['first_leaf']}: {d.get('title')!r} has a summary that its contents entry does not show")
    return out


def check_line_breaks(pages):
    """Two text lines in a row (no blank line between) outside verse, quotations and tables, the first ending without a
    stop and the second starting in lower case: the compiler makes each line a paragraph, so a stray line break splits
    a paragraph in two (*Five Months in Labrador* p0029, “two or / three half naked beings”: caught by the rendered look,
    2026-11-27; review after 105 books)."""
    out = []
    for leaf, text in pages:
        block = False
        prev = None
        for ln in text.splitlines():
            s = ln.strip()
            if re.match(r"</?(verse|blockquote)>", s):
                block = not s.startswith("</") if s in ("<verse>", "<blockquote>", "</verse>", "</blockquote>") else block
                prev = None
                continue
            if block or not s or s.startswith(("|", "#", "[[")) and not s.startswith("[[cont]]"):
                prev = None
                continue
            body = re.sub(r"^\[\[cont\]\]", "", s)
            plain = re.sub(r"\[\[[^\]]*\]\]|<[^>]+>", "", body).strip()
            if prev is not None and plain[:1].islower() and not re.search(r"[.!?:;”’\")\]—-]$", prev):
                out.append(f"{leaf}: …{prev[-30:]!r} / {plain[:30]!r}…")
            prev = plain
    return out


def check_image_before_heading(pages, ornaments=()):
    """A picture printed above a chapter's title on the same page: its `[[image:]]` line stands before the `#` line,
    so the compiler puts it at the end of the division before (or leaves it out with the contents), not at the head
    of the chapter (*Present-Day Japan*, six chapters: caught only by the rendered look). Ornaments (head-pieces)
    open the division and are not listed."""
    out = []
    for leaf, text in pages:
        lines = text.splitlines()
        h = next((i for i, ln in enumerate(lines) if ln.startswith("# ")), None)
        if h is None:
            continue
        k = 0
        for ln in lines[:h]:
            if ln.startswith("[[image:"):
                k += 1
                if f"{leaf}-{k}" not in ornaments:
                    out.append(f"{leaf}: picture {leaf}-{k} above {lines[h][:40]!r}")
    return out


def _opening_style(par):
    """'sc' for `T<sc>he</sc>` or `I <sc>had</sc>`, 'caps' for `THE` or `A VISIT`, None otherwise."""
    if re.match(r"^[“‘\"']?[A-Z]{0,2}\s?<sc>", par) or "<sc>" in par[:16]:
        return "sc"
    words = re.sub(r"<[^>]+>", "", par).lstrip("“‘\"'").split()
    w = [re.sub(r"[^A-Za-z]", "", x) for x in words[:2]]
    if w and len(w[0]) >= 2 and w[0].isupper():
        return "caps"
    if len(w) == 2 and len(w[0]) == 1 and w[0].isupper() and len(w[1]) >= 2 and w[1].isupper():
        return "caps"
    if w and w[0][:1].isupper():
        return "plain"
    return None


def check_openings(pages):
    """The first paragraph after each `#` heading begins in full capitals ("THE road") or in small capitals
    ("T<sc>he</sc> road"); a book prints them all one way, and drafts type some the other way (*Mexican Trails*: 2 of
    25; *Japan As We Saw It*: 5 of 18, 2026-11-26), or plainly (“To one who”, *Travels of a Naturalist*, 2 of 22,
    2026-12-07: found by the rendered look). Lists the openings in the minority style, to look at on the scan."""
    found = []
    for leaf, text in pages:
        lines = text.splitlines()
        for i, ln in enumerate(lines):
            if not ln.startswith("# "):
                continue
            for x in lines[i + 1:]:
                if not x.strip() or x.startswith("[[subtitle]]") or x.startswith("[[image:") or x.startswith("[[caption]]"):
                    continue
                if x.startswith("#") or x.startswith("[[") or x.startswith("<"):
                    break
                st = _opening_style(x)
                if st == "plain" and not re.match(r"#\s+(chapter\b|[IVXLC]+\.?\s*$)", ln, flags=re.I):
                    st = None          # a plain opening counts only after a chapter heading (not an index, a list)
                if st:
                    found.append((leaf, st, x[:40]))
                break
    styles = collections.Counter(s for _, s, _ in found)
    if len(styles) < 2:
        return []
    major = styles.most_common(1)[0][0]
    if major == "plain":
        return []          # a book that opens its chapters plainly: the odd styled opening is usually as printed
    name = {"sc": "small capitals", "caps": "full capitals", "plain": "plain type (no small or full capitals)"}
    return [f"{leaf}: opening in {name[s]} ({x!r}); most chapters open in {name[major]}"
            for leaf, s, x in found if s != major]


def _verse_stanzas(text, first):
    """Line counts of the stanzas of the first (first=True) or last <verse> block of a page."""
    blocks = re.findall(r"<verse>\n?(.*?)\n?</verse>", text, flags=re.S)
    if not blocks:
        return []
    b = blocks[0] if first else blocks[-1]
    return [len([x for x in st.splitlines() if x.strip()]) for st in re.split(r"\n\s*\n", b) if st.strip()]


def check_verse_joins(pages):
    """Every verse block at a page top that begins with [[cont]]: it joins the first stanza of this page to the
    last stanza of the page before. Drafts put [[cont]] there when a stanza had ended at the page foot, so two
    stanzas ran together (*Twelve Years in Canterbury*: 6 of 13; only the rendered look saw it). The item gives
    the line counts of the two stanzas (and of the stanzas round them): compare them and the rhymes on the scan."""
    out = []
    for (l0, t0), (l1, t1) in zip(pages, pages[1:]):
        body = re.sub(r"^\s*(\[\[page [^\]]*\]\]\s*)?", "", t1)
        if not re.match(r"<verse>\s*\[\[cont\]\]", body):
            continue
        before, here = _verse_stanzas(t0, first=False), _verse_stanzas(t1, first=True)
        out.append(f"{l1}: verse continued from {l0}: stanzas before {before[-3:]} | here {here[:3]} (a stanza ending at the page foot needs no [[cont]])")
    return out


def check_joins(pages):
    items = []
    for (l0, t0), (l1, t1) in zip(pages, pages[1:]):
        a, b = last_text(t0), first_text(t1)
        if not a or not b or a.startswith(("#", "[[image", "[[caption", "|")) or b.startswith(("#", "[[image", "|")):
            continue
        pa = re.sub(r"<[^>]+>|\[\[[^\]]*\]\]", "", a).strip()
        pb = re.sub(r"<[^>]+>|\[\[[^\]]*\]\]", "", b).strip()
        cont = b.startswith("[[cont]]")
        closed = bool(re.search(r"[.?!][”’\")\]]*$", pa))
        # "[[cont]] after a closed sentence" was dropped at the review of 2026-11-20: 65 alarms in ten books, 0 real.
        if not cont and (pa.endswith("-") or (not closed and pb[:1].islower())):
            items.append(f"{l1}: no [[cont]] but the page before ends …{pa[-25:]!r} and this one starts {pb[:25]!r}")
    return items


# ---------------------------------------------------------------- checks on what was built

def check_text(streams):
    stray, straight, spacing = [], [], []
    for label, text in streams:
        for m in re.finditer(r"\[\[|\]\]|</?(?:i|b|sc|sup|sub|pref|blockquote|verse|pb|corr|noteref|pageref|side|supplied|gap)\b|〓|[⟦⟧]|&(?:lt|gt|amp);", text):
            stray.append(f"{label}: …{text[max(0, m.start() - 30):m.end() + 30]!r}…")
        for m in re.finditer(r"['\"]", text):
            straight.append(f"{label}: …{text[max(0, m.start() - 25):m.end() + 25]!r}…")
        for m in re.finditer(r"\w [;:!?,](?!\S*[;:!?,.]{2})|(?<=\w) \.(?= |$)(?! \. )|[“‘] +\w|\w[,.;:!?]? +[”](?=[\s,.;:!?]|$)|\S  +\S", text):
            ctxt = text[max(0, m.start() - 25):m.end() + 25]
            if re.search(r"\. \. \.|\.\.\.", ctxt) and m.group(0).strip() in (".", " ."):
                continue
            spacing.append(f"{label}: …{ctxt!r}…")
    return stray[:40], straight[:40], spacing[:60]


def spacing_items(book):
    """Spacing is judged block by block on the JSON (the joins between blocks are not text)."""
    items = []
    for d in book["divisions"]:
        for b in d["blocks"] + d["notes"]:
            for s in rh.strings(b):
                t = inline.plain(s)
                items += [f"{b['leaf']}: {i[6:]}" for i in check_text([("x", t)])[2]]
                if t != t.strip():
                    items.append(f"{b['leaf']}: space at the start or end of a block: {t[:40]!r}")
    return items[:80]


def check_quote_balance(book):
    items = []
    for d in book["divisions"]:
        if not d.get("reading"):
            continue
        for b in d["blocks"]:
            if b["type"] != "paragraph":
                continue
            t = inline.plain(b["text"])
            depth = 0
            for c in t:
                if c == "“":
                    depth += 1
                elif c == "”":
                    depth -= 1
                    if depth < 0:
                        break
            if depth < 0:
                items.append(f"{b['leaf']}: closing ” with no opening “: {t[:60]!r}")
            elif depth > 1:
                items.append(f"{b['leaf']}: {depth} quotations left open: {t[:60]!r}")
    return items


def check_image_splits(book):
    """Review 2026-11-20 (*South by West* v1: four paragraphs split mid-sentence by an engraving)."""
    items = []
    for d in book["divisions"]:
        if not d.get("reading") or d.get("kind") == "titlepage":   # a title page's lines are not sentences
            continue
        last, pic = None, False   # the last paragraph; whether only pictures have stood since it
        for b in d["blocks"]:
            if b["type"] == "paragraph":
                t = inline.plain(b["text"]).strip()
                if pic and last is not None and t[:1].islower() and not re.search(r"[.?!:;—][”’\")\]]*$", last):
                    items.append(f"{b['leaf']}: …{last[-25:]!r} | picture | {t[:25]!r}")
                last, pic = t, False
            elif b["type"] == "image":
                pic = True
            else:
                last, pic = None, False
    return items


def check_image_splits_open(book):
    """Review after 250 books: sentences split by a picture where the second half starts with a capital, a dash or a
    quotation mark (*To the River Plate and Back* p0283 “Argentina”, *A Tea Planter’s Life* “Buddha”, *By Fell and
    Fjord* “Easterlings”), which `image-splits` (lower case only) passes. Not listed: text ending in a stop, colon or
    bracket (a figure “like this:” or a subtitle), a chapter opening in capitals after the picture, and what
    `image-splits` already lists."""
    items = []
    for d in book["divisions"]:
        if not d.get("reading") or d.get("kind") == "titlepage":
            continue
        last, pic = None, False
        for b in d["blocks"]:
            if b["type"] == "paragraph":
                t = inline.plain(b["text"]).strip()
                prev = re.sub(r"\d+$", "", last or "")
                if (pic and last is not None and t
                        and not re.search(r"[.?!—…:)][”’\")\]]*$", prev)
                        and not (t[:1].islower() and not prev.endswith(";"))
                        and not re.match(r"([A-Z][A-Z’'-]+|[AI] [A-Z]{2,})\b", t)):
                    items.append(f"{b['leaf']}: …{last[-30:]!r} | picture | {t[:25]!r}")
                last, pic = t, False
            elif b["type"] == "image":
                pic = True
            else:
                last, pic = None, False
    return items


def norm_title(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def check_contents(book):
    cont = [d for d in book["divisions"] if d["kind"] == "contents"]
    if not cont:
        return []
    heads = set()
    for d in book["divisions"]:
        heads.add(norm_title(d["title"]))
        for b in d["blocks"]:
            if b["type"] == "heading" or b.get("role") == "subtitle":
                heads.add(norm_title(inline.plain(b["text"])))
    blob = " | ".join(sorted(heads))
    items = []
    for d in cont:
        for b in d["blocks"]:
            for s in rh.strings(b):
                t = norm_title(re.sub(r"[\d ivxlc.]+$", "", inline.plain(s).strip(), flags=re.I))
                t = re.sub(r"^(chapter|chap|part|book|letter) [ivxlc\d]+ ?", "", t)
                if len(t) < 6 or t in ("contents", "page"):
                    continue
                key = " ".join(t.split()[:5])
                if key not in blob:
                    items.append(f"{b['leaf']}: {inline.plain(s).strip()[:70]!r}")
    return items


def check_links(out_dir, slug, epub_bytes):
    items = []
    bdir = os.path.join(out_dir, "books", slug)
    docs = {f: open(os.path.join(bdir, f), encoding="utf-8").read() for f in os.listdir(bdir) if f.endswith(".html")}
    z = zipfile.ZipFile(epub_bytes)
    edocs = {os.path.basename(n): z.read(n).decode("utf-8") for n in z.namelist() if n.endswith(".xhtml")}
    for label, group, base in (("web", docs, bdir), ("epub", edocs, None)):
        ids = {f: set(re.findall(r' id="([^"]+)"', x)) for f, x in group.items()}
        for f, x in group.items():
            for dup in {i for i in re.findall(r' id="([^"]+)"', x) if re.findall(r' id="([^"]+)"', x).count(i) > 1}:
                items.append(f"{label} {f}: id {dup!r} used twice")
            for href in re.findall(r' href="([^"]+)"', x):
                if re.match(r"[a-z]+:", href) or href.startswith("../"):
                    continue
                path, _, frag = href.partition("#")
                tgt = path or f
                if tgt in group:
                    if frag and frag not in ids[tgt]:
                        items.append(f"{label} {f}: link to missing anchor {href!r}")
                elif base is None or not os.path.exists(os.path.join(base, tgt)):
                    items.append(f"{label} {f}: link to missing file {href!r}")
            for src in re.findall(r' src="([^"]+)"', x):
                if label == "web" and not src.startswith(("http", "../")) and not os.path.exists(os.path.join(base, src)):
                    items.append(f"{label} {f}: missing image {src!r}")
    return items


def check_wellformed(out_dir, slug, epub_bytes, odt_bytes):
    items = []
    bdir = os.path.join(out_dir, "books", slug)
    for f in sorted(os.listdir(bdir)):
        if f.endswith(".html"):
            x = open(os.path.join(bdir, f), encoding="utf-8").read().replace("<!DOCTYPE html>", "", 1)
            try:
                ET.fromstring(x)
            except ET.ParseError as e:
                items.append(f"web {f}: {e}")
    for label, data in (("epub", epub_bytes), ("odt", odt_bytes)):
        z = zipfile.ZipFile(data)
        if z.testzip():
            items.append(f"{label}: damaged zip")
        if z.infolist()[0].filename != "mimetype" or z.infolist()[0].compress_type != zipfile.ZIP_STORED:
            items.append(f"{label}: mimetype is not the first, uncompressed entry")
        for n in z.namelist():
            if n.endswith((".xhtml", ".xml", ".opf")):
                try:
                    ET.fromstring(re.sub(rb"<!DOCTYPE html>", b"", z.read(n), count=1))
                except ET.ParseError as e:
                    items.append(f"{label} {n}: {e}")
    return items


def site_text_fields(cfg):
    """(where, text) for every book.json field the site shows as written: titles, summary, notes, contents entries."""
    fields = []
    for k in ("title", "subtitle", "short_title", "summary", "notes_on_text", "omitted_from_reading", "edition_statement"):
        v = cfg.get(k)
        for x in (v if isinstance(v, list) else [v] if v else []):
            fields.append((k, x))
    for d in cfg.get("divisions", []):
        for k in ("title", "toc_title"):
            if d.get(k):
                fields.append((f"divisions {d.get('at')} {k}", d[k]))
    for e in cfg.get("toc_entries", []):
        if e.get("title"):
            fields.append((f"toc_entries {e.get('at')}", e["title"]))
    return fields


def check_site_text(cfg):
    """Straight quotes in the book.json text that the site and the editions show as it is written (the compiler
    curls the quotes of the page files, not these): West Coast of Africa, 2026-11-20."""
    items = []
    for where, x in site_text_fields(cfg):
        for m in re.finditer(r"['\"]", x if isinstance(x, str) else ""):
            items.append(f"book.json {where}: …{x[max(0, m.start() - 30):m.end() + 20]}…")
    return items


def check_copyright_note(cfg, jatsi=None, queue=None):
    """A JATSI book whose author, editor, or illustrator is known to have died after 1955 says so on its page
    (notes/jatsi.md): two went out without the note (*More Queer Things about Japan*, *Where Half the World Is
    Waking Up*, 2026-12-26)."""
    if cfg.get("collection") != "jatsi":
        return []
    def load(name):
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", name), encoding="utf-8") as f:
            return json.load(f)
    jatsi = jatsi if jatsi is not None else load("jatsi.json")
    queue = queue if queue is not None else load("queue.json")
    books = jatsi["books"] if isinstance(jatsi, dict) else jatsi
    dead = {b["n"]: b.get("died_after_1955") for b in books}
    notes = cfg.get("notes_on_text", [])
    notes = [notes] if isinstance(notes, str) else notes
    if any("in copyright" in n for n in notes):
        return []
    return [f"book.json notes_on_text: no note on the copyright term, though {dead[r['jatsi']]}"
            for r in queue["books"] if r.get("slug") == cfg.get("id") and dead.get(r.get("jatsi"))]


def check_site_tags(cfg):
    """Markup in the book.json text the site shows: the site escapes it, so `<i>Casco</i>` in a summary showed its tags
    as text (*From Saranac to the Marquesas*, 2026-11-30, caught by the rendered look). Write the name plain."""
    items = []
    for where, x in site_text_fields(cfg):
        for m in re.finditer(r"</?[A-Za-z][A-Za-z0-9]*(?:\s[^<>]*)?>|\[\[[^\]]*\]\]", x if isinstance(x, str) else ""):
            items.append(f"book.json {where}: …{x[max(0, m.start() - 30):m.end() + 20]}…")
    return items


SERIAL = re.compile(r",\s[^,;:.()—–“”]{1,60}?\s(?:and|or)\s")


def check_serial_commas(cfg):
    """Tom, 2026-11-22: text written for the site has the comma before the last "and" or "or" of a list of three
    or more. Lists every place where a comma is followed, before the next comma or stop, by "and"/"or": most are
    lists; a pair after a comma ("In 1870, he sailed and returned") is not, and is left."""
    items = []
    fields = [(k, x) for k in ("summary", "notes_on_text", "omitted_from_reading")
              for x in (cfg.get(k) if isinstance(cfg.get(k), list) else [cfg.get(k)] if cfg.get(k) else [])]
    fields += [(f"toc_entries {e.get('at')}", e["title"]) for e in cfg.get("toc_entries", []) if e.get("title") and e.get("editor", True)]
    for where, x in fields:
        for m in SERIAL.finditer(x if isinstance(x, str) else ""):
            items.append(f"book.json {where}: …{x[max(0, m.start() - 30):m.end() + 20]}…")
    return items[:40]


def check_title_page(book):
    """Tom, 2026-11-22: the title page is the first page of the reading editions."""
    rd = [d for d in book["divisions"] if d.get("reading")]
    if rd and rd[0]["kind"] != "titlepage":
        return [f"the first division of the reading editions is {rd[0]['kind']} ({rd[0]['first_leaf']}): give the title page "
                'a "divisions" entry of kind "titlepage" (the half-title and what else stands before it stay out)']
    return []


def check_meta(cfg, bookdir):
    items = []
    need = ("id", "version", "date", "title", "authors", "place", "publisher", "year", "regions", "summary", "source", "history")
    for k in need:
        if not cfg.get(k):
            items.append(f"book.json: missing {k!r}")
    if cfg.get("id") != os.path.basename(os.path.normpath(bookdir)):
        items.append(f"book.json: id {cfg.get('id')!r} is not the directory name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(cfg.get("id", ""))):
        items.append("book.json: id must be lower-case words joined by hyphens")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", str(cfg.get("date", ""))):
        items.append("book.json: date must be YYYY-MM-DD")
    if isinstance(cfg.get("year"), int) and cfg["year"] > 1913:
        items.append(f"book.json: year {cfg['year']} is not before 1914")
    if not (cfg.get("source") or {}).get("ia_identifier"):
        items.append("book.json: source.ia_identifier missing")
    if not any(h.get("version") == cfg.get("version") for h in cfg.get("history", [])):
        items.append("book.json: history has no entry for this version")
    for a in cfg.get("authors", []):
        if not a.get("name") or not a.get("sort"):
            items.append("book.json: each author needs name and sort")
    if not isinstance(cfg.get("notes_on_text", []), list):
        # the book page makes one bullet of each entry: a string shows one letter a bullet
        items.append("book.json: notes_on_text must be a list of strings")
    s = cfg.get("summary", "")
    s = " ".join(s) if isinstance(s, list) else s
    if s and not (30 <= len(s.split()) <= 220):
        items.append(f"book.json: summary has {len(s.split())} words (30–220 expected)")
    return items


def run_epubcheck(epub_path, jar):
    r = subprocess.run(["java", "-jar", jar, epub_path], capture_output=True, text=True)
    out = r.stdout + r.stderr
    m = re.search(r"Messages: (\d+) fatals? / (\d+) errors? / (\d+) warnings?", out)
    if m and m.groups() == ("0", "0", "0"):
        return []
    return [ln for ln in out.splitlines() if re.match(r"(FATAL|ERROR|WARNING)", ln)][:30] or [out.strip()[-300:] or "epubcheck gave no result"]


def run_soffice(odt_path, tmp):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe:
        return ["LibreOffice (soffice) is not installed: cannot check the ODT"]
    r = subprocess.run([exe, "--headless", f"-env:UserInstallation=file://{tmp}/lo", "--convert-to", "pdf", "--outdir", tmp, odt_path],
                       capture_output=True, text=True, timeout=600)
    pdf = os.path.join(tmp, os.path.splitext(os.path.basename(odt_path))[0] + ".pdf")
    if not os.path.exists(pdf) or os.path.getsize(pdf) < 2000:
        return [f"LibreOffice did not convert the ODT: {(r.stdout + r.stderr).strip()[-200:]}"]
    return []


# ---------------------------------------------------------------- main

RETRANSCRIPTION_FROM = "2026-12-07"   # the planted-error audit was replaced on 2026-12-06 (Tom; notes/quality.md)


def audit_problems(cfg):
    """book.json "audit": the re-transcription check (tools/quality_audit.py sample --book …) of this version, with
    every error it found fixed. A planted-error record (with "recall") is accepted only from before the change, or
    copied with a "note" for a version whose text was not transcribed again (workflow.md "New version")."""
    a = cfg.get("audit") or {}
    if a.get("version") != cfg.get("version") or not a.get("pages"):
        return ['book.json "audit" must record this version: {"method": "retranscription", "version", "date", "pages", '
                '"words", "differences", "errors", "fixed"} (tools/quality_audit.py report --final)']
    if a.get("method") == "retranscription":
        miss = [k for k in ("words", "differences", "errors", "fixed") if k not in a]
        if miss:
            return ['book.json "audit" lacks ' + ", ".join(miss)]
        if a["fixed"] != a["errors"]:
            return [f'book.json "audit": {a["errors"]} errors found by the re-transcription check, {a["fixed"]} fixed']
        return []
    if "recall" in a and "real_errors" in a and (str(a.get("date", "")) < RETRANSCRIPTION_FROM or a.get("note")):
        return []
    return ['book.json "audit": the planted-error audit was replaced on 2026-12-06: run the re-transcription check '
            '(tools/quality_audit.py, workflow.md §7)']


def run(bookdir, epubcheck=None, skip_epubcheck=False, skip_odt=False, verbose=False):
    bookdir = os.path.normpath(bookdir)
    cfg, pages = compile_book.load(bookdir)
    res = collections.OrderedDict((k, []) for k in CHECKS)
    skipped = []
    tmp = tempfile.mkdtemp(prefix="preflight-")
    try:
        book, warnings = build_site.build_book(tmp, bookdir)
        slug = book["id"]
        bdir = os.path.join(tmp, "books", slug)
        epub_path, odt_path = os.path.join(bdir, slug + ".epub"), os.path.join(bdir, slug + ".odt")
        res["meta"] = check_meta(cfg, bookdir)
        res["site-text"] = check_site_text(cfg)
        res["site-tags"] = check_site_tags(cfg)
        res["copyright-note"] = check_copyright_note(cfg)
        res["serial-commas"] = check_serial_commas(cfg)
        res["markup"] = check_markup(pages)
        res["accents"] = check_accents(pages)
        res["misprints"] = check_misprints(pages)
        res["missing-stop"] = check_missing_stop(pages)
        res["invisible"] = check_invisible(pages)
        res["after-block"] = check_after_block(pages)
        res["closed-compounds"] = check_closed_compounds(pages)
        res["doubled-words"] = check_doubled_words(pages)
        res["italic-figures"] = check_italic_figures(pages)
        pub = os.path.join(os.path.dirname(HERE), "books")
        corpus = corpus_counts(pub)
        if os.path.normpath(os.path.dirname(bookdir)) == os.path.normpath(pub):
            corpus.subtract(w for _, w in _plain_words(pages))   # a published book is not counted twice
        res["rare-forms"] = check_rare_forms(pages, corpus)
        if not any(os.path.exists(os.path.join(bookdir, "images", f)) for f in ("cover.jpg", "cover.png")):
            res["cover"].append("images/cover.jpg is missing (the front cover if the title is clearly readable on it, otherwise the title page)")
        res["sc-caps"] = check_sc(pages)
        res["heading-caps"] = check_heading_caps(pages)
        res["running-heads"] = check_running_heads(pages, cfg.get("divisions") or [])
        res["lines-above-heading"] = check_lines_above_heading(compile_book.apply_leaf_order(pages, cfg.get("leaf_order")),
                                                              cfg.get("divisions") or [])
        res["omitted-edges"] = check_omitted_edges(compile_book.apply_leaf_order(pages, cfg.get("leaf_order")),   # in reading order
                                                   cfg.get("divisions") or [], set(cfg.get("ornaments") or []), cfg.get("frontispiece") or ())
        res["hyphen-joins"] = triage_hyphen_joins([w for w in warnings if w.startswith("hyphen join")], pages)
        res["compile"] = [w for w in warnings if not w.startswith("hyphen join")]
        res["folios"] = check_folios(pages)
        res["leaves"] = check_leaves(pages, items=compile_book.scan_items(cfg.get("source") or {}))
        res["hidden-leaves"] = check_hidden_leaves(cfg.get("source") or {})
        res["joins"] = check_joins(pages)
        res["note-tail"] = check_note_tail(pages)
        res["verse-joins"] = check_verse_joins(pages)
        res["openings"] = check_openings(pages)
        res["caption-tail"] = check_caption_tail(pages)
        res["image-titles"] = check_image_titles(pages)
        res["line-breaks"] = check_line_breaks(pages)
        res["toc-titles"] = check_toc_titles(cfg, book["divisions"])
        res["two-subtitles"] = check_two_subtitles(book["divisions"])
        res["image-before-heading"] = check_image_before_heading(pages, set(cfg.get("ornaments") or []))
        # conservation
        pc, jc = [], []          # image captions apart: the compiler moves some images (see page_streams)
        ps, js = [], []          # side-notes: in the JSON, not in the reading editions
        pst, jst = [], []        # a second stream (compile_book.split_streams): moved after the other divisions
        pm, pn = page_streams(pages, captions=pc, sides=ps, streams=pst)
        jm, jn = json_streams(book, captions=jc, sides=js, streams=jst)
        res["conservation"] += compare(" ".join(pst), " ".join(jst), "pages→JSON second stream")
        res["conservation"] += compare(" ".join(ps), " ".join(js), "pages→JSON side-notes")
        res["conservation"] += compare(pm, jm, "pages→JSON text") + compare(pn, jn, "pages→JSON notes")
        res["conservation"] += compare(" ".join(sorted(pc, key=caption_key)), " ".join(sorted(jc, key=caption_key)), "pages→JSON captions")
        jm, jn = json_streams(book)
        rm, rn = json_streams(book, reading_only=True)
        names = rh.file_names(book, ".html")
        web = []
        for d in rh.reading_divisions(book):
            x = open(os.path.join(bdir, names[d["id"]]), encoding="utf-8").read()
            web.append(re.search(r'<article class="book">(.*)</article>', x, flags=re.S).group(1))
        wm, wn = html_streams(web)
        z = zipfile.ZipFile(epub_path)
        ep = []
        for d in rh.reading_divisions(book):
            x = z.read("OEBPS/text/" + names[d["id"]].replace(".html", ".xhtml")).decode("utf-8")
            ep.append(re.search(r"<section epub:type=[^>]*>(.*)</section>\s*</body>", x, flags=re.S).group(1))
        em, en = html_streams(ep)
        om, on = odt_streams(odt_path)
        res["conservation"] += compare(rm, wm, "JSON→web text") + compare(rn, wn, "JSON→web notes")
        res["conservation"] += compare(rm, em, "JSON→EPUB text") + compare(rn, en, "JSON→EPUB notes")
        res["conservation"] += compare(rm, om, "JSON→ODT text")
        jd = " ".join(json_datelines(book))
        res["conservation"] += compare(jd, " ".join(x for d in web for x in html_datelines(d)), "JSON→web datelines")
        res["conservation"] += compare(jd, " ".join(x for d in ep for x in html_datelines(d)), "JSON→EPUB datelines")
        res["conservation"] += compare(jd, " ".join(odt_datelines(odt_path)), "JSON→ODT datelines")
        if sorted(squash(inline.plain(n["text"])) for d in rh.reading_divisions(book) for n in d["notes"]) != \
                sorted(squash(x) for x in odt_notes(odt_path)):
            res["conservation"].append("JSON→ODT notes: the footnotes of the ODT are not the notes of the JSON")
        res["stray-markup"], res["straight-quotes"], _ = check_text(
            [("text", jm), ("notes", jn), ("web", wm + " " + wn), ("epub", em + " " + en), ("odt", om)])
        # the same item in all formats is one problem: keep the JSON ("text"/"notes") report when it exists
        for k in ("stray-markup", "straight-quotes"):
            base = [i for i in res[k] if i.startswith(("text:", "notes:"))]
            res[k] = base or res[k]
        res["spacing"] = spacing_items(book)
        res["quote-balance"] = check_quote_balance(book)
        res["image-splits"] = check_image_splits(book)
        res["image-splits-open"] = check_image_splits_open(book)
        res["contents"] = check_contents(book)
        res["title-page"] = check_title_page(book)
        res["links"] = check_links(tmp, slug, epub_path)
        res["wellformed"] = check_wellformed(tmp, slug, epub_path, odt_path)
        rd = rh.reading_divisions(book)
        if not rd:
            res["nav"].append("no division is in the reading editions")
        for d in rd:
            if not d["title"] or d["title"].startswith("[Untitled"):
                res["nav"].append(f"{d['id']} ({d['first_leaf']}): no title")
            if not d["blocks"]:
                res["nav"].append(f"{d['id']} ({d['first_leaf']}): empty")
        idir = os.path.join(bookdir, "images")
        if os.path.isdir(idir):
            used = {os.path.basename(b["src"]) for d in book["divisions"] for b in d["blocks"] if b["type"] == "image"} | {"cover.jpg", "cover.png"}
            used |= {os.path.basename(e["src"]) for e in book.get("editor_images", [])}      # render_html.editor_figures
            res["images"] = [f"images/{f} is not used" for f in sorted(os.listdir(idir)) if f not in used]
        res["audit"] += audit_problems(cfg)
        sj = os.path.join(bookdir, "source.json")
        if not os.path.exists(sj):
            res["source"].append("no source.json")
        else:
            src = json.load(open(sj, encoding="utf-8"))
            missing = [p["name"] for p in src.get("parts", []) if not p.get("drive_id")]
            if not src.get("parts") or missing:
                res["source"].append(f"Drive cache incomplete: {len(missing)} parts without a drive_id" if src.get("parts") else "no parts recorded")
        if skip_epubcheck:
            skipped.append("epubcheck")
        else:
            jar = epubcheck or os.environ.get("EPUBCHECK_JAR")
            res["epubcheck"] = run_epubcheck(epub_path, jar) if jar and os.path.exists(jar) else ["epubcheck jar not found (set EPUBCHECK_JAR; tools/setup_env.sh installs it)"]
        if skip_odt:
            skipped.append("odt")
        else:
            res["odt"] = run_soffice(odt_path, tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    waivers = cfg.get("waivers", [])
    used_w = [0] * len(waivers)
    waived = 0
    for k in res:
        keep = []
        for item in res[k]:
            w = next((i for i, w in enumerate(waivers) if w.get("check") == k and w.get("match", "") in item and w.get("why")), None)
            if w is None:
                keep.append(item)
            else:
                used_w[w] += 1
                waived += 1
        res[k] = keep
    lines, fails, observed = [], 0, []
    for k, (mode, what) in CHECKS.items():
        n = len(res[k])
        if k in skipped:
            status = "SKIPPED"
        elif mode == "enforce":
            status = "ok" if n == 0 else f"FAIL ({n})"
            fails += n
        else:
            status = "ok" if n == 0 else f"look ({n})"
            if n:
                observed.append(f"{k} {n}")
        lines.append(f"[{status:>9}] {k}: {what}")
        show = res[k] if (verbose or mode == "enforce") else res[k][:40]
        lines += [f"            - {i}" for i in show]
        if len(show) < n:
            lines.append(f"            … {n - len(show)} more (-v)")
    for i, w in enumerate(waivers):
        if not used_w[i]:
            lines.append(f"[   unused] waiver matches nothing: {w}")
        if not w.get("why"):
            lines.append(f"[  invalid] waiver without a reason: {w}")
    try:
        rev = subprocess.run(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip() or "?"
    except Exception:
        rev = "?"
    verdict = "PASS" if fails == 0 and not skipped else ("FAIL" if fails else "INCOMPLETE")
    stamp = (f"preflight {verdict}: {cfg.get('id')} v{cfg.get('version')} — {fails} to fix, {waived} waived"
             f"{'; skipped: ' + ', '.join(skipped) if skipped else ''}"
             f"{'; to look at: ' + ', '.join(observed) if observed else ''} — tools@{rev} {datetime.date.today().isoformat()}")
    lines.append(stamp)
    return verdict, "\n".join(lines), res


def odt_notes(path):
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read("content.xml"))
    out = []
    for n in root.iter(T + "note"):
        out.append("".join(n.find(T + "note-body").itertext()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bookdir")
    ap.add_argument("--epubcheck")
    ap.add_argument("--skip-epubcheck", action="store_true", help="tests only: the result is then INCOMPLETE, never PASS")
    ap.add_argument("--skip-odt", action="store_true", help="tests only")
    ap.add_argument("--report")
    ap.add_argument("-v", action="store_true")
    a = ap.parse_args()
    verdict, report, _ = run(a.bookdir, a.epubcheck, a.skip_epubcheck, a.skip_odt, a.v)
    print(report)
    if a.report:
        open(a.report, "w", encoding="utf-8").write(report + "\n")
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
