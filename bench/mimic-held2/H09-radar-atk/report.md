A: built (charts native but in the wrong form: see Tool gaps)
B: built (same chart limits as A)

(Saved by the coordinator from the builder's reply: subagents may not write report files.)

## What was placed
- Frame: frame_object("/tmp/conv/AT-Kearney-charts.pptx", 51, "atk"), layer="back", colours and fonts "original" (logo strip with red rule, note and source, "A.T. Kearney Format_Library_MS2010", page 51). A at (0, 0, 10, 7.5); B notes and source refilled with set_texts(fr, [], fixed={0: [...]}), placed at its own bbox (gap 2).
- atk-051 elements 0 to 3 (running head, "Designed in Excel, without fill area", the two chart headers) lifted with element() and placed at their own positions (scale 1), original colours and fonts; refilled in B.
- Left out: atk-051 elements 4 and 5 (pictures of the two Excel charts; the brief does not allow a picture of a chart). Not used: atk-051v1 and v2 (vectorised, still embed raster pictures of the chart cores; OCR-garbled legends).
- Charts: the framework's S.chartIn(type: "radar") (the README's route for picture charts), native and editable at the source pictures' boxes: 5 axes, 8 series, values read off the picture (0 to 10), legend at the bottom; left chart axis line with cross ticks and hidden value labels, right chart grey ring gridlines.
- Title from L.start with a profile from scripts/make_style_profile.py (case folder, AT-Kearney-charts.profile.json); its footer.text blanked by hand (the frame carries the footer).
- Nothing redrawn by hand, no XML patched.

## Build B
Title "Supplier scorecard – Six purchasing criteria"; heads, headers, note and source rewritten; 6 axes (one more), 7 series (one fewer), new values. The frame after set_texts no longer covered the slide; placed at its own bbox at scale 1. The longer running head gets a lint "tight" warning (wrap none) but renders fine.

## deck_lint (case profile)
A: 1 E (font "Arial " with a trailing space, from the source runs with fonts="original"), 4 W (two 8 pt footer texts, chart without a source line, thin body). B: 1 E, 5 W (plus "tight"). House style: A 4 E / 6 W, B 4 E / 8 W.

## Tool gaps
1. Generator patterns_story.js chartIn({type: "radar"}) (the charts' look in A and B): always sets radarStyle "filled" and chartColors to the highlight plus a cycle of [g3, cyan, g4], after c.options and ignoring c.colors. The slide needs line radars without fill (left: no markers; right: circle, square, diamond, triangle markers), each series in its own deck colour. Result: filled areas in red, olive and greys; big series hide small ones. No ATK stored object holds a native radar chart. Fix: radarStyle ("standard"/"marker"), per-series colours and markers.
2. set_texts on a frame_object (B): bbox recomputed from the shapes ([0, 320760, 9144000, 6416640]); a frame placed at the full slide is scaled and shifted. A frame should keep its full-slide bbox.
3. Minor (LibreOffice 24.2 render, maybe renderer only): the right chart's spokes do not show though catAxisLineShow is set.
