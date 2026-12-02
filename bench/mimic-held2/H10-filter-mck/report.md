A: built (page number misplaced by frame_object, gap 1)
B: built (same page-number defect; 7 outgoing arrows instead of 6)

(Saved by the coordinator from the builder's reply: subagents may not write report files.)

Both builds native shapes only. build.js makes the slide and title through L.start with mck.profile.json (scripts/make_style_profile.py on /tmp/conv/McKinsey-frequently-used.pptx; `page` set to null by hand, the page number coming from the deck's frame). build.py places the stored objects.

## Stored objects placed
- Deck frame: objstore.frame_object(".../McKinsey-frequently-used.pptx", 40, "mck"), layer="back", colours and fonts "original": unit line, footnote/source block, page number (the deck's hidden "McK Measure" and "McK Footnote" shapes come along). A as is at (0, 0, slide W, H); B refilled with set_texts(fixed={...}) (new unit line, footnote, source).
- mck-040 (cube, 17 incoming and 6 outgoing arrows, text slot) at its own box (2.236, 1.25, 5.316, 3.342 in), colours and fonts "original". A: slot "Text". B: explode() (arrows inside two groups), then extend(obj, 7, indices=<the 6 lower arrows>), slot "Investment committee screen".
- Redrawn by hand: nothing.

## Result
- A: exhibit, title, unit line, footnote/source match original.png apart from resampling; the page number "40" sits top left, wrapped "4/0" (gap 1).
- B: title "FUND SCREENING", unit "Number of fund proposals, 2026", new box text, footnote and source, 7 outgoing arrows (even pitch, same span, vertical lines). Same page-number defect.

## Handled in B
- extend on the object as stored raises NeedsGenerator ("NOT REPEATABLE": the arrows are inside groups and ungroup does not open them); after explode() with indices= (the route the error names) it works.
- extend(obj, 5, indices=...) (one fewer) gives the remaining zero-width arrow lines a width of 146031 EMU (they would slant): not used; 7 is clean.
- After set_texts the frame's box is no longer the full slide (gap 2); B places the refilled frame at that box (scale 1), every element where the deck has it. The builder asks whether this counts as allowed use.

## Tool gaps
1. frame_object: page number has no position (A and B). The slide's sldNum placeholder gets an empty spPr: ph_src takes the first sldNum placeholder, layout before master; slideLayout2's has an empty spPr and no lstStyle; the position (6870600, 6511680, 1866960 x 183240 EMU) and algn="r" are only in slideMaster1. Both builds carry the misplaced "40" as the tool gives it.
2. set_texts(frame, [], fixed=...) re-measures the object's box from its shapes (_store): [0, 0, 8959850, 6721475] -> [122400, 531720, 8618400, 6162840]; placed at the full slide, the refilled frame is stretched and shifted.
3. extend(mck-040, n) needs explode plus indices; with n below the count, zero-width lines get a width (slant). Not blocking.

## deck_lint
- Case profile: A 0 E / 3 W, B 0 E / 3 W (topic title, empty body, thin text: the template slide's own).
- House style: 4 E each (9.80 x 7.35, title 19 pt, black, left 0.13): the reference's look.
