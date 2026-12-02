A: built
B: built (partial: the revenue bridge still shows the original numbers, tool gaps 1-3)

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

## What was placed
- case22-beaninnovator-017 (whole slide object, 72 shapes, both native charts chart1 and chart2).
  - A: as is at its own size and position, place(..., colours="original").
  - B: the same object refilled: set_chart_data(chart1) with 6 years instead of 5 (2027E added) and new values for 3 renamed scenarios; set_texts on 41 text boxes in reading order (multi-run boxes keep their red/bold runs); placed with colours="original".
- Parts 017c1 and 017c2 not placed separately (the same charts as inside 017).

## Redrawn instead
- Title and source line: not in the stored object, no style profile, and the house title placeholder ignores colour, size and position overrides (renders navy 24 pt, wrapping), so plain pptxgenjs text boxes in the original's look (25 pt bold black Arial at 0.44 / 0.43 in; source 9.5 pt black). No store object holds these. Nothing else redrawn.

## Remaining differences in A
- Soft drop shadows under the left assumptions panel and the "Key Assumptions" tab missing (the object uses effectRef to the theme; the house theme has no shadow effect styles).
- Page number 1, not 17.
- The faint screenshot noise along the foot of the original not reproduced.

## B
- New content: tea-line forecast 2022E-2027E, Downside / Base / Upside; CAGR (21-27E) ~30.1%; new title, breadcrumb, assumption texts, driver callout, source; one item more: a sixth year (2027E) in the native clustered chart.
- Revenue bridge left with its original data and heading (2021 to 2026, 7.0 / 6.0 / 1.9 / 10.4): see gaps.
- The duplicate row of year labels under the chart emptied (set_texts ""); the chart's own axis labels carry the years.
- Shortened by hand to fit (content choices): "Office channels", "Loyalty", "Tea share of total sales".
- set_chart_data writes number format General (9.0 shows as "9"); B's values chosen with non-zero decimals.
- "+ Price" is a stored picture fragment inside the object, left unchanged.

## deck_lint (house style; no profile for this deck)
- A: 6 E (off-palette deck colours x4, title #000000 vs house navy, 7.5 pt "Timeline" crumb), 14 W (tight boxes from the stored object, one picture slightly past the left margin).
- B: 6 E, 9 W, same kinds. All from matching the original.

## Tool gaps
1. **set_chart_data on the waterfall (chart2 of 017, also 017c2): value labels not updated.** set_chart_data(obj, cats, [base, Total, Increase, Total], chart="chart2") updates the bars and workbook, but the labels stay the old fixed text (7.0, 6.0, 1.9, 10.4): per-point c:dLbl rich text on the line series "Total", not rewritten; a new fifth point gets no label. Needed: new bridge values with matching labels and one more step. Blocks B (the bridge).
2. **set_chart_data with fewer series crashes.** set_chart_data(obj, cats, [3 series], chart="chart2") gives ValueError: Element is not a child of this node (surplus series removed from the first series' parent barChart; this one sits in lineChart). Blocks B.
3. **No store route to leave one part of an object out.** element(obj, i) then place(...) for each part except the chart: ZeroDivisionError on the zero-height dashed rules (cxnSp, h = 0). Blocks B: the bridge stays with its original data.
4. **extend on the duplicate year-label row moves an unrelated shape.** extend(obj, 6, indices=[37, 38, 39, 40, 41]): 6 boxes at half width, but the waterfall heading "Revenue breakdown in base scenario in 2026" (shape 43) taken into a year label's unit, shrunk and moved to the centre. Blocks B's 6-label row; the row was emptied instead.
5. **Minor: set_chart_data resets number format to General** (whole numbers lose ".0").
