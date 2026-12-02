A: built
B: built (two parts left as in the original, see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- case21-whyconsulting-007 (284 shapes, 6 pictures, 2 native charts) at its own bbox, colours and fonts "original". B: set_texts refills 25 boxes (chart 1 title left); set_chart_data(chart="chart2") 4 bars -> 3 (2018/2020/2022: 33/38/46); the 6 pictures (persona column with baked text, A/B/C badges, a chart fragment) stay.
- Frame: frame_object(Templates/Case-2021-WhyConsulting-Pagoda-rebuilt.pptx, 7, ...) placed piece by piece with element(): footer rule, source pictures and texts layer="back"; traced logo pieces layer="top" (the grey KPC panel hid the logo with the whole frame at the back). B: set_texts(fixed=...) "Member survey", "Store interviews".
- Title: L.start with a profile measured by scripts/make_style_profile.py into prof/, corrected by prof/make_profile.py from original.json (title top 0.114 in, no profile title rule, no footer text, no page number).
- Nothing redrawn, no generator.
A: LibreOffice render matches original.png almost exactly (mean abs pixel difference 7.8/255).

## Build B
"Maple Bakery": new title, headers, three trend headings and readings (red runs kept), dashed side note, persona labels, four KPC headings and bullets, chart 2 retitled "Average spend per visit (RMB)". Count change: chart 2 one bar fewer (5 bars wrapped the year labels). One input error fixed (heading given as two items).

## Tool gaps
1. Count of KPC items or trend boxes: extend(obj, 3 or 5) -> NeedsGenerator "layout not a regular row/column"; with indices = the 4 KPC arrowheads only the arrowheads move (headings, bullets, dots stay: _units/_lane_units attach nothing to a 0.16 in arrowhead); with indices = the 3 trend boxes: n=2 stretches boxes with contents bunched at the top, n=4 overlaps and duplicates box B with its chart. B makes its count change with a chart bar instead.
2. Chart 1 cannot take new data: picture element 262 is a raster fragment of the old chart over native chart1; no store call removes one element, and element() pieces each carry both charts (place writes all). Chart 1 unchanged in B.
3. Text inside pictures (persona descriptions, "Head of the Family", parts of the source line): a limit of the stored content.

## deck_lint
A and B: house style 9 E / 2 W (6 to 7.5 pt source texts, 4 off-palette reds, title colour and weight, 2 low-res persona pictures); with the measured profile 4 E / 2 W. All from the original as stored.
