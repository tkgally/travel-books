#!/usr/bin/env python3
"""Sampled re-transcription: how many errors are left in the text (Tom, 2026-12-06; notes/quality.md).

Pages are drawn at random, read again from the page image by a fresh model call that never sees the text,
and compared with the text word by word. Every difference is decided on the scan (the text is wrong, the
re-reading is wrong, or the print cannot settle it). The text's confirmed errors per 1,000 words is the measure.
It replaced the planted-error audit (tools/audit_sample.py), which measured the proofreader, not the text.

Two uses, one procedure:
  audit of published books (every two weeks; the sample kind is still called "weekly")
                                    RUN = data/quality/runs/<date>     (240 pages, stratified; proofreading-only session)
  check of one book before publishing RUN = wip/<slug>/check            (data/quality/config.json book_check_pages)

  quality_audit.py scans  [--images SCRATCH]               scan kind of every published book -> data/quality/scans.json (Drive, once a book)
  quality_audit.py sample RUN [--pages 240] [--seed S]     the weekly sample (strata, seed, page list -> RUN/sample.json)
  quality_audit.py sample RUN --book DIR [--pages N]       pages of one book (default: config book_check_pages)
  quality_audit.py fetch  RUN --images IMG                 page images of a weekly sample from the Drive cache -> IMG/<book>/
  quality_audit.py read   RUN --images IMG [--reader opus] [--workers 6]
                          re-transcribe the sampled pages (ocr_claude.py --halves, prompts/transcribe.md; normalize.py)
                          -> RUN/read/<reader>/<book>/pNNNN.txt. A book check passes --images $B/pages.
  quality_audit.py compare RUN                             every reader's differences from the text -> RUN/spots.jsonl
  quality_audit.py decide RUN --images IMG [--model opus]  one blind call per page: which reading is printed -> RUN/decide/
  quality_audit.py todo   RUN --images IMG [--crops DIR]   spots still to be confirmed on a crop (crop_spot.py) -> RUN/todo.tsv
  quality_audit.py confirm RUN SPOT VERDICT [--printed TEXT] [--kind K] [--by WHO] [--note N]
                          VERDICT: text (the text is wrong) | reread (the re-reading is wrong) | ambiguous
  quality_audit.py report RUN [--final]                    RUN/report.md; --final also: data/quality/audits.jsonl,
                          data/quality/errors.json (errors to apply), config book_check_pages (weekly), or the
                          book.json "audit" record and a line in data/quality/book_checks.jsonl (book check)

What is compared: words, letters, capitals, accents, punctuation (curly quotes as the compiler makes them),
italics and small capitals, paragraph breaks, note marks and note text, hyphens. Not compared: spacing,
headings' level, blockquote/verse/centring markup, picture descriptions, [[cont]], page numbers.
A [[corr printed|corrected]] is compared in its printed form (the re-reader types what is printed).

A difference counts as an error of the text only when confirmed on the scan: by the blind decision with
"high" or "medium" certainty that the text is right (then it is the re-reading's error), otherwise by a look at
a crop (`confirm`). The report refuses --final while any spot is unconfirmed.
"""
import argparse, collections, datetime, difflib, hashlib, json, math, os, random, re, shutil, subprocess, sys, time, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import inline  # noqa: E402
from refusal import is_refusal  # noqa: E402

QDIR = os.path.join(REPO, "data", "quality")
MIN_WORDS = 100          # a page with fewer words is not sampled (title pages, captions, blanks)
WEEKLY_PAGES = 240
MIN_PER_STRATUM = 15
BOOK_PAGES_RANGE = (10, 40)
KINDS = ["misread letters", "wrong word", "capitals", "diacritics", "dropped or added word", "doubled word",
         "dropped or added line", "punctuation", "apostrophe or quotation mark", "hyphenation",
         "italics or small capitals", "paragraph break", "notes", "other"]


# ---------------------------------------------------------------- text -> tokens

WORD = r"[^\W_]+(?:[’'\-][^\W_]+)*"
TOK = re.compile(WORD + r"|\[ref\]|\[note\]|\[gap\]|¶|〓|\S")
STYLE_TAGS = ("i", "sc", "b")


def plain_lines(page_text):
    """Page markup -> the lines that are compared (markup that is not compared taken out)."""
    out = []
    for ln in page_text.splitlines():
        s = ln.strip()
        if not s or re.match(r"\[\[(page|blank|image:|break)", s) or re.fullmatch(r"</?(blockquote|verse)>", s):
            continue
        s = re.sub(r"\[\[corr ([^|\]]*)\|[^\]]*\]\]", r"\1", s)
        s = re.sub(r"\[\[supplied ([^\]]*)\]\]", r"\1", s)
        s = s.replace("[[gap]]", " [gap] ")
        s = re.sub(r"\[\[fnref [^\]]*\]\]", " [ref] ", s)
        s = re.sub(r"^\[\[fn [^\]]*\]\] ?", "[note] ", s)
        s = re.sub(r"\[\[side(?: date)?: ([^\]]*)\]\]", r" \1 ", s)
        s = re.sub(r"\[\[[a-z]+\]\] ?", "", s)                 # cont, subtitle, caption, right, center, stream
        s = re.sub(r"^#{1,3} ", "", s)
        s = re.sub(r"</?pref[^>]*>", "", s)
        s = re.sub(r"</?(sup|sub)>", "", s)
        # small capitals are typed in lower case, so a capital inside them is a full capital: J<sc>ohn</sc> and
        # <sc>John</sc> are the same print typed two ways (the weekly run of 2026-12-20 counted 21 such spots)
        s = re.sub(r"(?<![^\W_])([^\W\d_a-zß-ÿ]+)<sc>(?=[a-zß-ÿ])", r"<sc>\1", s)
        if s.startswith("|"):
            if re.fullmatch(r"[|:\- ]+", s):                  # a table's separator row is markup, not print
                continue
            s = s.replace("|", " ")
        out.append(inline.smart_quotes(s))
    return out


def tokens(page_text):
    """[(text, style)] with '¶' between paragraphs; style is '', 'i', 'sc', 'b' or a '+' join, for words only."""
    out = []
    for n, ln in enumerate(plain_lines(page_text)):
        if n:
            out.append(("¶", ""))
        open_ = []
        for part in re.split(r"(</?(?:i|sc|b)>)", ln):
            m = re.fullmatch(r"<(/?)(i|sc|b)>", part)
            if m:
                if m.group(1):
                    if m.group(2) in open_:
                        open_.remove(m.group(2))
                else:
                    open_.append(m.group(2))
                continue
            style = "+".join(sorted(set(open_)))
            for t in TOK.findall(part):
                word = re.match(r"[^\W_]", t) is not None
                st = style
                if "sc" in open_ and word and not re.search(r"[a-zß-ÿ]", t):   # full capitals: <sc>A</sc> = A
                    st = "+".join(sorted(set(open_) - {"sc"}))
                out.append((t.replace("'", "’") if word else t, st if word else ""))
    return out


