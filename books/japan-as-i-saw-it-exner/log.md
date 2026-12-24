# Japan As I Saw It — A. H. Exner (1912)

IA: cu31924023492527 (Cornell University Library; 392 leaves). JATSI 246.

## Status
Stage reached: structure pass, spot-read, illustrations, metadata done 2026-12-24; preflight clean except the missing `audit` record.
Next step: `tools/quality_audit.py` re-transcription check, rendered look, then publish. Half-finished: nothing.

## Page map
p0000 cover · p0001–p0003 library marks (no page files) · p0004 half-title · p0005 advertisement · p0006 Cornell digital notice (set blank) ·
p0007 frontispiece · p0010 title page, p0011 its verso (blank) · p0012–p0015 contents (pp. 5–8) · p0016–p0019 three lists of plates ·
p0020 = p. 13, Chapter I; offset 7, rising by 2 at each plate · p0107 II · p0164 III · p0193 IV · p0250 V · p0279 VI · p0305 VII · p0332 VIII · p0364 IX · p0386 = p. 259, last page.
Plates missing from the copy: “Lighting the Kitchen Fire” (96), “Fuji-no Yama” (178), “Working the Waterwheel” (186); p0156 “On the Verandah” (112) is an empty mount.

## Decisions
- Contents: the nine chapters as printed; I (90,000 characters), II, and IV (just under 50,000 each, `split` set) divided by editor's sections: 7, 4, and 4. The others (20,000–26,000) are one page each. The summaries of the printed contents are not printed at the chapters: JSON only.
- p0020: the head-title “Japan as I saw it.” is a `front` division, Chapter I is `n: 2`.
- p0156: caption left out with its picture (page set blank), said in `notes_on_text`.
- pp. 204–205: ancient characters “[old form]” in the text, the printed lines as pictures (p0299-1, p0299-2, p0302-1); modern characters typed.
- Lists of plates typed in upper and lower case. “=” spaced on both sides throughout.
- `[[corr]]`: p0045 and and; p0120, p0294, p0360 missing bracket in a caption; p0174, p0284, p0359 comma for a full stop; p0240 implied/applied; p0251 mean/means; p0305 wooden/wooded hills; p0367 full stop for a comma at the page end.
- Left as printed: p0230 “the samisen, the Japanese musical instruments” and p0286 “the difference between the white man’s diet” (words missing), p0230 “two kind of drums”, p0013 “Mutsu Kito”, “accession the throne”, p0019 “Tattoed”, p0259 “Kamagawa”, p0325 “even move them”.
- `every-day` (p0365) and `re-appearance` (p0384) are split at a line end; hyphen kept, as the book prints them so in mid-line. Keep hyphens: p0181 show-booths, p0385 throne-room.
- Period: no date in the narrative; “about 1890” is inferred (canal of May 1890 “now” open, Bandai-san 1888; additions of 1903–12). The queue row mentions a German book by Exner (Leipzig, 1891): not confirmed as the original.
- Pictures: 61 pictures on 60 plate leaves, 3 cuts in text pages, and 3 crops of printed characters; sideways plates turned upright (270; p0150: 90).
- tess.txt: every passage item is a caption, a contents page, or a hyphenated word; every word item read on the scan: the files are right.

## Runs
| Stage | Date | Model | Pages | Notes |
|---|---|---|---|---|
| Draft | 2026-12-24 | Opus | all | `draft/` |
| Structure, spot-read, reading of the whole text for sense | 2026-12-24 | Opus subagent | all | misprints on crops |

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-24 | preflight PASS: japan-as-i-saw-it-exner v1 — 0 to fix, 0 waived; to look at: hyphen-joins 6, image-splits-open 1, contents 9, accents 4, rare-forms 2, serial-commas 4, doubled-words 2, closed-compounds 9 — tools@da585f427 2026-12-24 | re-transcription 0 errors / 21 pages / 4,494 words (0 differences, 0 fixed) | First publication. |
