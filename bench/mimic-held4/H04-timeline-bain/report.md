A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- Frame: frame_object("Templates/Bain-concept-diagrams.pptx", 40, "bain") at (0, 0, 10.641, 8.141), layer="back", as is: red rule, footer rule and texts, page 40, TOR, Bain-Template, logo.
- bain-040 (whole timeline: 6 photos, gradient panels, month bar, orange markers, dotted leaders). A: 6 slots refilled with "Type text here / Or here / Or here", placed at its bbox, scale 1, colours and fonts "original".
- Drawn in build.js: slide size and title box from the source master's title placeholder (0.197, 0.064, 10.011, 0.99 in; Verdana 26 pt, second line 18 pt, black, middle). L.start not used (no Bain profile: 16:9 house frame); L.HOUSE.finalize with Verdana and the Bain colours.
- Left out: the hidden "BainBulletsConfiguration" box (1 pt white text; in no stored object).
A: no visible difference from original.png.

## Build B
"Fund III launch timeline" title; months -> quarters Q1 2027 to Q1 2028 (set_texts fixed=); 5 panels with new 3-level text. One item fewer: drop(obj, [8, 17, 26, 20, 19, 35]) (June bar, marker, leader, photo, panel, slot); placed at uniform scale 1.061 to fill the original width; scale_text=False (place's text scaling and autofit gave mixed 14/13/13.5 pt). Side effect: the Q1 2028 photo extends about 1 in past the shorter bar.

## Tool gaps
- extend(bain-040, 5 or 7): NeedsGenerator "timeline: layout not a regular row/column" (event panels alternate up and down with their own pitch). With indices = the 6 month bars, n=5 or 7 re-spaces bars, markers and bottom leaders but not photos, panels, top leaders (they come loose). B used drop instead; adding a period has no route without the timeline generator.
- place at scale != 1 scales text unevenly (autofit per box): scale_text=False used.

## deck_lint (house style)
A and B: 10 E (slide size, 6 pt footer texts x3, Verdana, #CC0000, title 26 pt black not bold at 0.20 in), 1 W (thin).
