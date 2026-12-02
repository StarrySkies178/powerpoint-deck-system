A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- Frame: frame_object("/tmp/conv/Roland-Berger-modules.pptx", 116, "rb") at (0, 0, 10.835, 7.5), layer="back": logo, top rule, footer "Module und Variations_E | 116". A and B.
- rb-116 (options-branch, 14 shapes): A as is at its bbox (0.924, 1.509, 8.826 x 5.155 in), colours and fonts "original"; B extended, refilled, placed the same way.
- Slide: build.js makes an empty slide at the source size (9907588 x 6858000 EMU) and saves with L.save (no RB profile; L.start would add a 16:9 slide, title and footer the original lacks). Nothing redrawn.

## Build A
Matches the original in layout, positions, sizes, colours (teal arrow with "……" box, six outlined option boxes with orange shadow edges, two squares, two curved arrows, red conclusion box, frame). Only the Chinese typeface differs here (no 仿宋_GB2312 on this machine; the runs name it).

## Build B
Fund-strategy content; left column one option box instead of two: extend(ob, 1, indices=[10, 9], strict=False). Header underline kept by passing run lists ["    ", "<title>"]; one space after each Wingdings bullet; two wordings shortened.

## Tool gaps and notes
- extend with strict=True refuses rb-116 (whole object, or indices for the left column, right column or top row): NeedsGenerator "layout not a regular row/column" -> 'converge' (paired boxes differ by about 0.08 in). strict=False (the function's own parameter) does it: n=1 left column clean (used); n=3 squeezes into the old span; n=3 top row also copies a small square under the arrow (wrongly taken into each unit). The builder counts strict=False as tool use, not a work-around.

## deck_lint (house style)
A: 6 E (slide size, the frame's vertical line off-slide, 仿宋_GB2312, #008080 and #FF0000, no title: all the source's), 1 W. B: 7 E (plus 楷体_GB2312), 2 W (thin; empty block where the removed box was).
