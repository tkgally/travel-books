# Trouble in the Balkans — John L. C. Booth (1905)

IA: troublesinbalkan00bootuoft (University of Toronto).
Eligibility: re-checked 2026-12-30 (pg_catalog.csv and one web search): no reading edition found; vetting of 2026-12-29 stands.

## Status
Stage reached: published 2026-12-30 (v1).

## Page map
Scan check 2026-12-30: **PASS, with two leaves taken from another scan.** All nine contact sheets looked at, 12 text leaves at reading size; printed
pages 1–280 (and vii–xii) all present, in order, none doubled or cut off. Two things in the list of illustrations are **not in this scan**:
the map of the Balkan Peninsula (facing p. 1; the item has no leaves 19–20) and the plate “The rugged fellows filed past …” (facing p. 18; a folding plate
photographed closed: p0039 and p0040 are its blank outside). Both are in the University of Michigan scan of the same edition,
`ahy8098.0001.001.umich.edu`: map = page n19, plate = page n39. That scan is pure black and white: the map is good, the plate has lost its
grey tones but the scene and caption are clear. The other two scans are black and white too (`troublesinbalka00bootgoog`: a blank page at the plate’s place, map not opened;
`dli.bengal.10689.2769`: its OCR has the plate’s caption, picture not looked at).
- To do in `book.json`: `source.extra_leaves` = p0018a (n 19) and p0039a (n 39), and a line in `notes_on_text`. Page images p0018a.jpg and p0039a.jpg
  were added to the working pages in the scratchpad: they must go into the Drive cache.
- **Transcribe: `5,8-9,11,13-15,17-18,21-38,41-43,45-47,49-73,75-85,87-119,121-123,125-127,129-145,147-179,181-219,221-247,249-255,257-263,265-282,284-285,287-317,319-338`**, and the two extra leaves p0018a and p0039a (a caption at most; `--pages 18` takes p0018a too, and `--pages 39` takes p0039a together with the blank p0039).
- p0001 cover; p0002–p0004, p0006, p0007 blank or library marks; p0005 half-title with a motto; p0008 frontispiece; **p0009 title page**; p0010 blank (library
  stamp); p0011 dedication; p0013–p0014 Preface (p. viii has a note marked with an asterism on the Kipling chapter headings); p0015 Contents; p0017–p0018 List of Illustrations.
- Chapters have a number and a motto, no title (except XVII): **Part I, Bulgaria, 1903**: I p0021 (p. 1); II p0036 (16); III p0060 (34); IV p0077 (49);
  V p0094 (64); VI p0113 (83); VII p0135 (99); Afterword p0153 (115). **Part II, Macedonia, 1904**: VIII p0156 (118); IX p0172 (134); X p0187 (147);
  XI p0206 (166); XII p0223 (181); XIII p0240 (198); XIV p0259 (213); XV p0274 (226); XVI p0292 (240); XVII The Dardanelles p0309 (257), ending p0328 (274).
- Index p0329–p0334 (two columns); publisher’s advertisements p0335–p0338; p0339–p0341 blank and library pocket; p0342 back cover; p0344–p0347 colour cards, white.
- Leaf minus printed page: 20 (p0021–38), 22 (41–42), 24 (45–46), 26 (49–72), 28 (75–84), 30 (87–118), 32 (121–122), 34 (125–126), 36 (129–144),
  38 (147–178), 40 (181–218), 42 (221–246), 44 (249–254), 46 (257–262), 48 (265–282), 52 (287–316), 54 (319–334).
- Leave out: 1–4, 6, 7, 10, 12, 16, 39, 40, 44, 48, 74, 86, 120, 124, 128, 146, 180, 220, 248, 256, 264, 283, 286, 318, 339–347.
- Illustration leaves: see the table. Full-page drawings on numbered pages interrupt the text (p. 3, 9, 17, 29, 55, 97, 101, 111, 127, 146, 149, 159, 187, 219, 245, 250, 271).
- Footnotes (seen on the sheets): p0068, p0069, p0081, p0102, p0154, p0190, p0202, p0210, p0213, p0215, p0232, p0241, p0250, p0265, p0273, p0287, p0291, p0304, p0314, p0320.
- Verse or set-off quotations: a motto under every chapter number, and p0033, p0106, p0115, p0118, p0121, p0156, p0157, p0167, p0173, p0205, p0222, p0269, p0275, p0276, p0322.
  Hotel rules, numbered, in italics: p0201–p0202. Rows of asterisks: p0152, p0327. Tables: none.