def show(toks):
    """Tokens back to readable text, italics and small capitals as tags."""
    s, prev = "", None
    for t, st in toks:
        piece = f"<{st}>{t}</{st}>" if st else t
        nospace = not s or re.fullmatch(r"[,.;:!?)\]’”—…]", t) or (prev and re.fullmatch(r"[(\[‘“—]", prev))
        s += ("" if nospace else " ") + piece
        prev = t
    return re.sub(r"</(i|sc|b)> <\1>", " ", s)


def count_words(page_text):
    return sum(1 for t, _ in tokens(page_text) if re.match(r"[^\W_]", t))


# ---------------------------------------------------------------- kinds of difference

def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


def classify(a, b):
    """A first guess at the kind of a difference between token lists a (text) and b (re-reading)."""
    ta, tb = [t for t, _ in a], [t for t, _ in b]
    if ta == tb:
        return "italics or small capitals"
    allt = ta + tb
    if allt and all(t == "¶" for t in allt):
        return "paragraph break"
    if any(t in ("[ref]", "[note]") for t in allt):
        return "notes"
    isword = lambda t: re.match(r"[^\W_]", t) is not None   # noqa: E731
    wa, wb = [t for t in ta if isword(t)], [t for t in tb if isword(t)]
    if not wa and not wb:
        return "apostrophe or quotation mark" if any(c in "’‘“”\"'" for t in allt for c in t) else "punctuation"
    if "".join(wa).replace("-", "") == "".join(wb).replace("-", "") and ("-" in "".join(ta + tb) or len(wa) != len(wb)):
        return "hyphenation"
    if not wa or not wb:
        extra, other, ctx = (wa, b, a) if wa else (wb, a, b)
        if len(extra) > 6:
            return "dropped or added line"
        return "dropped or added word"
    if wa == wb:
        return "punctuation"
    if strip_accents("".join(wa)) == strip_accents("".join(wb)):
        return "diacritics"
    if "".join(wa).lower() == "".join(wb).lower():
        return "capitals"
    if len(wa) == len(wb) == 1:
        r = difflib.SequenceMatcher(None, wa[0], wb[0]).ratio()
        return "misread letters" if r >= 0.6 else "wrong word"
    if len(wa) != len(wb):
        return "dropped or added word"
    return "other"


def doubled(a_toks, i1, i2, b_toks=None):
    """True if the text's extra word(s) at i1:i2 repeat the word(s) just before or after."""
    seg = [t for t, _ in a_toks[i1:i2]]
    n = len(seg)
    return n > 0 and ([t for t, _ in a_toks[i1 - n:i1]] == seg or [t for t, _ in a_toks[i2:i2 + n]] == seg)


# ---------------------------------------------------------------- comparison

def align(text, reread):
    """Tokens of the text and of a re-reading, and difflib's opcodes between them."""
    a, b = tokens(text), tokens(reread)
    key = lambda ts: [t + ("/" + s if s else "") for t, s in ts]   # noqa: E731
    sm = difflib.SequenceMatcher(None, key(a), key(b), autojunk=False)
    return a, b, sm.get_opcodes(), sm.ratio()


def map_span(ops, i1, i2):
    """The re-reading's span that corresponds to the text's tokens i1:i2."""
    def pos(i, end):
        ins = [o for o in ops if o[0] != "equal" and o[1] == o[2] == i]       # words the re-reading adds at i
        if ins:
            return ins[0][4] if end else ins[0][3]
        for op, a1, a2, b1, b2 in ops:
            if (a1 < i <= a2) if end else (a1 <= i < a2):
                return b1 + (i - a1) if op == "equal" else (b2 if end else b1)
        return ops[-1][4] if ops and end else 0
    j1, j2 = pos(i1, False), pos(i2, True)
    return j1, max(j1, j2)


def diff_pages(text, reread, ctx=6):
    """Differences between the text's page and a re-reading: [{i1, i2, text, reread, before, after, kind}], similarity."""
    a, b, ops, ratio = align(text, reread)
    out = []
    for op, i1, i2, j1, j2 in ops:
        if op == "equal":
            continue
        out.append(spot_of(a, b[j1:j2], i1, i2, ctx))
    return out, ratio


def spot_of(a, bseg, i1, i2, ctx=6):
    kind = classify(a[i1:i2], bseg)
    if kind == "dropped or added word" and not bseg and doubled(a, i1, i2):
        kind = "doubled word"
    return {"i1": i1, "i2": i2, "text": show(a[i1:i2]), "reread": show(bseg),
            "before": show(a[max(0, i1 - ctx):i1]), "after": show(a[i2:i2 + ctx]), "kind": kind}


def page_spots(text, rereads, ctx=6):
    """{reader: re-reading} of one page -> spots: the text's spans where any reader differs, overlapping spans of
    different readers made one (so an error found by two readers is one spot). Each spot has every reader's
    reading of the span ("readings"; equal to the text where that reader agrees) and the readers that differ ("by")."""
    al = {r: align(text, t) for r, t in rereads.items()}
    spans = sorted((i1, i2) for r, (a, b, ops, _) in al.items() for op, i1, i2, j1, j2 in ops if op != "equal")
    merged = []
    for i1, i2 in spans:
        if merged and i1 <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], i2)
        else:
            merged.append([i1, i2])
    out = []
    for i1, i2 in merged:
        sp, readings, by = None, {}, []
        for r, (a, b, ops, _) in sorted(al.items()):
            j1, j2 = map_span(ops, i1, i2)
            readings[r] = show(b[j1:j2])
            if [x for x in b[j1:j2]] != a[i1:i2]:
                by.append(r)
                if sp is None:
                    sp = spot_of(a, b[j1:j2], i1, i2, ctx)
        if sp is None:
            continue
        sp.pop("reread")
        sp.update(readings=readings, by=by)
        out.append(sp)
    return out


# ---------------------------------------------------------------- sampling

def page_files(pages_dir):
    return sorted(f[:-4] for f in os.listdir(pages_dir) if re.fullmatch(r"p\d+[a-z]?\.txt", f))


def text_date(cfg):
    """The date the book's present text was transcribed: its audit's date (re-audited only when re-transcribed)."""
    return (cfg.get("audit") or {}).get("date") or cfg.get("date") or ""


def cached_leaves(bookdir):
    """The leaves whose page image is in the book's Drive cache (source.json parts); None if no parts are recorded."""
    src = load_json(os.path.join(bookdir, "source.json"), {})
    if not src.get("parts"):
        return None
    return {f.rsplit(".", 1)[0] for p in src["parts"] for f in p["files"]}


