A: built
B: built (the bubble-chart panel left out: gap 1)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- Frame: frame_object(Template, 4, "case21-chillchili") at (0, 0, 13.333, 7.5), layer="back", original colours and fonts (logo, rules, notes, source, page); B refills notes and source (fixed=).
- case21-chillchili-004 (whole slide: native bubble chart, native stacked column, native table, the deck's two pictures, labels, panel bands) at its bbox, scale 1, original colours and fonts; one set_texts puts back the legend title "Category" (emptied as filler).
- Title: L.start with deckFrame: true and a profile measured from original.png (Arial 26.5 pt, not bold, #070708, top-anchored) in the case folder.
- Nothing redrawn, no generator. A matches almost exactly (Calibri substituted here; one connector draws only its end dot in LibreOffice 24.2).

## Build B
New title, client and competitors (Greenland/GL, Orchard, Dingdong), positions, footprints, 8 row labels, 21 ratings (recoloured with set_cell_style), online shares, bar-chart subheading, % labels, notes, source; bar chart via set_chart_data(chart="chart2"): 100 / 12 / 7 / 81. One item fewer: 4 weakness callouts -> 3 (drop removed callout 4, its marks, table marker 4).

## Tool gaps
1. set_chart_data(..., chart="chart1") on the bubble chart leaves c:xVal, c:yVal, c:bubbleSize unchanged and adds c:cat / c:val after c:bubble3D (invalid for a bubble series). B leaves out the whole bubble panel (chart, labels, axes, dashed box, two picture fragments, the link to the table). No 004v* for the two pictures with legend and label halves.
2. drop(ob, [4, 13, 17, 47], respace=True): on the whole object it moved the grey table header band down (direction guessed from the dropped box's shape, wide -> vertical list); on the callout strip alone it moved nothing. B keeps a blank where callout 4 was.
3. extend(strip, 3): NeedsGenerator "no repeated part".
4. table_size(ob, rows=10 or 12) leaves rowSpan="4" on "After store": the merge breaks.

## deck_lint (house style)
A 10 E / 2 W, B 10 E / 1 W (marker digits 6.5 and 7.5 pt, Calibri, source colours, title look; low-res pictures; B: empty block where the bubble panel was).
