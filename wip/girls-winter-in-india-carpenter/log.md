# A Girl’s Winter in India — Mary Thorn Carpenter (1892)

IA: girlswinterinind00carp (UNC Chapel Hill copy, 500 ppi jp2, 296 leaves).
Eligibility: re-checked 2026-12-03: pg_catalog.csv (pglaf mirror): nothing by her; web search: the IA scan, a Princeton Theological Seminary record of the same scan, a Scroll.in article quoting short passages.

## Status
Stage reached: (a) scan checked, page map written, Drive cache complete, Opus draft of leaves 10, 13–286 running.
Next step: after the draft, `grep -l 〓 draft/*.txt`, normalize, Sonnet corrections, review, judge (workflow §2–3); crop the frontispiece, 11 plates (six sideways) and the cover from full-size leaves. Page images: `python3 tools/drive_cache.py fetch wip/girls-winter-in-india-carpenter/source.json $S/carp/pages`.

## Page map
p0000 hidden · p0001 cover (title readable: cover.jpg) · p0002 pencilled gift inscription (not typed) · p0003–p0009 endpapers, blanks · p0010 frontispiece “An Indian Rajah” · p0011–p0012 hidden re-shots with tissue guard · p0013 title · p0014 verso (copyright 1892; University Press, Cambridge) · p0015 dedication “To my Father” · p0016 epigraph · p0017–p0021 Contents pp. vii–xi · p0022 blank · p0023 List of Illustrations · p0024 blank · p0025 = p. 1: the book's title above Chapter I · 16 chapters: I p0025, II p0036, III p0048, IV p0058, V p0081, VI p0100, VII p0128, VIII p0150, IX p0170, X p0190, XI p0204, XII p0227, XIII p0235, XIV p0244, XV p0260, XVI p0276 · p0286 p. 240 The End · p0287–p0290 endpapers, back cover · p0291–p0295 hidden cards. No index, no advertisements.
Offset +24 at p. 1, +2 after each plate leaf and its blank (to +46 at the end).
Plates (blank verso beside each): p0084 Road-Makers (sideways) · p0112 Coolin Brahmins · p0119 A Mission-School Girl · p0130 Women carrying Water (sideways) · p0135 A Bullock Cart and Shanker (sideways) · p0145 A Native Hindu Family (sideways) · p0247 Ruins of Temple near the Kootub · p0255 Nautch Girls · p0262 A Grain Bazaar · p0269 Gateway Maharajah's Palace (sideways; caption at the edge, readable) · p0278 An Ekka, Jeypore (sideways). Blanks: p0083 p0111 p0120 p0129 p0136 p0146 p0248 p0256 p0261 p0270 p0277.
Special: numbered footnotes (pp. 75, 98, 105, 131, 137 …); dated diary lines set right; verse in small type; a price table p0191 (p. 155); a shop card (p. 47) and a notice (p. 124); printed music with Hindustani words pp. 184–188 (p0220–p0224: pictures, words in the description, per lessons “Printed music”); accented French and Indian words; two-line drop initials.
Scan check (Opus subagent, 2026-12-03): all 8 sheets, every folio by tesseract (11 by eye), the scandata gap p0083–p0112 complete, about 15 leaves at full size: good. The session looked at p0001, p0010, p0013, p0025.

## Decisions
- Crops (Opus subagent, 2026-12-03): cover (red cloth, whole leaf), frontispiece and 11 plates in colour (no --gray), six sideways turned with --rotate 270; music p0220-1, p0221-1, p0221-2 (a footnote's music, no words), p0222-1, p0223-1, p0224-1 (--gray). Captions as printed: AN INDIAN RAJAH · ROAD-MAKERS · KOOLIN BRAHMINS (the list prints “Coolin”) · A MISSION-SCHOOL GIRL · WOMEN CARRYING WATER · A BULLOCK CART AND SHANKER · A NATIVE HINDU FAMILY · RUINS OF TEMPLE NEAR KOOTUB (no “the”) · NAUTCH GIRLS · A GRAIN BAZAAR · GATEWAY, MAHARAJAH'S PALACE (cut at the scan's edge; punctuation unsure: the list of illustrations settles it) · AN EKKA, JEYPORE.
- Words under the music as read by the crop subagent (check against the draft's descriptions): p0220 “Yí-shụ́ Ma-síh me-ro prá-na ba-chai-yá,” · p0221 “prá-na ba-chai-yá. Yí-shụ́ Ma-síh. / I. Jo pá-pí Yí-shú ka-ne á-we. Yí-shú / hai wá-kí muk-ti ka-rai-yá, muk-ti ka-rai-yá.” · p0222 “Kyúṉ ma-na bhú-la hai yih san-sá rá, sá-rá / Ma-na ma-ta de ṭu-ka ka-ra le gú- / zá-rá, zá-rá Kyúṉ ma-na bhú-la hai / yih san-sá-rá Kyúṉ ma-na bhú-la hai.” · p0223 “Uṭh mu-sá-fir . . kar tai-yá-rí ab to kuchh din / bhí na-híṉ hai Dil ka-híṉ dí-da ka-híṉ aur / ash-ka án-khoṉ meṉ na-híṉ hai. Uṭh mu-sá-fir . . . / kar tai-yá-rí ab to kuchh din bhí na híṉ-hai.” · p0224 “1. Lag ra-ha hai chal cha-lá yán rát-o-din / yak sáṉ ba-rá-bar Mau-ta ká ḍan- / ká ba-je . . hai kyá tu-jhe kuchh g̣am na-híṉ hai.” (ṉ = n with a line under; ṭ ḍ ụ g̣ = dot under). Printed with spaced hyphens.

## Runs
| Stage | Date | Model | Pages | Cost $ | Notes |
|---|---|---|---|---|---|

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
|---|---|---|---|---|

## Known issues
