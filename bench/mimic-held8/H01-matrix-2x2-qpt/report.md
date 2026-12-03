A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Both builds: build.js calls L.start({ref: "Quick-Presentation-Toolkit", title, deckFrame: true}) and draws only the title. build.py places:
- frame_object(Quick-Presentation-Toolkit.pptx, 118, "qpt") at (0, 0, 10, 7.5), layer="back": top rule, "118", "Quick Presentation Toolkit" and the "X-Axis" label (held by the frame).
- qpt-118 (native XY scatter, 2x2 grid with arrowed axes, quadrant/scale/axis labels, hints box) at its own bbox, scale 1, colours/fonts "original".

A: qpt-118 as is; set_texts refills its one slot (the hints box) with its 4 lines (line 2 had been emptied as filler). Nothing redrawn. Chart, grid, labels, hints, frame and footer line up pixel for pixel; only the title differs (Tool gaps).

B:
- set_chart_data with 10 (x, y) points (one more than the original's 9: stores by footfall vs gross margin); the grey tick series moves to the same x at y=0. Cache and workbook both have 10 rows.
- set_texts(fixed=...): quadrant labels (Quiet/Busy, Rich/Thin), y-axis label "Gross margin"; the hints become a "Notes:" box with 3 lines; the frame's "X-Axis" set via fixed={"X-Axis": ...}.
- Title "Stores by footfall and margin" (a longer first title ran under the notes box).
- LibreOffice draws a "Series1" label on the first point (category-name labels on in the stored chart); the original's render has it too.

## Tool gaps
- Title look (A and B): no QPT profile, so L.start measures slide 118 and draws the title at 20 pt from 0.56 in. The slide's title inherits the master titleStyle (no size), so it renders at ~18 pt from ~0.46 in (master box x=422031 EMU, insets 0); the 20 pt probably comes from presentation.xml defaultTextStyle sz=2000. The title renders ~11% wider and slightly higher.
- Scale (B): set_chart_data cannot change a stored chart's axis min/max, so B kept 0%/100%.

## deck_lint
- House style: A 5 E 3 W; B 5 E 2 W (10 x 7.5 slide, #006699, title 20 pt / black / 0.56 in).
- Measured profile: A 1 E (#006699, the deck's accent) 3 W (no source line, thin, body 10 pt); B 1 E 2 W.
