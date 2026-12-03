A: built
B: built (values held to the stored bars' ratios; see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Both builds: L.start({ref: "McKinsey-frequently-used", title: "", deckFrame: true}) (the original's title is empty); build.py places:
- Frame: frame_object(McKinsey-frequently-used.pptx, 274, "mck") at (0, 0, 9.799, 7.351), layer="back" ("Unit of measure", footnote, "274"); footnote refilled with set_texts(fixed=...), one tab per line. The conversion's own tabs put "*" and "Footnote" ~1 in apart in LibreOffice, as the converted deck's own render does.
- mck-274 (row labels, 3 column headers, 3 rules) at its own bbox, scale 1, colours/fonts "original"; all 8 slots refilled (labels 2-5 as 3 runs, 16/24/16 pt, to keep the wide "Label  2" spacing).
- mck-274c1/c2/c3 (vectorised bar charts) in the source's three OLE frames (x 1.825 / 4.393 / 6.962, y 1.889, 2.387 x 4.043 in), colours/fonts "original", scale_text=False.
- Nothing redrawn; no generator. A matches closely; differences: bar axes thin instead of ~2 pt, numbers in Arial without the original's wide letter spacing.

B: new unit line, footnote and source; headers "Minutes to resolve*", "Cost per request, USD", "Volume, thousand"; rows Complaint / Refund / Card block / Address; one row fewer (5 to 4): drop(mck-274, [4], respace=True), drop(chart, [0, 6], respace=True) on each chart, numbers via set_texts(fixed=...) 28/21/14/7, 12/9/6/3, 16/12/8/4. "Address change" touched the axis (shortened); numbers longer than 2 characters made set_texts widen the box left over the bar; the bottom label sits ~0.04 in low against its bar (stored box sizes).

## Tool gaps
1. Bar lengths (B): no store tool changes a bar's length in a vectorised chart (set_chart_data is for native charts; extend(mck-274c1, 4) raises NeedsGenerator), so B's values keep the remaining bars' ratios (4:3:2:1).
2. Dropping a middle bar (B): drop(mck-274c1, [1, 7], respace=True) closed the gap and re-centred, but the bar above the gap moved down ~0.5 in while its number label stayed. Only the top bar drops correctly.
3. Line weight (A): the stored axis line is a hairline (1080 EMU); _original_line_widths raises it to 0.75 pt; the original is ~2 pt; no tool sets one part's line width.
4. Text scaling (A, documented option): the vectorised charts' stored ext is 1.31x their chExt, so place() shrinks 15.7 pt numbers to 12 pt unless scale_text=False.

## deck_lint (house style, no profile)
- A: 2 E (slide size 9.80 x 7.35; no title, as the original), 7 W (5 margins, empty 49%, thin).
- B: 2 E, 6 W. No pictures embedded.
