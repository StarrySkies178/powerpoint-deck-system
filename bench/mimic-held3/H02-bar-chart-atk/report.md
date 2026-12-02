A: built (copies original.png, whose charts are not slide 102's: see the first note)
B: built (new content, still 8 items: see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Bench fault found
In /tmp/conv/AT-Kearney-charts.pptx (LibreOffice 24.2 conversion) every slide links the same embeddings/oleObject1.bin and oleObject2.bin, so original.png of slide 102 shows the pie of slide 151 and the waterfall of slide 156 stretched into slide 102's chart frames. Slide 102's real charts are the butterfly bars stored as atk-102c1 and atk-102c2 (fits "Butterfly style", 8 rows, 8 pairs). The brief says match original.png, so A copies the picture. Tested: atk-102c2 at (0.887, 2.517, 3.646, 3.781) and atk-102c1 at (5.460, 2.528, 3.646, 3.770) place correctly, but each number then shows twice (the vectoriser kept atk-102's number labels inside the chart drawings). Coordinator: bench fault, not counted against the tools.

## Stored objects placed (A)
- Frame: frame_object(".../AT-Kearney-charts.pptx", 102, "atk") at (0, 0, 10, 7.5), layer="back": logo, red rule, notes and source, footer, page number.
- atk-102 at its own size (0, 0, 9.73, 6.20), layer="top": running head, headline, two chart titles, 16 number labels, native category table; set_texts fills the 8 table cells (stored empty), incl. "Category 2" in row 5 as shown.
- atk-151c2 (pie): 11 labels emptied, keep_aspect=False into chart frame 2's box (from atk-102c2's extents).
- atk-156c1 (waterfall): 7 in-bar labels emptied (fixed=), recolour accent1 <-> accent2 (green steps, red total as pictured), keep_aspect=False into chart frame 1's box.
- Title: L.start with an inline profile from original.json (10 x 7.5 in, Arial 24 pt regular black at x 0.267, top 0.84 in).
- Nothing redrawn. A differs: 5 dashed waterfall connectors the picture lacks; axis numbers 8 pt (place never sets below 8 pt) against about 6 pt condensed. Mean pixel difference 2.6/255.

## Build B
New title, running head, headline, chart titles, 8 categories (North ... Islands), 16 values, notes and source. Pie and waterfall drawings unchanged. Frame placed at its re-measured box after set_texts (0, 0.35, 10, 7.02 in).

## Tool gaps
1. extend(atk-102, 9 or 7): NeedsGenerator "bar-chart: only the labels repeat -> build by hand". table_size(rows=9) works on the table alone; the labels cannot follow. Blocks the count change.
2. extend on atk-151c2, atk-156c1, atk-102c1, atk-102c2: NeedsGenerator "chart: layout not a regular row/column".
3. set_chart_data on the vectorised charts raises StopIteration (no stored chart part): B's charts keep old shapes. (Should give a clear NeedsGenerator, not StopIteration.)
4. No store call removes one part of an object (waterfall connectors). Minor.

## deck_lint (house style)
A 6 E / 21 W, B 6 E / 22 W: page size, #9B1717 and #778242, title black regular, "Arial " with a trailing space from the master; warnings 8 pt text, headline at x 0.27, fill, thin B.
