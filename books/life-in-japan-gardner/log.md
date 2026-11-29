# Life in Japan — Ella Gardner (1900) [JATSI 150]

IA: lifeinjapanassee00gard_0 (Princeton Theological Seminary, 500 ppi, 216 leaves). Others: LoC lifeinjapanassee00gard, Cornell cu31924023514353.
Eligibility (JATSI: only a good scan required): re-checked 2026-11-29 with the queue row's vetting of 2026-11-27 (no text elsewhere, a 2023 print-on-demand reprint only); rule 4 partly met (about a third first-person narrative; the rest description of Japan and a history of the Cumberland Presbyterian mission).

## Status
Started 2026-11-29 (session from 15:28 UTC). Scan check good (Opus subagent). Drive cache done (17 parts). Drafted leaves 1-214. Published v2 2026-11-29 (the Japanese text of pp. 83–86).

## Page map (scan check, Opus subagent)
p0000, p0215 IA cards (hidden) · p0001 cover · p0002 bookplate · p0003–p0007 blanks · p0008 frontispiece “Yokohama, near the Bay” (sideways) · p0009 half-title · p0011 title · p0012 copyright · p0013 contents (v) · p0014–p0016 list of illustrations · p0018 route map (sideways) · p0019 Introduction p. 1 · p0028 p. 10 · p0029 blank back of the folding map · p0030 folding map “Japan” · p0031 p. 11 (leaf = page + 20 from here) · p0123 p. 103 blank · p0207 p. 187, end · p0208–p0214 blanks, date-due slip, back cover. No preface, appendix, index or advertisements.
Chapters (leaf/page): I p0031/11, II p0040/20, III p0046/26, IV p0059/39, V p0064/44, VI p0071/51, VII p0088/68, VIII p0097/77, IX p0109/89, X p0114/94, XI p0125/105, XII p0173/153, XIII p0185/165, XIV p0195/175.
Pictures: halftones on nearly every leaf p0019–p0207 (1–4 a page), text often wrapped beside them; full-page plates (mostly sideways): p0008, p0076, p0085, p0117, p0124, p0128, p0131, p0136, p0140, p0153, p0159, p0172, p0192, p0194, p0197. Ornaments: decorated initials, a cut on the contents page, tail-pieces p0087, p0184.
Japanese script: p0103 (a first-reader page, kana with drawings), p0104 (katakana iroha chart), p0105 (the Lord's Prayer set vertically, kanji and kana with furigana), p0106 (a hymn with music, kana under the notes, then romanized); kanji on signs in photographs.
Layout: running heads; no footnotes; the author's passport (p0044) set as a document; missionaries' letters in small type (e.g. p0158, p0168); tables (p0038, p0039, verb paradigms p0098–p0101, numbers p0102).

## Decisions
- The four Japanese-script pages (pp. 83–86) given as pictures of the printed matter (the draft's own choice), with their English and romanized text typed; said in `notes_on_text`; assumed, question for Tom in `preferences.md`.
- The route map (p0018, after the list of illustrations) a reading division “Map” of its own (preflight `omitted-edges` (d)); frontispiece p0008-1.
- Pictures typed at a page top before the paragraph continuing from the page before: `move_pictures.py` extended (test), 44 pictures moved after their paragraphs; a blank line put after every `[[page]]` line first.
- p0165: the Hail family block one picture, its four printed captions in one caption line (the crop's sub-captions painted out).
- p0124: the plate's two caption lines (title and numbered key) joined.
- 15 decorations (initials, head- and tail-pieces, borders) as `ornaments`; the drafts typed some decorated initials as pictures, others not (the letter is typed in the text either way).
- p0044 passport: a stray [[break]] inside the document removed.
- Spot-reads (two Opus subagents): 29 printed errors marked (a carelessly printed book: educationsl, funamental, sinfnl, two doubled “the”, sittihg, espepecially, captal, shurbs, luxriant, gandmother, pleople …); small-type letters made blockquotes (pp. 33–36 and Chapters X–XIII) with their page joins; title page and copyright in their printed lines; vowel lists as verse; captions made alike. The cover's stylized “ELLA” read from the title page.
- Rendered look (Opus subagent): 176 pictures load; three tail-pieces (p0087-1, p0113-1, p0193-2) added to `ornaments`.
- Audit 30/30; the one candidate the caption-case convention.
- Period 1893 (her voyage out; the book describes the following years).

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| draft | 2026-11-29 | opus | 214 | 15.05 | no refusals |
| corrections | 2026-11-29 | sonnet | 214 | 7.30 | |
| judge | 2026-11-29 | opus | 22 spots | 0.75 | p0107 heading and p0169 misprint restored by hand |
| audit | 2026-11-29 | opus | 6 | 0.36 | 30/30, 1 candidate (caption case) |
Scan check, crops (183 in two batches), two spot-reads, rendered look: Opus subagents. Drive uploads: Haiku subagent.

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-11-29 | PASS (see preflight.txt) | 30/30, 0 real | first publication |
| 2 | 2026-11-29 | PASS tools@9db3a7b9 | as v1 (text unchanged except the Japanese added) | Tom: “Yes, please type the Japanese.” The Japanese of pp. 83–86 typed after the pictures by an Opus subagent from the full-size scan (8 + 5 lines, the prayer of about 200 characters, a heading and six stanzas), checked character by character by a Sonnet subagent: three doubtful glyphs in the hymn, all variant kana settled by the printed romanization or by the session on a crop (エ, not ヱ). Furigana and the words under the music not typed; old kana shapes and variant kana as standard kana (`notes_on_text`). |

## Known issues
