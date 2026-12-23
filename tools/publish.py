#!/usr/bin/env python3
"""Publish a finished book: wip/<slug>/ -> books/<slug>/, after preflight says PASS.

  publish.py SLUG [--epubcheck JAR]

Runs tools/preflight.py on wip/<slug> (or on books/<slug> for a new version of a published book) and stops
unless it ends PASS. Then, for a first publication, moves book.json, source.json, log.md, pages/ and images/
to books/<slug>/ (model runs and everything else in wip/<slug>/ stay in git history only), writes the
preflight report to books/<slug>/preflight.txt, adds the version's row to the Versions table of log.md, and sets the book's row in data/queue.json to "published".
The site is rebuilt and deployed by GitHub Actions when the change reaches main.
"""
import argparse, datetime, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import preflight  # noqa: E402
import compile_book  # noqa: E402


def deploy_blockers(bookdir):
    """Compile warnings other than hyphen joins. Test `Books` fails on any of them once the book is in books/,
    and a failing test stops the deploy of the whole site, so a preflight waiver of `compile` is not enough
    (*Brown Men and Women* v1, 2026-11-22). Settle the cause in the page files."""
    _, w = compile_book.compile_book(bookdir)
    return [x for x in w if not x.startswith("hyphen join")]


def unknown_regions(cfg, path=os.path.join(REPO, "data", "places.json")):
    """Regions of book.json that data/places.json lacks. The site's test fails on them and stops the deploy
    (*Athos*, 2026-12-23)."""
    with open(path, encoding="utf-8") as f:
        known = json.load(f)["regions"]
    return [r for r in cfg.get("regions") or [] if r not in known]


def record_first_publication(path, slug, version, when):
    """data/published.json: slug → the UTC time version 1 was published (the order of the Books page's "Newest").
    Written once per book; new versions leave it alone."""
    times = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    if version == 1 and slug not in times:
        times[slug] = when
        json.dump(dict(sorted(times.items())), open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        open(path, "a").write("\n")


VERSIONS_HEAD = "| Version | Date | Preflight stamp | Audit | Notes |\n|---|---|---|---|---|"


def add_version_row(log_path, cfg, stamp):
    """The log's Versions row for this version, under the Versions table's header (review after 255 books: six
    books in a week had their row in the Runs table or no header). Leaves the log alone if the row is there."""
    t = open(log_path, encoding="utf-8").read() if os.path.exists(log_path) else ""
    v = cfg["version"]
    a = cfg.get("audit") or {}
    if a.get("note"):
        audit = "as before (" + a["note"] + ")"
    elif a.get("method") == "retranscription":
        audit = f"re-transcription {a.get('errors')} errors / {a.get('pages')} pages / {a.get('words'):,} words ({a.get('differences')} differences, {a.get('fixed')} fixed)"
    else:
        audit = ""
    note = next((h.get("note", "") for h in cfg.get("history", []) if h.get("version") == v), "")
    row = f"| {v} | {cfg.get('date', '')} | {stamp} | {audit} | {note} |"
    if "## Versions" not in t:
        t = t.rstrip("\n") + "\n\n## Versions\n" + VERSIONS_HEAD + "\n"
    head, rest = t.split("## Versions", 1)
    lines = rest.split("\n")
    if not any(l.startswith(f"| {v} |") for l in lines):
        if VERSIONS_HEAD.split("\n")[0] not in rest:
            lines[1:1] = VERSIONS_HEAD.split("\n")
        j = 1
        while j < len(lines) and not lines[j].startswith("|"):
            j += 1
        while j < len(lines) and lines[j].startswith("|"):
            j += 1
        lines.insert(j, row)
    open(log_path, "w", encoding="utf-8").write(head + "## Versions" + "\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug"); ap.add_argument("--epubcheck")
    a = ap.parse_args()
    wip, pub = os.path.join(REPO, "wip", a.slug), os.path.join(REPO, "books", a.slug)
    src = wip if os.path.isdir(wip) else pub
    if not os.path.isdir(src):
        sys.exit(f"no wip/{a.slug} or books/{a.slug}")
    if src == wip and os.path.isdir(pub):
        sys.exit(f"books/{a.slug} already exists: new versions are made by editing books/{a.slug} directly")
    verdict, report, _ = preflight.run(src, a.epubcheck)
    print(report)
    if verdict != "PASS":
        sys.exit("not published: preflight did not PASS")
    blockers = deploy_blockers(src)
    if blockers:
        sys.exit("not published: compile warnings would fail test Books and stop the deploy:\n  " + "\n  ".join(blockers))
    with open(os.path.join(src, "book.json"), encoding="utf-8") as f:
        unknown = unknown_regions(json.load(f))
    if unknown:
        sys.exit(f"not published: add to data/places.json first (with the part of the world): {', '.join(unknown)}")
    if src == wip:
        os.makedirs(pub)
        for name in ("book.json", "source.json", "log.md", "pages", "images"):
            if os.path.exists(os.path.join(wip, name)):
                shutil.move(os.path.join(wip, name), os.path.join(pub, name))
        shutil.rmtree(wip)
    open(os.path.join(pub, "preflight.txt"), "w", encoding="utf-8").write(report + "\n")
    cfg = json.load(open(os.path.join(pub, "book.json"), encoding="utf-8"))
    stamp = next((l for l in report.splitlines() if l.startswith("preflight PASS")), "")
    add_version_row(os.path.join(pub, "log.md"), cfg, stamp)
    qf = os.path.join(REPO, "data", "queue.json")
    q = json.load(open(qf, encoding="utf-8"))
    for b in q["books"]:
        if b.get("slug") == a.slug:
            b["status"] = "published"
            b["version"] = cfg["version"]
            b["published"] = cfg["date"]
    json.dump(q, open(qf, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(qf, "a").write("\n")
    record_first_publication(os.path.join(REPO, "data", "published.json"), a.slug, cfg["version"],
                             datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    print(f"published books/{a.slug} v{cfg['version']}: commit, push, PR, merge; then check the live page")


if __name__ == "__main__":
    main()