def corpus(books_dir, scans, skipped=None):
    """Every published text page with MIN_WORDS words and a cached image: [{book, leaf, words, date, scan}].
    Pages whose image is not in the Drive cache cannot be checked: they are counted in `skipped` (book -> pages)."""
    out = []
    for slug in sorted(os.listdir(books_dir)):
        bj = os.path.join(books_dir, slug, "book.json")
        if not os.path.exists(bj):
            continue
        cfg = json.load(open(bj, encoding="utf-8"))
        pd = os.path.join(books_dir, slug, "pages")
        cached = cached_leaves(os.path.join(books_dir, slug))
        for leaf in page_files(pd):
            w = count_words(open(os.path.join(pd, leaf + ".txt"), encoding="utf-8").read())
            if w >= MIN_WORDS and cached is not None and leaf not in cached:
                if skipped is not None:
                    skipped[slug] = skipped.get(slug, 0) + 1
            elif w >= MIN_WORDS:
                out.append({"book": slug, "leaf": leaf, "words": w, "date": text_date(cfg),
                            "scan": (scans.get(slug) or {}).get("kind", "unknown")})
    return out


def periods(pool, n=3):
    """Cut the books, in the order their text was made, into n runs of about equal words: the first date of each."""
    bydate = collections.OrderedDict()
    for p in sorted(pool, key=lambda p: (p["date"], p["book"])):
        bydate[p["date"]] = bydate.get(p["date"], 0) + p["words"]
    total, acc, cuts = sum(bydate.values()), 0, [min(bydate) if bydate else ""]
    for d, w in bydate.items():
        if len(cuts) < n and acc >= total * len(cuts) / n:
            cuts.append(d)
        acc += w
    return cuts


def period_of(date, cuts):
    k = 0
    for i, c in enumerate(cuts):
        if date >= c:
            k = i
    return f"P{k + 1} ({cuts[k]}–)"


def allocate(sizes, n, floor=MIN_PER_STRATUM):
    """Pages per stratum: proportional to words, at least `floor` (or all the stratum has), summing to n."""
    total = sum(w for w, _ in sizes.values())
    alloc = {h: min(npages, max(floor, round(n * w / total))) for h, (w, npages) in sizes.items()}
    keys = sorted(sizes, key=lambda h: -sizes[h][0])
    while sum(alloc.values()) > n:
        h = max((h for h in keys if alloc[h] > min(floor, sizes[h][1])), key=lambda h: alloc[h] / sizes[h][0])
        alloc[h] -= 1
    while sum(alloc.values()) < n:
        cand = [h for h in keys if alloc[h] < sizes[h][1]]
        if not cand:
            break
        h = min(cand, key=lambda h: alloc[h] / sizes[h][0])
        alloc[h] += 1
    return alloc


def draw(pool, n, seed, cuts=None):
    """The stratified sample: strata = period of the text × scan kind; simple random sampling within each."""
    cuts = cuts or periods(pool)
    strata = collections.defaultdict(list)
    for p in pool:
        strata[period_of(p["date"], cuts) + " / " + p["scan"]].append(p)
    sizes = {h: (sum(p["words"] for p in ps), len(ps)) for h, ps in strata.items()}
    alloc = allocate(sizes, n)
    rng = random.Random(seed)
    pages = []
    for h in sorted(strata):
        ps = sorted(strata[h], key=lambda p: (p["book"], p["leaf"]))
        for p in sorted(rng.sample(ps, alloc[h]), key=lambda p: (p["book"], p["leaf"])):
            pages.append(dict(p, stratum=h))
    return {"strata": {h: {"words": sizes[h][0], "pages": sizes[h][1], "sampled": alloc[h]} for h in sorted(strata)},
            "periods": cuts, "pages": pages}


def seed_of(s):
    return int(hashlib.sha256(str(s).encode()).hexdigest()[:12], 16)


def load_json(p, default):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def save_json(p, d):
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
        f.write("\n")


def config():
    return load_json(os.path.join(QDIR, "config.json"), {"weekly_pages": WEEKLY_PAGES, "book_check_pages": 20, "readers": ["opus"]})


def audits(path=None):
    p = path or os.path.join(QDIR, "audits.jsonl")
    return [json.loads(ln) for ln in open(p, encoding="utf-8") if ln.strip()] if os.path.exists(p) else []



def record_book_check(path, rec):
    """Write the book check's line in book_checks.jsonl, replacing an earlier line for the same book and version:
    a report re-run after a spot's decision is corrected must not leave the first count (*A Summer Ride through
    Western Tibet*, 2026-12-16: a re-reader's error first recorded as the text's kept "errors": 1)."""
    key = (rec["book"], rec["version"])
    keep = [x for x in audits(path) if (x.get("book"), x.get("version")) != key] if os.path.exists(path) else []
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for x in keep + [rec]:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")

def cmd_sample(a):
    sf = os.path.join(a.run, "sample.json")
    if os.path.exists(sf):
        sys.exit(f"{sf} exists: a sample is drawn once (delete the run directory to start again)")
    cfg = config()
    if a.book:
        bdir = os.path.normpath(a.book)
        bcfg = json.load(open(os.path.join(bdir, "book.json"), encoding="utf-8"))
        pd = os.path.join(bdir, "pages")
        pool = []
        for leaf in page_files(pd):
            w = count_words(open(os.path.join(pd, leaf + ".txt"), encoding="utf-8").read())
            if w >= MIN_WORDS:
                pool.append({"book": bcfg["id"], "leaf": leaf, "words": w, "date": "", "scan": "", "stratum": "book"})
        n = min(a.pages or cfg.get("book_check_pages", 20), len(pool))
        seed = a.seed or f"{bcfg['id']} v{bcfg.get('version', 1)}"
        pages = sorted(random.Random(seed_of(seed)).sample(pool, n), key=lambda p: p["leaf"])
        s = {"kind": "book", "book": bcfg["id"], "bookdir": bdir, "version": bcfg.get("version", 1),
             "seed": seed, "readers": ["opus"], "corpus_words": sum(p["words"] for p in pool),
             "strata": {"book": {"words": sum(p["words"] for p in pool), "pages": len(pool), "sampled": n}}, "pages": pages}
    else:
        scans = load_json(os.path.join(QDIR, "scans.json"), {})
        skipped = {}
        pool = corpus(os.path.join(REPO, "books"), scans, skipped)
        missing = sorted({p["book"] for p in pool if p["scan"] == "unknown"})
        if missing:
            sys.exit(f"no scan kind for {len(missing)} book(s) ({', '.join(missing[:5])}…): run `quality_audit.py scans` first")
        date = a.date or datetime.date.today().isoformat()
        seed = a.seed or f"weekly {date}"
        n = a.pages or cfg.get("weekly_pages", WEEKLY_PAGES)
        d = draw(pool, n, seed_of(seed))
        readers = a.readers.split(",") if a.readers else (["opus", "sonnet"] if not audits() else cfg.get("readers", ["opus"]))
        s = {"kind": "weekly", "date": date, "seed": seed, "seed_int": seed_of(seed), "readers": readers,
             "corpus_pages": len(pool), "corpus_words": sum(p["words"] for p in pool), "books": len({p["book"] for p in pool}),
             "not_cached": skipped, **d}
    save_json(sf, s)
    print(f"{len(s['pages'])} pages from {len({p['book'] for p in s['pages']})} book(s), "
          f"{sum(p['words'] for p in s['pages'])} words; seed {s['seed']!r}; readers {', '.join(s['readers'])} -> {sf}")