- text_widths flags looked at: chapter openings, plates, blanks, and pages a few pixels narrower; nothing cropped.

## Illustrations
73 pictures and the cover, all looked at after cropping; `crop_image.py`, `--gray` except the four coloured plates and the cover (the full leaves are in colour).
Sideways plates are turned upright. Neighbouring text or a caption inside the box was blanked on p0115-1, -2, -3, p0145-1, and p0255-1.
p0284-1 is the two halves of the folding plate (p0284 and p0285) joined; a narrow strip is lost in the fold and the join shows. Keep `[[image:]]` only on p0284.
p0285 has the credit lines, a paragraph in two columns, and the title “Bathing under guard: how correspondents are watched in Macedonia.” as its text.
Where the caption is hand lettering inside the drawing it is in the picture; no `[[caption]]` is printed.
Ornaments (`book.json` `ornaments`): p0156-1, p0328-1, p0334-1. The small type ornaments of the advertisements (p0337, p0338) are not cropped.

| File | Leaf | Printed caption | Alt text | Kind |
|---|---|---|---|---|
| cover.jpg | p0001 | front cover, title readable | Front cover: a Turkish cavalryman with a drawn sword on a galloping white horse | cover |
| p0008-1.jpg | p0008 | Main Street—Djuma, Macedonia. | A village street with carts, riders, and open shops, hills behind | coloured plate (frontispiece) |
| p0018a-1.jpg | p0018a | (none; title in the map: Map of Part of Balkan Peninsula) | Map of part of the Balkan Peninsula, from Montenegro and Bulgaria to Greece and western Asia Minor | folding map, from the Michigan scan |
| p0023-1.jpg | p0023 | A sing-song at sea. | A man singing on a ship while others play a violin and a banjo-like instrument | full page |
| p0029-1.jpg | p0029 | A smiling fat man sang heartily | A crowded hall of people at tables, a stout man singing on the platform | full page, sideways |
| p0035-1.jpg | p0035 | (none) | A Bulgarian soldier standing in profile, hands behind his back | in text, text beside it |
| p0037-1.jpg | p0037 | Sofia types. | Sketches of Sofia types: peasants, soldiers, a judge, a doctor, and a colonel | full page (hand lettering in the drawing) |
| p0039a-1.jpg | p0039a | The rugged fellows filed past the venerable Father and kissed a little cross which he held up to them. | Bearded men with rifles filing past a priest beside a railway engine | folding plate, from the Michigan scan (black and white only) |
| p0043-1.jpg | p0043 | Tartárcheff sat, leaning on his table, and talked quietly. | Photograph of Dr. Tartárcheff, a man with a moustache, seated | plate |
| p0047-1.jpg | p0047 | In a Bloomsbury Sitting-Room. (names over the heads, in the crop: Gen. Guerdjikoff. / Boris Saràfoff. / Dr. B. Tartárcheff.) | Three bearded or moustached men seated round a table | plate, sideways |
| p0055-1.jpg | p0055 | Cooking supper, Dragaleski. | A man crouching over a cooking fire in a dark monastery kitchen | full page, sideways |
| p0063-1.jpg | p0063 | (hand lettering in the drawing: “Antonio”) | Antonio, a man with a moustache, smoking a cigarette | in text, text beside it |
| p0068-1.jpg | p0068 | “A grinning peasant.” | Head of an old peasant with a moustache, grinning | in text, text beside it |
| p0071-1.jpg | p0071 | (none) | Two armed men walking, one with a rifle across his shoulders | in text |
| p0073-1.jpg | p0073 | An Insurgents’ Haunt and the Frontier Post at Guishevo. (one caption for both) | Photograph of a low tiled house and a white building with people outside | plate, upper picture |
| p0073-2.jpg | p0073 | (same caption) | Photograph of a track over a hillside with a few people on it | plate, lower picture |
| p0080-1.jpg | p0080 | (none) | A girl in a white kerchief and sleeveless jacket | in text, text beside it |
| p0083-1.jpg | p0083 | He read, on one note, the proclamation of Martial Law. | A town crier with a drum reading to a crowd in the street | full page |
| p0085-1.jpg | p0085 | (hand lettering in the drawing: “The Barnacle”) | Portrait of a bearded man in a felt hat | plate, upper picture |
| p0085-2.jpg | p0085 | Khadym Most. (italic) | Photograph of an old stone bridge over a river | plate, lower picture |
| p0089-1.jpg | p0089 | (none) | A driver standing in a carriage whipping his four horses, his cap flying off | in text |
| p0097-1.jpg | p0097 | (none) | Silhouette of four people with their heads together over a letter | in text |
| p0100-1.jpg | p0100 | (none) | Two refugee women, one with a child, sitting against a wall | in text, text beside it |
| p0107-1.jpg | p0107 | (none) | A cook stirring a large boiler | in text |
| p0115-1.jpg | p0115 | (none) | A laughing officer raising a glass | in text, upper right |
| p0115-2.jpg | p0115 | (none) | A bearded officer singing, glass in hand | in text, middle right |
| p0115-3.jpg | p0115 | (none) | An officer in profile raising a glass | in text, lower left |
| p0117-1.jpg | p0117 | (none) | Two men helping a wounded man along a street | in text (dotted ground) |
| p0119-1.jpg | p0119 | Mountain Battery on the March. | A mounted officer leading a column of soldiers and pack-horses | plate, sideways |
| p0123-1.jpg | p0123 | A Bulgarian Funeral. | Priests in black robes walking before a bier through a town | plate |
| p0127-1.jpg | p0127 | A Bulgarian Cemetery. (hand lettering in the picture: Bulgarian peasants celebrating “the ninth day”) | Peasants and a priest sitting on the grass among trees | coloured plate, sideways |
| p0133-1.jpg | p0133 | Market folk. | A man and two women in Bulgarian peasant dress | full page |
| p0137-1.jpg | p0137 | In a dark shed was a bullock upside down. | A bullock on its back in a blacksmith’s shed, its feet tied to a beam | full page, sideways |
| p0143-1.jpg | p0143 | (none) | A mounted policeman with a rifle, and a man on foot beside the horse | in text |
| p0145-1.jpg | p0145 | Down five hundred feet of toboggan shute. | Three men and their ponies coming down a steep slope | plate (caption in the notch of the picture, blanked in the crop) |
| p0149-1.jpg | p0149 | Round a rough table huddled a group of men. | Men sitting round a table in a low room with heavy beams | full page |
| p0156-1.jpg | p0156 | (none) | Boats with lanterns and musicians on a canal in Venice at night | head-piece of Part II (ornament) |
| p0160-1.jpg | p0160 | (none) | Sailors turning a hose on a bather on the deck of a ship | in text |
| p0162-1.jpg | p0162 | (none) | Heads of a woman and of a man in a very high collar, face to face | in text, text beside it |
| p0165-1.jpg | p0165 | Santa Quaranta. | A street with Albanians and pack-ponies, a cypress behind | full page |
| p0169-1.jpg | p0169 | “I am Engelish I am al-right.” | A traveller on a carriage sitting on a man in a cap marked “Guide” | in text |
| p0175-1.jpg | p0175 | (none) | A Greek soldier in a kilt seen from behind, a seated man beside him | in text |
| p0179-1.jpg | p0179 | An Ephzōn.—Drill order. (Ephzōn italic) | A Greek soldier in a kilt standing in profile with his rifle | plate |
| p0186-1.jpg | p0186 | (hand lettering in the drawing: “Contra-band?” “Oh dear No!”) | A man in a hat and overcoat with bulging pockets | alone on p. 146 |
| p0189-1.jpg | p0189 | A street in Salonica. | A crowded market street under awnings, with a loaded donkey | full page |
| p0191-1.jpg | p0191 | Abdul. | A Turkish soldier sitting under a street lamp with a rifle across his knees | in text |
| p0199-1.jpg | p0199 | (hand lettering in the drawing: The old and new gendarmerie) | A gendarme in a neat uniform and an old one in ragged clothes leaning on a sword | full page |
| p0211-1.jpg | p0211 | (none) | A peasant girl holding out her arm, another behind her | in text |
| p0213-1.jpg | p0213 | Anatolians. | Heads of three Anatolian soldiers in fezzes | in text |
| p0219-1.jpg | p0219 | Gentleman Joe. | A man in a fez and waistcoat leaning on a table | plate |
| p0223-1.jpg | p0223 | (none; title in the map: Journey from Uskub to Djuma) | Sketch map of the journey from Uskub to Djuma | map at the head of Chapter XII (a map, not an ornament) |
| p0225-1.jpg | p0225 | The collector. | A bearded man with a cloth over his head | in text |
| p0229-1.jpg | p0229 | To the haphazard beating of two large drums a line of men swung and leapt. | Two drummers and a line of men dancing | full page, sideways |
| p0235-1.jpg | p0235 | A “konak.” | Officials and visitors at a desk in a government office | in text |
| p0245-1.jpg | p0245 | The blue-eyed Bulgarian and “Pope” Damien. | Head of a man in a turban and of a bearded priest in a tall hat | in text |
| p0247-1.jpg | p0247 | For five minutes our fate hung in the balance. | Two travellers walking past a field, a ruined tower behind | plate |
| p0252-1.jpg | p0252 | (hand lettering in the drawing: Schlummerlied.) | A donkey and a group of people squatting round a light outside a hut | in text |
| p0255-1.jpg | p0255 | Thrust a great gaudy revolver in the American’s face. | A kneeling man in a fez pointing a revolver at a traveller in a wide hat | plate (caption in the notch of the picture, blanked in the crop) |
| p0261-1.jpg | p0261 | A “Vlach.” | A Vlach in a long coat beside his loaded pony | in text |
| p0263-1.jpg | p0263 | A Wayside Fountain. | Riders and people on foot resting at a fountain below hills | coloured plate, sideways |
| p0267-1.jpg | p0267 | One of them jumped forward and demanded passports. | A man with a rifle walking forward from a group sitting under trees | full page |
| p0271-1.jpg | p0271 | Macedonian plough and harrow. | A wooden plough and a harrow of branches | in text |
| p0279-1.jpg | p0279 | (none) | Returning refugees with their bundles and a pony | in text |
| p0284-1.jpg | p0284 | A page from The Graphic. (By courteous permission of the proprietors.) above; the rest is on p0285 | Two men bathing in a river, watched by soldiers on the bank | folding plate, sideways, both halves joined |
| p0289-1.jpg | p0289 | “Ce n’est pas ma faute!” (italic) | A man in a long coat and fez with his arms spread before two travellers | in text |
| p0293-1.jpg | p0293 | (none) | A horseman at a gallop turning in the saddle, a dog below | in text |
| p0297-1.jpg | p0297 | Kremen. | A man carrying a beam up to a house being rebuilt among ruins | full page, sideways |
| p0302-1.jpg | p0302 | Clutched it in both cotton-gloved hands and pulled. | A policeman firing a pistol held in both hands | full page |
| p0311-1.jpg | p0311 | The colonel in sight. | Two men in Albanian dress on a ship’s deck, others behind them | in text |
| p0313-1.jpg | p0313 | Turkish women. | Four Turkish women in head-cloths sitting on a deck | in text |
| p0317-1.jpg | p0317 | The Dardanelles. | Men and boys on a small landing stage beside blue water | coloured plate, sideways |
| p0325-1.jpg | p0325 | Threshing at Thymbra. | Horses galloping round a threshing floor | full page, sideways |
| p0328-1.jpg | p0328 | (none) | A small steamer on a calm sea at sunset | tail-piece (ornament) |
| p0334-1.jpg | p0334 | (none) | Printer’s device of the Chapel River Press, Kingston, Surrey | printer’s mark after the index (ornament) |

## Decisions
- Cover: the front cover (title readable). The frontispiece and the Balkan map stand on the title page and at Part I.
- Mottos set as verse under each chapter number; two part divisions.
- p0117’s picture moved after the paragraph that runs on over the page. [[corr]] (6), among them a missing full stop (p0163).
- Map and the folding plate facing p. 18 taken from the University of Michigan copy (`extra_leaves`); Drive cache part pages-027.

## Runs
Draft Opus, 312 pages, $20.51; re-transcription check 21 pages, $2.42. Scan check with crops, spot-read, and rendered look by Opus subagents; Drive uploads by Haiku (one by the session).

## Versions
| Version | Date | Preflight stamp | Audit | Notes |
| 1 | 2026-12-30 | PASS, 1 waived (printed dot leaders, p0011) | re-transcription 0 errors / 4,951 words | First publication. |

## Known issues
- p0284: the two halves of the folding plate are joined, a narrow strip lost in the fold.
- Printed as they stand: an unclosed quotation mark (p0077 motto), contents page number 193 for Chapter XIII (p. 198), “Opèra”, “Poupee”.
