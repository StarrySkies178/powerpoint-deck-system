A: built (title wraps to 3 lines: gap 1)
B: built (one bullet more; the box count could not change: gaps 2, 3)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
L.start(ref, deckFrame): no profile, so the title look is measured from slide 3. frame_object(Templates/Case-2022-BeAnInnovator-GenkiForest-rebuilt.pptx, 3, "case22-beaninnovator") at (0, 0, 13.333, 7.5), layer back (source line, page number); case22-beaninnovator-003 (whole slide, 63 shapes) as is, own size, original colours and fonts. Matches original.png almost exactly apart from the title.

## B
Same objects and placement; every text refilled with set_texts(fixed=) (fictional "Lumi Tea" case); frame source refilled. Count change: the Consumer box has 3 bullets instead of 2. Longer labels in fixed-width left-anchored boxes ("Growth Plan" in the band) sit about 0.2 in right of centre.

## Tool gaps
1. Title: bench_lib.start -> P.frame -> the measured profile's title placeholder (w 12.23 in, 24.5 pt) always wraps; the source title is a wrap="none" box with two paragraphs whose first line is wider than the box, so line 1 breaks and line 3 runs into the Goal bar. No option to turn wrapping off. Blocks an exact A.
2. extend(o, 4 or 2, indices=[8, 6, 7]) on the top row of three analysis boxes: columns=False moves only the grey headers and labels (bullet boxes stay; the 4th copies "Competitive Landscape" over the 3rd column); columns=True takes every part in the column down to the bottom of the slide, duplicating strategy columns. indices [2, 5, 4] or [13, 14, 15] raise NeedsGenerator (issueTree).
3. drop(o, [7, 30, 33], respace=True) (Consumer column) and the Price column: parts removed, nothing closed up; _respace takes the item for a grid cell.

## deck_lint (measured profile)
A 3 E 13 W (title 3 lines, 6 pt page number from the frame), B 1 E 7 W.
