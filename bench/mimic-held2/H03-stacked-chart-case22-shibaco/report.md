A: built
B: blocked

(Saved by the coordinator from the builder's reply: subagents may not write report files.)

## Build A
A/build.js makes one empty 13.333 x 7.5 in slide; A/build.py places:
- frame_object(Templates/Case-2022-Shibaco-GenkiForest-rebuilt.pptx, 14, "case22-shibaco") at (0, 0, 13.333, 7.5), layer="back": footer rule, "Source: SHIBA analysis", two logos, page number 12.
- case22-shibaco-014 (whole stored slide, 147 shapes) as is at its bbox (0.327, 0.383, 12.723, 6.333 in), colours and fonts "original": native stacked chart (editable), all text boxes, the circle around 94%, gantt bars and dotted lines, two pictures that are pictures in the source too.
Not used: 014p1 (its chart is a picture), 014p2/p3/p4 and 014c1 (inside the whole object), 014v3. Nothing redrawn, no generator.
Render vs original.png: the same slide (mean absolute pixel difference 10.5/255); the fallback font draws "②" larger.
deck_lint (house style): 6 E (4 deck reds and pinks off the house palette, title colour #000000, not bold: the original's), 4 W (chart at x 0.34 in inside the 0.40 margin, two tight boxes, topic title).

## Build B: blocked
No candidate.pptx; B/probe.py runs the calls B needs and prints where they stop. The chart cannot be refilled or lose one series; adding or removing a gantt section, risk row or key driver fails; a B without the chart panel is impossible (no tool removes one element; 014p1 carries the chart as a picture).
What worked: extend(014, 3, indices=[136,138,140,142]) takes the legend rows 4 -> 3 correctly; set_texts reaches every text box (56 bodies, no slots); the value axis is fixed (max 335.4), so total labels could stay level.

## Tool gaps
1. set_chart_data(014, cats, series) with new values and 5 series (blocks B): values and workbook update, but the last bar's data labels are fixed text in c:dLbl/c:tx ("164", "39", "18", "39", "39") and keep the old numbers (164 on a 170 segment). Neither set_chart_data nor set_texts reaches chart label text.
2. set_chart_data with 4 series (one fewer) (blocks B): drops series from the end, so the remaining four keep positions 0 to 3's formats; the red Sparkling Water series (#C62F1D) goes and the top segment turns pink. Needed: choose which series to drop, the others keeping their colours; recolour / recolour_elements do not act on chart parts.
3. extend(014, n, indices=...) (blocks the other count changes): on gantt sections [95,101,107] and risk rows [115,119,123] it moves only the indexed boxes (bullets, bars, dotted lines, mitigation text stay; text overlaps); on key drivers [11,10,16] and gantt bars it raises NeedsGenerator "layout not a regular row/column -> build by hand"; without indices extend(014|p2|p3|p4, n) raises NeedsGenerator and names no generator for stacked-chart.
4. No call removes an element from an object while keeping the rest in place (blocks a reduced B).
