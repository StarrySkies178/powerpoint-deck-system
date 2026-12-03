A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- bp-114 (2x3 titled boxes, 24 shapes, 12 slots) at its bbox (0.75, 2.08, 9.33, 4.87 in), scale 1, colours and fonts "original". A refilled with 12 x "…"; B drop([20, 21, 22, 23]) (respace off), refilled.
- Frame: frame_object(".../BearingPoint-diagrams.pptx", 114, "bp") at (0, 0, 10.83, 7.5), layer="back": logo picture, gold rule, "INDUSTRY NAME 114".
- Title from L.start({title, deckFrame: true}) with an in-memory profile (10.83 x 7.5 page; title as the source placeholder: 28 pt bold black, bottom-anchored). Nothing redrawn, no generator.
A matches original.png almost exactly (1 px anti-alias edges at 1920 px).

## Build B
"Storyboard: locker roll-out"; 5 boxes instead of 6 (bottom-right cell left empty); headers 1 Situation ... 5 Recommendation; 2-3 bullets each with invented figures. No hand fix.

## Tool gaps
1. extend(bp-114, n) for n = 4, 5, 7, 8, 9: NeedsGenerator "layout not a regular row/column -> textColumns" (a 2x3 grid is not handled). drop used instead.
2. extend(bp-114, 4, indices=[0, 8, 16]) (top row): headers narrower than their panels (2.01M vs 2.16M EMU) and shifted. Not used.
3. drop(bp-114, [20..23], respace=True) is wrong for a grid: it moved the top-right box down to the middle of its column, and its slots fell out of reading order. B uses respace off.
4. place sets wrap="none" on a slot box stored as one line, so one long paragraph ran out of its box; the key question was written as two bullets.

## deck_lint (house style)
A 5 E / 3 W, B 5 E / 1 W (slide size, #B3B3FF #D0A660, title 28 pt black; warnings topic title, empty, thin / empty).
