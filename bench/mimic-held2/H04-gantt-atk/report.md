A: built (Gantt bars and milestone triangles hidden behind the table: tool gap 1)
B: built (one activity row more; the same bars hidden; new bar timings blocked: gaps 1, 2)

(Saved by the coordinator from the builder's reply: subagents may not write report files.)

Both builds native and editable. No part redrawn by hand, no generator used to get round a gap.

## Objects placed
- atk-011 (whole object: native table, heading box, crumb "Mekko & Gantt charts", 5 bar lines, 2 line-ends, 3 milestone triangles). A: as is with colours and fonts "original" at its source box (0.267, 0.153, 9.463 x 6.514 in). B: table_size(rows=8) for one more activity row, then set_texts on the crumb, heading and every cell, placed at the same box with keep_aspect=False, scale_text=False (taller table squeezed in height, type not shrunk).
- Frame: frame_object("/tmp/conv/AT-Kearney-charts.pptx", 11, "atk") (logo and red rule picture, footer "A.T. Kearney Format_Library_MS2010", page 11, notes and source box). A: at (0, 0, 10, 7.5), layer="back". B: notes and source refilled with set_texts, placed at the frame's re-measured bbox.
- Title from bench_lib L.start (10 x 7.5 in) with a profile written from original.json: Arial 24 pt black not bold, left 0.267 in, top nudged up 0.047 in.

## Build B
Title "Fund commitment work plan – weeks 11 to 20"; crumb "Fund pipeline"; heading "Commitment plan for two new fund investments"; header row "Workstream¹ / Stage / Phase 1: screen / Phase 2: commit", weeks 11 to 20; 6 activity rows instead of 5; notes "Includes co-investment workstreams", "Source: team analysis".
- The "Legal close" status cell left empty (gap 3).
- After set_texts the frame's bbox is re-measured from its shapes (y from 0.35 in); placed at its own bbox (plain use of place).
- Bars and triangles keep their stored positions (hidden anyway, gaps 1 and 2).

## Tool gaps
1. place() stacking of tables: place(OUT, 1, get("atk-011"), box, colours="original", fonts="original") takes the table's graphicFrame out of the object and inserts it after the group holding the other shapes; the opaque table (fill EFEEEC) covers the 5 red bar lines, a line-end and the 3 milestone triangles (in the source the table is the second shape, behind them). layer= only places the whole object. Placing pieces one by one fails: place(..., element(obj, 4), ...) raises ZeroDivisionError (a bar line has height 0). Blocks the bars and milestones in A and B.
2. No store tool moves or resizes one element of an object (B needs bars and milestones at new weeks and rows; extend covers only regular rows, columns and rings; transform and recolour_elements do not move). Blocks new bar timings in B.
3. set_texts on an empty table cell: new text takes the cell's endParaRPr (sz=1800, 18 pt), not the table's 14 pt body format. Blocks the status of B's 6th row (left empty).

## deck_lint (house style; no AT Kearney profile)
A and B: 5 E (10 x 7.5, deck red 9B1717, black non-bold title, "font: Arial " with a trailing space from the original fonts), 5 W (0.27 in margin, 8 pt footer and notes from the deck's frame, thin text).
