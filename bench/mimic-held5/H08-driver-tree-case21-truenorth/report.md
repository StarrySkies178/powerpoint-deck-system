A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- profiles/Case-2021-TrueNorth-Xianfeng-rebuilt.profile.json measured with scripts/make_style_profile.py (title Arial 26.5 pt bold black at the deck's position), loaded through PROFILES.
- A: case21-truenorth-021 (full slide) as is at its bbox, colours and fonts "original"; frame_object(Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx, 21) at full slide, layer="back" (note, source, logo). Near-identical; title about 0.05 in higher.
- B, all from 021 and the frame: price block = 021 reduced by drop() to part 021p1's shapes, 2022E column dropped with respace=True, refilled (fixed=); volume block, chevron, "=" signs, corner = 021 minus price block, list and 2023E column (respace=False), refilled; growth list = 021 reduced to the list, 2023E row dropped with respace=True, refilled; frame: the "(1+1%)" picture fragment dropped, note and source refilled, at its own bbox.

## Build B
New title ("fresh fruit"), section labels, text driver labels ("Premium", "Input costs", "Healthier / eating"); years 2025E, 2026E and new consistent numbers; new note formula and source. One item fewer: 2 forecast years instead of 3 in every block and the list. "Cold-chain costs" shortened (overran its dashed box).

## Tool gaps
1. Driver labels inside pictures (parts 44, 45: "Increasing fruit quality", "product mix", "Income growth", "More fruit supply"): no 021v* for swap(); unchanged in B.
2. The left "2022E" header is traced glyph shapes (parts 7, 28, 31): not refillable; that column dropped instead.
3. drop(021p2, 2022E column, respace=True) splits the "=" sign (moves the upper bar, not the lower one just below the dropped span); respace=False used, leaving an empty strip before the chevron.
4. Part 021p1 does not match the slide (stored bold, no ds:f, other colour roles: Calibri bold placed with fonts "original"); 021's own shapes used.
5. extend cannot add a year: extend(021 or 021p1, 4) NeedsGenerator(issueTree); extend(021p2, 4) re-spaces the 3 header boxes into 4, the number columns stay at 3.

## deck_lint (house style)
A 7 E / 6 W, B 7 E / 5 W (4 deck colours, 3 title checks; low-res source pictures, tight, empty (B), thin).