# ---------------------------------------------------------------- scans, fetch, read

def scan_kind(img):
    """The kind of scan, from one text page's histogram (the middle of the page):
    'black-white' (pure white paper: bilevel or very high-contrast scans, Google and Kirtas, most microfiche),
    'dark' (dark or low-contrast paper: microfilm, browned paper; median below 200), else 'grey'.
    Calibrated 2026-12-06 on eight books whose logs name their scans (white share 0.5-0.76 against 0.00-0.04)."""
    from PIL import Image
    im = Image.open(img).convert("L")
    w, h = im.size
    hist = im.crop((w // 8, h // 8, w * 7 // 8, h * 7 // 8)).histogram()
    n = sum(hist)
    white = sum(hist[250:]) / n
    acc, median = 0, 255
    for v in range(256):
        acc += hist[v]
        if acc >= n / 2:
            median = v
            break
    kind = "black-white" if white >= 0.4 else "dark" if median < 200 else "grey"
    return kind, {"white": round(white, 3), "median": median}


def text_leaf(bookdir):
    """A text page from the middle of the book, to measure its scan."""
    cached = cached_leaves(bookdir)
    leaves = [x for x in page_files(os.path.join(bookdir, "pages")) if cached is None or x in cached]
    mid = leaves[len(leaves) // 2:] + leaves[:len(leaves) // 2]
    for leaf in mid:
        if count_words(open(os.path.join(bookdir, "pages", leaf + ".txt"), encoding="utf-8").read()) >= 200:
            return leaf
    return mid[0]


def cmd_scans(a):
    import drive_cache
    sf = os.path.join(QDIR, "scans.json")
    scans = load_json(sf, {})
    books = sorted(d for d in os.listdir(os.path.join(REPO, "books")) if os.path.exists(os.path.join(REPO, "books", d, "book.json")))
    for slug in books:
        if slug in scans and not a.again:
            continue
        bdir = os.path.join(REPO, "books", slug)
        leaf = text_leaf(bdir)
        dest = os.path.join(a.images, "_scans", slug)
        try:
            drive_cache.fetch(os.path.join(bdir, "source.json"), dest, leaf)
            img = next(os.path.join(dest, f) for f in os.listdir(dest) if f.startswith(leaf + "."))
            kind, measure = scan_kind(img)
        except (SystemExit, StopIteration, OSError) as e:
            print(f"{slug}: {e!r}", file=sys.stderr)
            continue
        finally:
            shutil.rmtree(dest, ignore_errors=True)
        scans[slug] = dict(measure, kind=kind, leaf=leaf)
        save_json(sf, dict(sorted(scans.items())))
        print(slug, kind, measure)


def cmd_fetch(a):
    import drive_cache
    s = load_json(os.path.join(a.run, "sample.json"), None)
    by = collections.defaultdict(list)
    for p in s["pages"]:
        by[p["book"]].append(p["leaf"])
    for book, leaves in sorted(by.items()):
        src = os.path.join(REPO, "books", book, "source.json")
        drive_cache.fetch(src, os.path.join(a.images, book), ",".join(leaves))


def image_of(images, book, leaf, flat=False):
    d = images if flat else os.path.join(images, book)
    for ext in (".jpg", ".png", ".jpeg"):
        f = os.path.join(d, leaf + ext)
        if os.path.exists(f):
            return os.path.abspath(f)


def work_dir(images):
    """Scratch beside the images (never in the repo: halves of pages are crops of scans)."""
    d = os.path.abspath(images).rstrip("/") + "_qa"
    os.makedirs(d, exist_ok=True)
    return d


def text_of(s, p):
    base = s["bookdir"] if s["kind"] == "book" else os.path.join(REPO, "books", p["book"])
    return open(os.path.join(base, "pages", p["leaf"] + ".txt"), encoding="utf-8").read()


def cmd_read(a):
    s = load_json(os.path.join(a.run, "sample.json"), None)
    flat = s["kind"] == "book"
    readers = [a.reader] if a.reader else s["readers"]
    for reader in readers:
        if "fable" in reader.lower():
            sys.exit("Fable is not used in this project without Tom's explicit permission (CLAUDE.md).")
        link = os.path.join(work_dir(a.images), "links-" + reader)   # one flat directory of links: book__leaf.jpg
        shutil.rmtree(link, ignore_errors=True)
        os.makedirs(link)
        out = os.path.join(a.run, "read", reader)
        todo = 0
        for p in s["pages"]:
            img = image_of(a.images, p["book"], p["leaf"], flat)
            if not img:
                sys.exit(f"no image for {p['book']} {p['leaf']} in {a.images} (fetch first)")
            if not os.path.exists(os.path.join(out, p["book"], p["leaf"] + ".txt")):
                os.symlink(img, os.path.join(link, f"{p['book']}__{p['leaf']}{os.path.splitext(img)[1]}"))
                todo += 1
        raw = os.path.join(work_dir(a.images), "raw-" + reader)   # model scratch and page halves stay out of the repo
        if todo:
            subprocess.run([sys.executable, os.path.join(HERE, "ocr_claude.py"), "--model", reader, "--halves",
                            "--prompt", os.path.join(REPO, "prompts", "transcribe.md"), "--images", link,
                            "--out", raw, "--workers", str(a.workers)], check=False)
            subprocess.run([sys.executable, os.path.join(HERE, "normalize.py"), raw], check=False, stdout=subprocess.DEVNULL)
        for f in sorted(os.listdir(raw)) if os.path.isdir(raw) else []:
            m = re.fullmatch(r"(.+)__(p\d+[a-z]?)\.txt", f)
            if m:
                os.makedirs(os.path.join(out, m.group(1)), exist_ok=True)
                shutil.copyfile(os.path.join(raw, f), os.path.join(out, m.group(1), m.group(2) + ".txt"))
        if os.path.exists(os.path.join(raw, "log.jsonl")):
            with open(os.path.join(out, "log.jsonl"), "a", encoding="utf-8") as lo:
                lo.write(open(os.path.join(raw, "log.jsonl"), encoding="utf-8").read())
            os.remove(os.path.join(raw, "log.jsonl"))
        shutil.rmtree(link, ignore_errors=True)
        done = sum(1 for p in s["pages"] if os.path.exists(os.path.join(out, p["book"], p["leaf"] + ".txt")))
        print(f"{reader}: {done} of {len(s['pages'])} pages read")


# ---------------------------------------------------------------- compare and decide

def cmd_compare(a):
    s = load_json(os.path.join(a.run, "sample.json"), None)
    spots, pages = [], []
    for p in s["pages"]:
        text = text_of(s, p)
        rereads, info = {}, {"book": p["book"], "leaf": p["leaf"], "words": p["words"], "stratum": p.get("stratum", "")}
        for r in s["readers"]:
            f = os.path.join(a.run, "read", r, p["book"], p["leaf"] + ".txt")
            if not os.path.exists(f):
                info.setdefault("not_read", []).append(r)
                continue
            t = open(f, encoding="utf-8").read()
            ratio = align(text, t)[3]
            info.setdefault("similarity", {})[r] = round(ratio, 3)
            if ratio < 0.8:          # the reader read something else (another page, notes in another order): not compared
                info.setdefault("not_comparable", []).append(r)
                continue
            rereads[r] = t
        for k, sp in enumerate(page_spots(text, rereads)):
            spots.append(dict(sp, id=f"{p['book']}:{p['leaf']}:{k + 1}", book=p["book"], leaf=p["leaf"]))
        pages.append(info)
    with open(os.path.join(a.run, "spots.jsonl"), "w", encoding="utf-8") as f:
        for sp in spots:
            f.write(json.dumps(sp, ensure_ascii=False) + "\n")
    save_json(os.path.join(a.run, "pages.json"), pages)
    print(f"{len(spots)} spots on {len({(x['book'], x['leaf']) for x in spots})} of {len(pages)} pages -> {a.run}/spots.jsonl")
    for info in pages:
        if info.get("not_read") or info.get("not_comparable"):
            print(f"  {info['book']} {info['leaf']}: not read by {info.get('not_read', [])}, not comparable {info.get('not_comparable', [])}")


def load_spots(run):
    f = os.path.join(run, "spots.jsonl")
    return [json.loads(ln) for ln in open(f, encoding="utf-8") if ln.strip()] if os.path.exists(f) else []


DECIDE = """You are checking one scanned page of a book printed in English before 1914.
The page image is the file {img}; {halves} Open them with the Read tool first.

Two or more careful transcriptions of this page disagree at the numbered spots below. For each spot, find the
place on the scan (the words before and after are given) and say which reading is what is PRINTED, letter for
letter and mark for mark. The printed text wins even where it looks like a misprint, an old spelling or a slip of
the printer: do not prefer the more modern, more usual or more correct form.
Conventions of the readings: <i>…</i> is italic and <sc>…</sc> small capitals (typed in lower case); ¶ is a paragraph
break; [ref] a note mark in the text and [note] the start of a footnote; spacing does not matter; a line-end hyphen
in the print is not part of the word unless the word is hyphenated anyway. An empty reading means the words are absent.

{spots}

Reply with one JSON object per spot, one per line, and nothing else:
{{"spot": 1, "printed": "A" | "B" | "C" | "neither" | "unclear", "reading": "what is printed, if neither", "sure": "high" | "medium" | "low"}}
"unclear" means the scan itself cannot settle it (a blot, broken type, a mark too faint to read)."""


def labelled(spot, seed):
    """The distinct readings of a spot in a stable shuffled order: [(label, reading, [who])]; who = 'text' or readers."""
    groups = collections.OrderedDict()
    groups.setdefault(spot["text"], []).append("text")
    for r, t in sorted(spot["readings"].items()):
        groups.setdefault(t, []).append(r)
    items = list(groups.items())
    random.Random(seed_of(f"{seed}|{spot['id']}")).shuffle(items)
    return [("ABCDEFG"[k], t, who) for k, (t, who) in enumerate(items)]


def call(prompt, model, cwd):
    last = None
    for _ in range(3):
        t0 = time.time()
        try:
            r = subprocess.run(
                ["claude", "-p", prompt, "--model", model, "--output-format", "json",
                 "--system-prompt", "You are a meticulous proofreader of transcriptions of scanned book pages. "
                 "Follow the user's format instructions exactly.",
                 "--tools", "Read", "--allowedTools", "Read", "--strict-mcp-config", "--setting-sources", ""],
                capture_output=True, text=True, timeout=900, stdin=subprocess.DEVNULL, cwd=cwd)
            j = json.loads(r.stdout)
            if j.get("is_error") or not (j.get("result") or "").strip():
                raise RuntimeError(str(j.get("result"))[:300])
            return j["result"], {"seconds": round(time.time() - t0, 1), "cost": j.get("total_cost_usd")}
        except Exception as e:  # noqa: BLE001
            last = repr(e)[:300]
            if is_refusal(last):
                break
            time.sleep(5)
    return None, {"error": last}


def parse_decisions(reply):
    out = {}
    for ln in (reply or "").splitlines():
        ln = ln.strip().strip("`")
        if ln.startswith("{"):
            try:
                d = json.loads(ln)
                out[int(d["spot"])] = d
            except (ValueError, KeyError, TypeError):
                pass
    return out


def cmd_decide(a):
    import concurrent.futures as cf
    sys.path.insert(0, HERE)
    from ocr_claude import make_halves
    s = load_json(os.path.join(a.run, "sample.json"), None)
    flat = s["kind"] == "book"
    spots = load_spots(a.run)
    d = os.path.join(a.run, "decide")
    os.makedirs(d, exist_ok=True)
    bypage = collections.OrderedDict()
    for sp in spots:
        bypage.setdefault((sp["book"], sp["leaf"]), []).append(sp)

    def work(key):
        book, leaf = key
        f = os.path.join(d, f"{book}__{leaf}.txt")
        if os.path.exists(f):
            return None
        img = image_of(a.images, book, leaf, flat)
        top, bot = make_halves(img, os.path.join(work_dir(a.images), "halves", book), leaf)
        lines = []
        for n, sp in enumerate(bypage[key], 1):
            opts = "\n".join(f"   {lab}: «{t}»" for lab, t, _ in labelled(sp, s["seed"]))
            lines.append(f"{n}. …{sp['before']} [HERE] {sp['after']}…\n{opts}")
        prompt = DECIDE.format(img=img, halves=f"{top} and {bot} are its top and bottom halves, enlarged.",
                               spots="\n\n".join(lines))
        reply, rec = call(prompt, a.model, work_dir(a.images))
        if reply is not None:
            open(f, "w", encoding="utf-8").write(reply)
        rec.update(page=f"{book} {leaf}", model=a.model)
        return rec
    with cf.ThreadPoolExecutor(a.workers) as ex, open(os.path.join(d, "log.jsonl"), "a", encoding="utf-8") as log:
        for rec in ex.map(work, list(bypage)):
            if rec:
                log.write(json.dumps(rec) + "\n")
                log.flush()
    status = statuses(a.run)
    c = collections.Counter(v["state"] for v in status.values())
    print(f"{len(spots)} spots: " + ", ".join(f"{k} {n}" for k, n in sorted(c.items())))


def decisions(run):
    d = os.path.join(run, "decide")
    out = {}
    if not os.path.isdir(d):
        return out
    bypage = collections.defaultdict(list)
    for sp in load_spots(run):
        bypage[(sp["book"], sp["leaf"])].append(sp)
    for (book, leaf), sps in bypage.items():
        f = os.path.join(d, f"{book}__{leaf}.txt")
        if os.path.exists(f):
            got = parse_decisions(open(f, encoding="utf-8").read())
            for n, sp in enumerate(sps, 1):
                if n in got:
                    out[sp["id"]] = got[n]
    return out


def confirmations(run):
    f = os.path.join(run, "confirm.jsonl")
    out = {}
    if os.path.exists(f):
        for ln in open(f, encoding="utf-8"):
            if ln.strip():
                c = json.loads(ln)
                out[c["spot"]] = c
    return out


def statuses(run):
    """Per spot: state 'text' (an error of the text), 'reread' (the re-reading's error), 'ambiguous', or 'to confirm';
    'by' says how it was settled; 'printed' the printed reading where the text is wrong; 'kind'."""
    s = load_json(os.path.join(run, "sample.json"), {})
    dec, conf = decisions(run), confirmations(run)
    out = {}
    for sp in load_spots(run):
        v = {"state": "to confirm", "kind": sp["kind"], "by": "", "printed": ""}
        dd = dec.get(sp["id"])
        if dd:
            labs = {lab: (t, who) for lab, t, who in labelled(sp, s.get("seed", ""))}
            pick = str(dd.get("printed", "")).strip().upper()
            v["decision"] = {"printed": pick, "sure": dd.get("sure"), "who": labs.get(pick, (None, []))[1],
                             "reading": dd.get("reading") or (labs[pick][0] if pick in labs else "")}
            if pick in labs and "text" in labs[pick][1] and dd.get("sure") in ("high", "medium"):
                v.update(state="reread", by="decision")
        c = conf.get(sp["id"])
        if c:
            v.update(state=c["verdict"], by=c.get("by", "confirmed"), printed=c.get("printed", ""),
                     kind=c.get("kind") or v["kind"], note=c.get("note", ""))
        out[sp["id"]] = v
    return out


def cmd_todo(a):
    s = load_json(os.path.join(a.run, "sample.json"), None)
    flat = s["kind"] == "book"
    st = statuses(a.run)
    rows = ["spot\tkind\tdecision\tsure\ttext\treadings\tbefore\tafter\timage\tcrop"]
    n = 0
    for sp in load_spots(a.run):
        v = st[sp["id"]]
        if v["state"] != "to confirm":
            continue
        n += 1
        img = image_of(a.images, sp["book"], sp["leaf"], flat) or ""
        crop = ""
        if a.crops and img:
            os.makedirs(a.crops, exist_ok=True)
            crop = os.path.abspath(os.path.join(a.crops, sp["id"].replace(":", "_") + ".png"))
            words = " ".join(re.sub(r"<[^>]+>|[¶\[\]]|ref|note", " ", sp["before"] + " " + sp["text"]).split()[-5:])
            env = dict(os.environ, OMP_THREAD_LIMIT="1")      # tesseract's threads stall when other work runs (2026-12-06)
            if not os.path.exists(crop):
                try:
                    ok = subprocess.run([sys.executable, os.path.join(HERE, "crop_spot.py"), img, words, crop],
                                        capture_output=True, env=env, timeout=300).returncode == 0
                except subprocess.TimeoutExpired:
                    ok = False
                crop = crop if ok else ""
        dd = v.get("decision") or {}
        rd = " | ".join(f"{r}: {t}" for r, t in sorted(sp["readings"].items()))
        rows.append("\t".join([sp["id"], v["kind"], f"{dd.get('printed', '')} {'/'.join(dd.get('who', []))} {dd.get('reading', '')}".strip(),
                               str(dd.get("sure", "")), sp["text"], rd, sp["before"], sp["after"], img, crop]))
    open(os.path.join(a.run, "todo.tsv"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
    print(f"{n} spots to confirm on the scan -> {a.run}/todo.tsv")


def cmd_confirm(a):
    ids = {sp["id"] for sp in load_spots(a.run)}
    if a.spot not in ids:
        sys.exit(f"no spot {a.spot} in {a.run}/spots.jsonl")
    if a.verdict == "text" and a.printed is None:
        sys.exit("an error of the text needs --printed: the reading as printed ('' when nothing is printed there)")
    if a.kind and a.kind not in KINDS:
        sys.exit("--kind must be one of: " + ", ".join(KINDS))
    rec = {"spot": a.spot, "verdict": a.verdict, "printed": a.printed or "", "kind": a.kind or "", "by": a.by, "note": a.note or "",
           "date": datetime.date.today().isoformat()}
    with open(os.path.join(a.run, "confirm.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("recorded", a.spot, a.verdict)


# ---------------------------------------------------------------- estimate

def poisson_ci(k, conf=0.95):
    """Exact (Garwood) interval for a Poisson count k."""
    alpha = (1 - conf) / 2

    def cdf(lam, k):
        if lam == 0:
            return 1.0
        term, total = math.exp(-lam), math.exp(-lam)
        for i in range(1, k + 1):
            term *= lam / i
            total += term
        return total

    def solve(f, lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    upper = solve(lambda lam: cdf(lam, k) > alpha, 0, k * 10 + 20)
    lower = 0.0 if k == 0 else solve(lambda lam: 1 - cdf(lam, k - 1) < alpha, 0, k * 10 + 20)
    return lower, upper


def catalogue_leaves(book, repo=REPO):
    """Leaves of a published book that are publishers' catalogues or advertisements (book.json divisions of kind
    "advertisements", to the next division). The rate is also given without them (Tom, 2026-12-21): one such page
    full of small capitals and italic figures can decide a run's figure."""
    for base in ("books", "wip"):
        f = os.path.join(repo, base, book, "book.json")
        if os.path.exists(f):
            divs = sorted(json.load(open(f, encoding="utf-8")).get("divisions", []), key=lambda d: d.get("at", ""))
            break
    else:
        return lambda leaf: False
    def inside(leaf):
        kind = None
        for d in divs:
            if d.get("at", "") <= leaf:
                kind = d.get("kind")
        return kind == "advertisements"
    return inside


def estimate(pages, strata=None, reps=2000, seed=1):
    """pages: [{stratum, words, errors}]; strata: {h: {"words": corpus words}} (None: one stratum, unweighted).
    Rate per 1,000 words weighted by the strata's share of the corpus; 95% interval: the wider of a bootstrap of
    pages within strata (errors cluster on pages) and the exact Poisson interval on the count, scaled."""
    by = collections.defaultdict(list)
    for p in pages:
        by[p.get("stratum", "") if strata else ""].append(p)
    W = {h: (strata[h]["words"] if strata else 1) for h in by}
    tw = sum(W.values())

    def rate(groups):
        r = 0.0
        for h, ps in groups.items():
            w = sum(p["words"] for p in ps)
            r += W[h] / tw * (sum(p["errors"] for p in ps) / w if w else 0)
        return 1000 * r
    est = rate(by)
    words, k = sum(p["words"] for p in pages), sum(p["errors"] for p in pages)
    rng = random.Random(seed)
    boots = sorted(rate({h: [rng.choice(ps) for _ in ps] for h, ps in by.items()}) for _ in range(reps))
    blo, bhi = boots[int(0.025 * reps)], boots[int(0.975 * reps) - 1]
    lo, hi = poisson_ci(k)
    scale = (est / (1000 * k / words)) if k and words else 1.0
    plo, phi = 1000 * lo / words * scale, 1000 * hi / words * scale if words else 0
    return {"rate": round(est, 3), "low": round(min(blo, plo), 3), "high": round(max(bhi, phi), 3),
            "words": words, "errors": k}


def chapman(n1, n2, m):
    """Capture-recapture (Chapman): estimated total errors from two readers that found n1, n2, both m."""
    return (n1 + 1) * (n2 + 1) / (m + 1) - 1


def summarize(run):
    s = load_json(os.path.join(run, "sample.json"), None)
    pages_info = {(p["book"], p["leaf"]): p for p in load_json(os.path.join(run, "pages.json"), [])}
    st = statuses(run)
    spots = load_spots(run)
    readers = s["readers"]
    main = readers[0]
    errs = collections.defaultdict(int)
    errs_main = collections.defaultdict(int)
    found = {r: set() for r in readers}
    kinds, kinds_reread = collections.Counter(), collections.Counter()
    errors = []
    for sp in spots:
        v = st[sp["id"]]
        if v["state"] == "text":
            errs[(sp["book"], sp["leaf"])] += 1
            kinds[v["kind"]] += 1
            for r in sp["by"]:
                found[r].add(sp["id"])
            if main in sp["by"]:
                errs_main[(sp["book"], sp["leaf"])] += 1
            errors.append({"spot": sp["id"], "book": sp["book"], "leaf": sp["leaf"], "text": sp["text"],
                           "printed": v["printed"], "before": sp["before"], "after": sp["after"], "kind": v["kind"],
                           "found_by": sorted(sp["by"]), "note": v.get("note", "")})
        elif v["state"] == "reread":
            kinds_reread[v["kind"]] += 1
    used, cats = [], {}
    for p in s["pages"]:
        info = pages_info.get((p["book"], p["leaf"]), {})
        if main in info.get("not_read", []) or main in info.get("not_comparable", []):
            continue
        cat = cats.setdefault(p["book"], catalogue_leaves(p["book"]))
        used.append({"book": p["book"], "leaf": p["leaf"], "stratum": p.get("stratum", ""), "words": p["words"],
                     "errors": errs_main[(p["book"], p["leaf"])], "errors_any": errs[(p["book"], p["leaf"])],
                     "catalogue": cat(p["leaf"])})
    strata = s["strata"] if s["kind"] == "weekly" else None
    overall = estimate(used, strata)
    text_only = estimate([p for p in used if not p["catalogue"]], strata)   # without publishers' catalogue pages
    union = estimate([dict(p, errors=p["errors_any"]) for p in used], strata)
    perbook = {}
    for p in used:
        b = perbook.setdefault(p["book"], {"pages": 0, "words": 0, "errors": 0})
        b["pages"] += 1
        b["words"] += p["words"]
        b["errors"] += p["errors"]
    for b in perbook.values():
        lo, hi = poisson_ci(b["errors"])
        b.update(rate=round(1000 * b["errors"] / b["words"], 2), low=round(1000 * lo / b["words"], 2), high=round(1000 * hi / b["words"], 2))
    bystratum = {}
    for h in sorted({p["stratum"] for p in used}):
        ps = [p for p in used if p["stratum"] == h]
        bystratum[h] = estimate(ps, None)
    cr = None
    if len(readers) >= 2:
        n1, n2 = len(found[readers[0]]), len(found[readers[1]])
        m = len(found[readers[0]] & found[readers[1]])
        cr = {"readers": readers[:2], "found": [n1, n2], "both": m, "estimated_total": round(chapman(n1, n2, m), 1),
              "only_second": n2 - m}
    pending = sum(1 for v in st.values() if v["state"] == "to confirm")
    states = collections.Counter(v["state"] for v in st.values())
    return {"sample": s, "pages_used": used, "overall": overall, "text_only": text_only,
            "catalogue_pages": sum(1 for p in used if p["catalogue"]), "union": union, "perbook": perbook, "bystratum": bystratum,
            "kinds": dict(kinds), "kinds_reread": dict(kinds_reread), "errors": errors, "capture": cr,
            "pending": pending, "states": dict(states), "spots": len(spots), "cost": run_cost(run)}


def run_cost(run):
    total = 0.0
    for root, _, files in os.walk(run):
        if "log.jsonl" in files:
            for ln in open(os.path.join(root, "log.jsonl"), encoding="utf-8"):
                try:
                    total += json.loads(ln).get("cost") or 0
                except ValueError:
                    pass
    return round(total, 2)


def fmt_rate(e):
    return f"{e['rate']:.2f} per 1,000 words (95% interval {e['low']:.2f}–{e['high']:.2f}; {e['errors']} errors in {e['words']:,} words)"


def report_md(r):
    s = r["sample"]
    L = [f"# Re-transcription check: {s.get('date') or s.get('book')}", ""]
    L.append(f"Sample: {len(s['pages'])} pages, {sum(p['words'] for p in s['pages']):,} words, seed {s['seed']!r}; "
             f"readers {', '.join(s['readers'])} (the first gives the headline rate); pages compared: {len(r['pages_used'])}.")
    L.append(f"Spots (differences): {r['spots']}; " + ", ".join(f"{k} {n}" for k, n in sorted(r["states"].items())) + ".")
    if r["pending"]:
        L.append(f"**{r['pending']} spots still to confirm on the scan: the figures below are not final.**")
    L += ["", f"**Errors of the text: {fmt_rate(r['overall'])}.**"]
    if r["catalogue_pages"]:
        L.append(f"Without the {r['catalogue_pages']} pages of publishers' catalogues: {fmt_rate(r['text_only'])}.")
    if len(s["readers"]) > 1:
        L.append(f"Found by any reader: {fmt_rate(r['union'])}.")
    if r["capture"]:
        c = r["capture"]
        L.append(f"Capture–recapture ({c['readers'][0]} {c['found'][0]}, {c['readers'][1]} {c['found'][1]}, both {c['both']}): "
                 f"about {c['estimated_total']} errors in the sample; {c['only_second']} found by {c['readers'][1]} alone.")
    L += ["", "## By kind (errors of the text)", ""] + [f"- {k}: {n}" for k, n in sorted(r["kinds"].items(), key=lambda x: -x[1])]
    L += ["", "Re-readings' own errors by kind: " + ", ".join(f"{k} {n}" for k, n in sorted(r["kinds_reread"].items(), key=lambda x: -x[1]))]
    if s["kind"] == "weekly":
        L += ["", "## By stratum", "", "| Stratum | Pages | Words | Errors | Rate |", "|---|---|---|---|---|"]
        for h, e in r["bystratum"].items():
            L.append(f"| {h} | {sum(1 for p in r['pages_used'] if p['stratum'] == h)} | {e['words']:,} | {e['errors']} | {e['rate']:.2f} ({e['low']:.2f}–{e['high']:.2f}) |")
        L += ["", "## By book", "", "| Book | Pages | Words | Errors | Rate (95% interval) |", "|---|---|---|---|---|"]
        for b, e in sorted(r["perbook"].items()):
            L.append(f"| {b} | {e['pages']} | {e['words']:,} | {e['errors']} | {e['rate']:.2f} ({e['low']:.2f}–{e['high']:.2f}) |")
    L += ["", "## Errors of the text", ""]
    for e in r["errors"]:
        L.append(f"- {e['book']} {e['leaf']} ({e['kind']}): “…{e['before']} **{e['text']}** {e['after']}…” printed: **{e['printed']}** (found by {', '.join(e['found_by'])})")
    L += ["", f"Cost of the model calls (API-equivalent): ${r['cost']:.2f}."]
    return "\n".join(L) + "\n"


def book_pages_needed(rate, words_per_page, target=2.0):
    """Pages a book check needs to expect `target` errors at this rate, within BOOK_PAGES_RANGE."""
    lo, hi = BOOK_PAGES_RANGE
    if rate <= 0:
        return hi
    return max(lo, min(hi, math.ceil(target / (rate / 1000 * words_per_page))))


def cmd_report(a):
    r = summarize(a.run)
    open(os.path.join(a.run, "report.md"), "w", encoding="utf-8").write(report_md(r))
    print(report_md(r).split("## By kind")[0].strip())
    if not a.final:
        return
    if r["pending"]:
        sys.exit(f"not final: {r['pending']} spots to confirm (quality_audit.py todo / confirm)")
    s = r["sample"]
    today = datetime.date.today().isoformat()
    if s["kind"] == "book":
        bj = os.path.join(s["bookdir"], "book.json")
        cfg = json.load(open(bj, encoding="utf-8"))
        rec = {"method": "retranscription", "version": cfg.get("version", 1), "date": today, "pages": len(r["pages_used"]),
               "words": r["overall"]["words"], "differences": r["spots"], "errors": r["overall"]["errors"], "fixed": 0,
               "seed": s["seed"]}
        print("\nbook.json \"audit\" (set \"fixed\" when the errors are corrected in the page files):\n" + json.dumps(rec, ensure_ascii=False))
        record_book_check(os.path.join(QDIR, "book_checks.jsonl"),     # errors found before publication, for the reviews
                          dict(rec, book=s["book"], kinds=r["kinds"], cost=r["cost"]))
        for e in r["errors"]:
            print(f"  fix {e['leaf']}: “{e['text']}” → printed “{e['printed']}” (…{e['before']} | {e['after']}…)")
        return
    log = os.path.join(QDIR, "audits.jsonl")
    if any(x.get("run") == os.path.basename(os.path.normpath(a.run)) for x in audits(log)):
        sys.exit("this run is already in data/quality/audits.jsonl")
    entry = {"run": os.path.basename(os.path.normpath(a.run)), "date": s["date"], "finished": today, "seed": s["seed"],
             "readers": s["readers"], "pages": len(r["pages_used"]), "books": len({p["book"] for p in r["pages_used"]}),
             "words": r["overall"]["words"], "spots": r["spots"], "errors": r["overall"]["errors"],
             "rate": r["overall"]["rate"], "low": r["overall"]["low"], "high": r["overall"]["high"],
             **text_only_fields(r),
             "kinds": r["kinds"], "errors_any_reader": r["union"]["errors"], "capture": r["capture"], "cost": r["cost"],
             "corpus_books": s.get("books"), "corpus_words": s.get("corpus_words")}
    with open(log, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    ef = os.path.join(QDIR, "errors.json")
    lst = load_json(ef, [])
    have = {e["spot"] for e in lst}
    for e in r["errors"]:
        if e["spot"] not in have:
            lst.append(dict(e, run=entry["run"], status="to apply"))
    save_json(ef, lst)
    pooled = pooled_rate(audits(log)[-4:])
    cfgf = os.path.join(QDIR, "config.json")
    cfg = config()
    wpp = entry["words"] / max(1, entry["pages"])
    cfg["book_check_pages"] = book_pages_needed(pooled["rate"], wpp)
    cfg["book_check_why"] = (f"{cfg['book_check_pages']} pages: about two errors expected at {pooled['rate']:.2f} per 1,000 words "
                             f"(last {pooled['runs']} weekly runs) and {wpp:.0f} words a page; kept between {BOOK_PAGES_RANGE[0]} and {BOOK_PAGES_RANGE[1]}")
    save_json(cfgf, cfg)
    print(f"\nlogged in {log}; {len(r['errors'])} errors added to {ef}; book checks now {cfg['book_check_pages']} pages")


def text_only_fields(r):
    """The audits.jsonl fields of the rate without publishers' catalogue pages."""
    t = r["text_only"]
    return {"catalogue_pages": r["catalogue_pages"], "words_text": t["words"], "errors_text": t["errors"],
            "rate_text": t["rate"], "low_text": t["low"], "high_text": t["high"]}


def pooled_rate(entries):
    """The headline: the last runs pooled (words and errors summed; interval exact Poisson)."""
    w = sum(e["words"] for e in entries)
    k = sum(e["errors"] for e in entries)
    lo, hi = poisson_ci(k)
    return {"runs": len(entries), "words": w, "errors": k, "rate": 1000 * k / w if w else 0.0,
            "low": 1000 * lo / w if w else 0.0, "high": 1000 * hi / w if w else 0.0}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("scans"); p.add_argument("--images", required=True); p.add_argument("--again", action="store_true")
    p = sub.add_parser("sample"); p.add_argument("run"); p.add_argument("--pages", type=int); p.add_argument("--seed")
    p.add_argument("--book"); p.add_argument("--date"); p.add_argument("--readers")
    p = sub.add_parser("fetch"); p.add_argument("run"); p.add_argument("--images", required=True)
    p = sub.add_parser("read"); p.add_argument("run"); p.add_argument("--images", required=True); p.add_argument("--reader")
    p.add_argument("--workers", type=int, default=6)
    p = sub.add_parser("compare"); p.add_argument("run")
    p = sub.add_parser("decide"); p.add_argument("run"); p.add_argument("--images", required=True); p.add_argument("--model", default="opus")
    p.add_argument("--workers", type=int, default=6)
    p = sub.add_parser("todo"); p.add_argument("run"); p.add_argument("--images", required=True); p.add_argument("--crops")
    p = sub.add_parser("confirm"); p.add_argument("run"); p.add_argument("spot"); p.add_argument("verdict", choices=["text", "reread", "ambiguous"])
    p.add_argument("--printed"); p.add_argument("--kind"); p.add_argument("--by", default="session"); p.add_argument("--note")
    p = sub.add_parser("report"); p.add_argument("run"); p.add_argument("--final", action="store_true")
    a = ap.parse_args()
    if getattr(a, "model", None) and "fable" in a.model.lower():
        sys.exit("Fable is not used in this project without Tom's explicit permission (CLAUDE.md).")
    {"scans": cmd_scans, "sample": cmd_sample, "fetch": cmd_fetch, "read": cmd_read, "compare": cmd_compare,
     "decide": cmd_decide, "todo": cmd_todo, "confirm": cmd_confirm, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    main()
