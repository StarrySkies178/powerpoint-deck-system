A: built
B: built (one panel fewer; respace left a gap: gap 3)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
Profile for RB slide 420 written by scripts/make_style_profile.py (--slides 420-420) into A/ (10.835 x 7.5 in, 17 pt plain title). frame_object(REF, 420, "rb"), layer back; rb-420 exploded and refilled with set_texts (Title / Measure x4), its three empty chart frames dropped (drop([2, 5, 8])); rb-420c1, c2, c3 placed in those frames' boxes and rb-420c4 in a box measured from the picture (its frame is not in the object), all with scale_text=False; original colours and fonts. Overlay with original.png lines up almost exactly.

## B
Title "Revenue and EBITDA by region, EUR m"; boxes Group, Europe, Asia ("Revenue and EBITDA", 2017-2024, new numbers); one panel fewer (2 on the right): rb-420 ungrouped, drop([1, 6], respace=True) removed the middle panel and its connector; empty chart frames dropped, boxes refilled, layer back. Three native line charts from S.chartIn in the original's teal (set_chart_data on rb-420c1 raises NeedsGenerator naming chartIn: drawn shapes).

## Tool gaps (none blocked a build)
1. swap(obj, part, rb-420cN) shrinks the chart text by the fit factor (0.346): 9.9 pt labels at 3.4 pt; no scale_text option (the stored charts' type is at slide size, their box 12.5 in wide). drop + place(scale_text=False) used instead.
2. extend(ungroup(rb-420), 2 or 4, indices=[0, 1, 2]) stretches the panels' height, moves the left box's title text, leaves connectors wrong for 4 panels. Not used.
3. drop(respace=True) did not close up the remaining panels: B keeps a gap in the middle of the right column.
4. rb-420 has no chart frame for the left chart; rb-420c4 placed at a measured box.

## deck_lint
Without profile: A 3 E 1 W, B 3 E 3 W (slide size, no title). With profile: A 4 E 2 W, B 1 E 3 W (a frame line at x 10.16 in past the bottom edge; A off-palette 366B7E, 6CAAC0, the original's chart colours; body size 9.9 pt vs 11).

## Left out
A: series lines thinner than the original (0.75 pt, set by the tool). B: chartIn circle markers instead of black dots and grey diamonds; no legend, as the original.
