A: built ("Plan" on one line where the original wraps)
B: built (section labels not changed: gap 1; one bar fewer)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
14.04 x 7.90 in. L.start with deckFrame and no source line (the frame carries it; a first draft had it twice). frame_object(Templates/Case-2019-Bainology.pptx, 27) at full slide size, layer back (title band, rules, BAINOLOGY logo, source); case19-bainology-027 (whole Gantt, 93 parts) as is, own bbox, original colours and fonts; milestone triangles are pictures as in the source. Render at 96 dpi almost the same as original.png (mean grey difference 10/255); the legend shows "Plan" on one line where the original wraps to "Pla/n" (place()'s short-label no-wrap).

## B
Title "Appendix 7, 2024-2028 Membership and Online Store rollout"; set_texts(fixed=) refills years, headers, 9 task labels, bar labels, teams, legend, 4 milestone dates and captions (superscripts and the tab-spaced label keep their format); drop(obj, [30, 31]) removes the bottom row's last bar (respace off: bars sit on the time axis).

## Tool gaps
1. set_texts on the section-label box (fixed 8: 3 text paragraphs with 10 empty spacer paragraphs between): only the spacers before and after the text are kept; the middle ones are rebuilt in the text paragraphs' format (13 pt fixed line spacing, spcBef lost), so the blue band comes out about 0.8 in short and the labels move off their rows. B keeps the original section names.
2. drop(obj, Coproducer row, respace=True): moved only some parts up (lower bars, team labels, captions), leaving the grid and dashed milestone lines (one group), the multi-paragraph task-label and section boxes and the triangle group; rows and grid no longer line up. Not used.
3. extend(obj, n) on 027 raises NeedsGenerator("gantt").

## deck_lint
Plain: A 8 E 0 W, B 8 E 3 W (house vs deck look). Measured profile: A 3 E 1 W (6 pt text, Arial MT, YaHei UI), B the same plus 3 "tight" warnings (no overflow in the render).
