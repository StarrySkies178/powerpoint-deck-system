A: built
B: built (one tool gap: the lower-right chart keeps its original numbers, see Tool gaps)

(Saved by the coordinator from the builder's reply: subagents may not write report files.)

# H01 combo-chart, case22-beaninnovator slide 14

## Build A (copy)
- case22-beaninnovator-014 as is (whole slide: 3 native charts, 44 shapes, 1 picture) at its own bbox (scale 1), colours and fonts "original".
- Frame: frame_object("Templates/Case-2022-BeAnInnovator-GenkiForest-rebuilt.pptx", 14, "case22-beaninnovator") at (0, 0, 13.333, 7.5), layer="back": footer rule, source line, page "14".
- Title from L.start with a profile from scripts/make_style_profile.py (prof/), edited: title 25.5 pt, top 0.235 in, x 0.394 in; its title rule, footer and page number off (the object and frame carry them). Title box 14.2 in wide with a break after "milk,", copying the original's first line running off the slide.
- The lower-right conclusion box and logo are one picture in the source (element 11), kept as that picture.
- Nothing redrawn by hand. Render matches original.png closely (LibreOffice wraps e.g. "43%" on one line).

## Build B
- set_chart_data on chart1 (stacked columns + Total): years 2023E-2027E, new Genki / others / total values; the red highlight on the last bar kept.
- set_chart_data on chart2, one bar more (5 -> 6): Dairy Drink 61.4, Soda Water 44.7, Tea Drink 35.2, Coffee 28.9, Juice 24.6, Others 11.8; first bar stays red.
- set_texts(obj, [], fixed={...}) by fixed_texts index: panel heads, chart titles, panel source, growth labels (58 / 242 / 120 / 70%), year row, market-share row (67 / 63 / 55 / 45 / 40%), two bullets; run formats kept.
- Frame refilled with set_texts(fixed={old source: new source}); placed at its own new bbox (placed at the full slide it came out scaled halfway down).
- New two-line action title (profB/: title box 12.6 in).
- B keeps the sparkling-milk topic on purpose (the conclusion picture and chart3 cannot change). Two long words shortened; the growth line is three drawn connectors, not chart data: growth rates chosen in the drawn line's order of heights.

## Tool gaps
1. set_chart_data(obj, cats, series, chart="chart3") (8 bars): values and workbook change but the 8 per-point labels are fixed text (c:dLbl/c:tx/c:rich: "55.3%" ... "3%") and stay. Blocks B's chart3 (left as stored).
2. No editable version of the conclusion picture (element 11, media bdca52ef2e9eaee9.png: text, footer rule, logo): no vectorised 014v<n>; no call removes one element. B's conclusion still names sparkling milk and BUBMILK.
3. set_texts on a frame_object re-measures its bbox (placing at the full slide scales it; its own bbox works).
4. Limit: fixed chart axis maxima (39.8, 75.8, 68.0); new values must stay under them.

## deck_lint
House style: A 8 E / 12 W, B 7 E / 11 W (title 25.5 pt black, 4 deck reds and browns, page "14" at 6 pt from the frame; A also the title box off the slide; warnings: boxes sized to the source fonts, 8.5 pt "Market Share of Genki"). With the profile: A 3 E (off-slide title, 6 pt "14", #2D3C3C), B 2 E.
