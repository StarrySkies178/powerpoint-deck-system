A: built (gaps 1, 3, 4: fonts, plain title, breadcrumb)
B: built (the waterfall chart left out: gap 2)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
L.start(ref, title, deckFrame, crumb {current 2, sep " >> "}); frame_object(deck, 7, "case22-fusion") at (0, 0, 13.333, 7.5), layer back; case22-fusion-007 (whole slide: temple, icons, panels, foundation bar, dashed rule, native waterfall chart) as is, own bbox, original colours and fonts. Layout, shapes, colours and chart match the original almost exactly; differences: fonts, plain title, breadcrumb.

## B
All text refilled by set_texts(fixed=); one item more ("A3" in the left panel); the chart left out: drop(007, [63, 64]) (chart and dashed rule) and drop(frame, [1..8]) (the frame's second row of chart labels), placed at re-measured bboxes; an empty band about 12.5 x 1.3 in at the bottom. "Portfolio Renewal" is shorter than the text it replaces: a gap before the fixed "& Branding" glyph.

## Tool gaps
1. Fonts (A, B): place(fonts="original") / original_fonts sets 59 runs in Calibri, the source theme's minor font; slide 7 names Arial on its runs but the stored case22-fusion-007 has no ds:f records (all +mn-lt), so the Arial is lost.
2. Chart (B): set_chart_data(007, 5 categories) leaves the static per-point labels "8" and "6" (idx 1-2) as they are: a waterfall's labels show increments, not the plotted totals (15, 21), so they match no value and are not rewritten; idx 3 is rewritten to the cumulative total; a new 5th point gets the series default. Also: None writes "None" into the cache; the value axis max is fixed at 25.68.
3. Title (A): title runs passed to L.start / P.frame come out with an a:pPr before every run in one paragraph (invalid DrawingML), so the original's bold "RMB 21", "win", "war" were left out; title plain.
4. Breadcrumb (A, B): crumbLine styles from the profile's crumb, null for this deck (slide 7 holds only "Strategy Design"; neither object nor frame has it): regular light grey with a pale current step instead of bold grey with a bold red current step.

## deck_lint (house / measured profile)
A 8 E 6 W / 2 E 2 W; B the same (Calibri; off-palette A64B52; B "empty" for the band).
