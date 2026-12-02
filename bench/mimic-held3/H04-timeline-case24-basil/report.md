A: built
B: built (picture charts left out; no count change: see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Objects placed
- Frame: frame_object(Templates/Case-2024-BASIL-Taikang-rebuilt.pptx, 7, "case24-basil"), layer="back", original colours and fonts. A at (0, 0, 13.333, 7.5); B refilled with set_texts(fixed=...) and placed at its re-measured bbox (0.30, 7.11, 12.89 x 0.39 in).
- case24-basil-007 (57 elements) at its own bbox, colours and fonts "original", incl. the deck's 7 raster pictures (benefit bars, three pies, "2" chip, "Corresponding strategies" label, outcome band with logo): pictures in the reference deck itself (rebuilt from a PDF).
- Title from L.start; no profile, so build.js gives the deck's own title layout placeholder the original's look (Arial 21.5 pt regular #020204, top 0.27 in, two lines).
- Nothing recoloured, extended or redrawn. A: mean pixel difference 10.3/255; extra: the house master's slide number "1".

## Build B
Macau retirees and Zhuhai care homes: title, breadcrumb, panel heads, "4 Enabling Rules" head, bullets, bar labels, cities, 4 timeline years and texts, three strategy boxes, outcome labels, frame sources; all with set_texts(fixed={old: new}). The four picture charts were left out (their numbers cannot change): the other 53 elements were placed one by one with element(obj, i) (no call drops one part), so the chart areas are empty. Texts shortened to fit.

## Tool gaps
1. Picture charts cannot take new numbers: bars and three pies are raster pictures with values baked in; no case24-basil-007v* or c* ids; slide 7 not in case-competitions-chart-rebuild-map.csv. chartIn not used (generator only because the store could not; it also could not match the look).
2. extend cannot change any count: timeline dots (indices 14 to 17) NeedsGenerator 'timeline' (dot sizes fail the 1.35 check); year labels (34, 38, 42, 47) move only the year boxes (n=3 stretches them, n=5 lands on the outcome band); strategy boxes (3, 1, 4) n=2 drags timeline descriptions along as lane units and deletes "Elderly Health Care Voucher GBA Pilot Scheme", n=4 puts the box on the outcome band.
3. Text baked into pictures ("Corresponding strategies"; band with an "in" fragment and faded footer text). Minor.
4. set_texts re-measures a frame object's bbox (as H05, H08, H10).
5. Harness title without a profile is house style (wraps to 3 lines); layout placeholder options win over addText, so build.js set the deck's placeholder.

## deck_lint (house style)
A 8 E / 11 W, B 8 E / 8 W: deck reds #BC1F19 #9B3A40 #961D1D #8B202B, title not house style, 6.5 pt footer fragment; low-res pictures, sources 33% covered by the band (as the original), chip inside margin, tight boxes.
