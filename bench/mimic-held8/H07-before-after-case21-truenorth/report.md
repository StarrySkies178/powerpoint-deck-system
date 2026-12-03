A: built
B: built (with parts left out, see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Both builds: frame_object(Case-2021-TrueNorth-Xianfeng-rebuilt.pptx, 12, "case21-truenorth") at (0, 0, 13.333, 7.5), layer="back", colours/fonts "original"; case21-truenorth-012 (93 shapes) at its own bbox, scale 1, colours/fonts "original". Parts 012p3/p4 not needed.

A: 012 as is; the title comes from the object's own title box (harness started with title "" and deckFrame: true). The source title's first line runs past the slide edge (wrap="none"); the harness title placeholder wraps it (3 lines as one string; with "\n" at the source break, "community" on a line of its own) into "1 Front Distribution Center (FDC)". That heading and the white "Business" sit in the same stored OCR box as the title, so the box could not be dropped. A matches almost pixel for pixel (1 px from 721 vs 720 px height). Nothing redrawn.

B: title via the harness with a line break (two lines). All 45 text boxes refilled with set_texts (title, panel names MMP / OCS, business model, current situation, benchmark, flows, implications, takeaways); frame source via set_texts(fixed=...). One item fewer: the third "Current situation" item of panel 1 (label and traced icon) dropped with drop(respace=True); respace moved nothing (blank slot right of the row). "Users" too wide for its slot (became "App"); "Home" shifted in its no-wrap box (kept "End"). The implication text overflowed at first (shortened).

## Tool gaps
- swap / set_texts (B): panel 2's picture strip (pic part 37, 4.84 x 1.63 in) has text baked into the image ("- Sales based on production / - Next-day delivery / - KPC: Price &", "SKU", thermometers, housewife icon); no vectorised case21-truenorth-012v* to swap in. Dropped in B with its two continuation labels ("with more SKUs", "Variety"): panel 2's Business-model row has no grey box and bullets, its Current-situation row no icons.
- Same gap, partly: panel 2's flow picture (part 38) has "Regional Storage" baked in; kept, so that label is unchanged in B.
- drop(respace=True) (B): the Current-situation row did not close up; _respace read it as a grid cell (the dashed box in the Business-model row above counts as a sibling of the same kind). The same call on the Benchmark list closes up. Not blocking.
- Harness title (A): the deck-frame title placeholder cannot reproduce a no-wrap title whose line runs past the slide edge; the object's own stored title used instead. Not blocking.

## deck_lint (house style)
- A: 6 E (title 26 pt / #000000 / left 0.60 in; "title 4 lines" from the OCR box holding the FDC heading and "Business"; 7.5 pt "Flow of information"; #545F7D off-palette), 10 W.
- B: 5 E (same but no "title 4 lines"), 6 W.
