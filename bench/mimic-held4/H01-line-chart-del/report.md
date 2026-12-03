A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- del-078 (both native line charts, the right "Chart title goes here", the source line) at its bbox, scale 1, colours and fonts "original". A as is; B: set_chart_data on chart1 and chart2 (8 year categories 2019-2026, series Online / Retail / Wholesale), set_texts for the right chart title and source line.
- drop(del-078, [0, 1, 3]) (the chart title box alone) placed a second time at the left chart title's source position (x 396875 EMU, same y and size); B refills it. (element() brought both chart parts along unused, so drop was used.)
- frame_object("Templates/Deloitte-timesaver.pptx", 78, "del") at (0, 0, 10, 7.5), layer="back": footer text, page "78".
- Title ("Line charts" / grey "Two") from P.frame with the Deloitte-timesaver profile. Nothing redrawn, no XML patched.

## Build B
Title "Online revenue overtook retail" / "Eight years by channel"; chart titles "Revenue by channel, EUR m", "Customers, thousand"; new source; new data and series names; one item more: 8 categories instead of 7 (workbooks match). One title shortened (lint "tight").

## Tool gaps
1. Extraction: the left "Chart title goes here" box is not in del-078 (the instruction list holds "chart title goes here"; the right one survived because its text is split over two runs). Both builds place a second copy of the stored right box. Coordinator: reuse of a stored part, counted as a gap (extraction), noted as borderline.
2. Harness: L.start always draws the profile's footer and page number; with frame_object the footer was drawn twice ("1" over "78"). build.js copies L.start's lines with the profile's footer and page entries removed in memory; no framework file changed.
3. set_chart_data reaches data, categories and series names only: axis titles ("Axis Title" in B) and series colours for a 4th series are out of reach. Not blocking.
4. Stored series lines have no width: PowerPoint draws 2.25 pt, LibreOffice 24.2 thin; no store call sets chart line width.

## deck_lint (--profile)
A 0 E / 6 W (margins as source, 8 pt footer, page, source, topic title, thin); B 0 E / 5 W.
