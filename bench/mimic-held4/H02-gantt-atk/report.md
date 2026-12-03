A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Set-up
No AT Kearney profile: build.js calls L.P.useStyle() with an inline profile from original.json (10 x 7.5 in, title x 0.267 / y 0.838 in, 24 pt Arial black not bold), then L.start without ref. Frame: frame_object("/tmp/conv/AT-Kearney-charts.pptx", 12, "atk") at (0, 0, 10, 7.5), layer="back": logo/rule picture, note and source, footer, page number.

## Stored objects placed
- A: atk-012 whole at its bbox, scale 1, colours and fonts "original" (table, 6 bars, 3 triangles, sub-heading, "Mekko & Gantt charts" tag). Fix: the "Steering committee" cell (a level-2 paragraph) wrapped with the deck's indent; set_texts(fixed={"Steering committee": [{"lvl": 0, ...}]}) moved it to level 1 but copied the first level-1 paragraph in the object (the white header cell), so set_cell_style([(7, 0)], like=(1, 0)) gave back the black bold look. A matches the original; item text about 2 px higher in its cells.
- B: atk-012's parts placed one by one with element(): tag (11) and sub-heading (7) refilled; table (0) grown with table_size(rows=9), refilled, set_cell_style on both milestone rows, placed keep_aspect=False at y-scale 0.9375; bar (1) placed 6 times at new dates; triangle (8) 4 times at new months; frame note and source refilled (fixed={0: ...}). Nothing redrawn, no generator.

## Build B
New title, tag, sub-heading, column heads (Workstream, Jan to Jun), 6 workstreams with sub-bullets, note, source; new bar dates and milestone months. One row more: a second milestone row "Board approval" with its triangle. Table text 14 -> 13 pt from the scaling; two sub-bullets shortened (wrapping pushed bars out of line). Bars and triangles positioned from the table grid by the build: they drift if a cell wraps.

## Tool gaps
None blocking. set_texts with {"lvl": n} copies the first paragraph at that level anywhere in the object (here the white header cell); fixed with set_cell_style. Gantt bars are not tied to the table: a Gantt re-count is placed by hand from the grid (element() + place), not by extend.

## deck_lint (house style)
A and B: 5 E (4:3 size, #9B1717, title black not bold, "Arial " with a trailing space in the deck's text), 5 W (margins 0.27 in, 8 pt footer and source, thin).
