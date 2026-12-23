# parts-of-the-pacific-peripatetic-parson — log

*Parts of the Pacific* — A Peripatetic Parson [attributed to Thomas Eykyn] (London: Swan Sonnenschein & Co., Limited, 1896)

IA: partsofpacific00periiala (University of California Libraries; 412 images, files numbered 0001–0413 without 0409, 400 ppi colour).
Other scans: partspacific00parsgoog (Google; opened only for the plate at p. 232), partspacific01parsgoog (not opened).
Eligibility: re-checked 2026-12-23 (queue row).

## Status

Stage reached: structure pass, spot-read, metadata (§4–§6) and rendered look (§7) done 2026-12-23; preflight fails only on `audit`.
Next: the re-transcription check (`tools/quality_audit.py sample wip/parts-of-the-pacific-peripatetic-parson/check --book …`), then publish.
Half-finished: nothing.

## Page map

p0001 cover · p0002–p0003 black (marbled or dark endpapers) · p0004 owner’s signature · p0005 blank · p0006 frontispiece · p0007 title page (publisher’s device) ·
p0008 printer’s imprint (Aberdeen University Press) · p0009 dedication · p0010 blank · p0011 preface · p0012 blank · p0013–p0014 contents (p0014 = x) ·
p0015 list of illustrations · p0016 map · p0017 = printed 1 … p0404 = printed 388, the end (**offset 16** throughout; plates and their blank sides are counted in the folios) ·
p0405 blank · p0406–p0408 library slip, barcode, back cover · p0410–p0413 colour cards and blanks. No index, no advertisements, no half-title.

Part I, North Queensland: p0017 (26 chapters) · Part II, The Fiji Islands: p0187 (15) · Part III (A), New Zealand: p0278 (4) ·
Part III (B), The Hawaiian Islands: p0303 (14) · Part III (C), The Coast of North America: p0397 (1). Chapter numbers begin again in each part.
Each part heading is on the page of its first chapter; p0017 also has the book’s title above Part I. Chapter starts: printed contents + 16.
p0397 prints only “PART III.—(C).”, without the title that the contents give.

Blank sides of plates, left out of the draft; each needs a page file `[[page ?]]` `[[blank]]`: p0010, p0012, p0083, p0157, p0247, p0275, p0332, p0357, p0362, p0382.
Leaves to omit altogether: p0001–p0005, p0405–p0413.

IA’s viewer: page n16 is our p0017 (checked), one less than the file number, because the files start at 0001; `hidden_leaves: [0]` in `book.json` makes the scan links right.

Scan check 2026-12-23: all 11 contact sheets; folios followed 1–388, none missing or repeated; at reading size p0007–p0009, p0011, p0013–p0015, p0017, p0025,
p0043, p0074, p0114, p0120, p0147, p0210, p0301, p0321, p0326, p0340, p0391, p0404 and all the pictures. `text_widths.py` listed p0158, p0287, p0365, p0391: a plate, two pages with pictures and a
short last page, none cropped. Verdict: passes; clean type, **not hard**.
Problems: p0147 (p. 131) has an ink stroke across parts of two lines (“stench”, “bullock fallen” readable or nearly so) and a smear on “perhaps”: check on a crop.
p0120 (p. 104) has a small blot between “several” and “hotels”. Neither hides a word completely. Some rectos have narrow inner margins, no letters lost on the pages looked at.

## Plates and pictures

23 listed pictures + the map (not listed) + the publisher’s device; no head-pieces or tail-pieces. Crops in `images/`, all looked at; five turned upright (R).
p0006 Chasm in Waipio Valley (frontispiece) · p0016 map with route · p0052 Piccaninnies after Tea · p0084 The Barron Falls (700 feet), with an N.B. line ·
p0158 A Fig Tree (list: “A Big Tree”) · p0169 Malays Picking Tobacco · p0178 Falls on the Bloomfield River (180 ft.) · p0192 Kalidoli · p0226 Fijian Damsels ·
p0242 Some Fijian Men · p0248 R, no printed caption · p0255 Fijian funeral, no printed caption · p0276 R A Village on Ovalau. (The Yaqona Plant.) ·
p0281 An Oil Spring · p0287 Tawhaio · p0307 Hula Dancers · p0320 Ex-Queen Liliuokalani · p0330 Princess Kaiulani · p0331 R Hawaiian Foliage ·
p0358 R The Waimanu Valley, Hawaii, 1891 · p0361 Fall in the Waimanu Valley · p0365 A house at Hilo · p0381 R Hale Pohaku · p0394 The wives of two Chinese planters …
Full-page plates: p0006, p0016, p0084, p0158, p0248, p0276, p0331, p0358, p0361, p0381; the rest are printed in text pages, some in the middle of a sentence.
p0248 is “Negotiating the Sigatoka” and p0255 “Fijian Funeral” in the list only; the Google copy has no caption on p0248 either.
Handwriting inside the drawings p0178, p0248, p0255, p0361 and p0381 is in the crops: not text to transcribe.
Cover: `cover.jpg` is the front cover (title clear; a library label at the lower left).

## Decisions

- (assumed) `authors` gives the pseudonym only. The attribution to Thomas Eykyn comes from the queue row and was not verified; the dedication “to … my mother” is followed by the initials S. K. S.
- (assumed) `frontispiece` lists both p0006-1 and the map p0016-1; otherwise the map falls in the list of illustrations and is left out of the reading editions. Look at where it goes.
- Attribution (2026-12-23): only a bookseller’s listing and a surfing-history site name Rev. Thomas Eykyn; IA’s and Open Library’s records give the pseudonym alone. No library record found, so it is not mentioned on the page.
- Map: `frontispiece` puts it at the top of the page of Part I (said in `notes_on_text`).
- Contents: five parts (III (A), (B) and (C) side by side, as printed) with the chapters nested; “Parts of the Pacific.” above Part I is a `front` division. `period` “about 1891”, from the dated drawings; New Caledonia added to `data/places.json` and to `regions`.
- Spot-read (2026-12-23, crops): tess.txt: all 25 passage items false (leaders on the contents pages, four short last pages and a sideways plate that tesseract did not read), two of the 64 word items real misprints. p0147’s ink hides no word. Corrections marked on p0046, p0107, p0115, p0119, p0122, p0185, p0196, p0298, p0323, p0341, p0350, p0359. Compounds printed both ways in mid-line are kept as printed; `keep_hyphens` p0033, p0173, p0348. Left as printed: “mimisa”, “versicals”, “protegé”, the comma after the caption “Hale Pohaku,”.
- `period`: the book gives few dates. Drawings are dated 1891 (p0358; December 1891 on p0381); p. 118 mentions the wreck of the *Quetta* and p. 170 a great labour strike as he left Queensland (probably the strike of 1890, not named with a year).
- New Caledonia (a short visit, pp. 171–173) is not in `data/places.json`, so it is not in `regions`.

## Runs

| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|
| Set-up: scan check, crops, Drive cache | 2026-12-23 | Opus subagent | 412 | – | 39 parts in Drive, fetched back and compared: identical |

## Versions

| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|
| 1 | 2026-12-23 | PASS tools@27053c238, 0 waived | re-transcription 0 errors / 21 pages / 7,131 words | first publication; 12 printed misprints marked |
