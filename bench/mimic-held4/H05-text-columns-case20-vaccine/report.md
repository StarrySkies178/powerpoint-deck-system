A: built (soft shadows missing: gap 2)
B: built (a 2 in gap where the middle row was: gap 1)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- case20-vaccine-008 (whole slide minus title, 54 parts) as is at its bbox, scale 1, colours and fonts "original", layer="back".
- Frame: frame_object(Templates/Case-2020-Vaccine-rebuilt.pptx, 8, "case20-vaccine") at (0, 0, 13.333, 7.5), layer="back": only the source line.
- Title from L.start with a profile made by scripts/make_style_profile.py in the case folder, edited locally (band, rule, footer taken out: 008 and the frame carry them; title at the original's place, Times New Roman 28 pt, not bold, #101011).
- Nothing redrawn, no generator. A: mean abs pixel difference 5.4/255, only the missing shadows.

## Build B
"Pulse Studio": new title, headers, trend labels, capability lines, both questions, source (set_texts fixed={old text: new runs}, line counts kept so ticks and crosses line up). One item fewer: drop(obj, [2, 11, 16, 20, 23, 31, 46, 47, 48, 49]) removes the middle trend row; the remaining rows keep their positions, leaving a 2 in empty band.

## Tool gaps
1. extend: extend(008, 2 or 4) NeedsGenerator "layout not a regular row/column -> textColumns"; extend(008, n, indices=[1, 2, 3]) mis-detected the three trend boxes as an arc and drew a red funnel across the slide (v2.148 arc rule taking boxes in a column); indices [2, 3] or [10, 12, 16] with strict=False overlap rows or split boxes from labels. Needed: 3 trend rows (box, icon, ticks, bullets; heights 1.74 / 1.14 / 1.14 in) re-counted and re-spaced.
2. place(colours="original"): shapes keep effectRef idx=2 but the source theme's effect styles are not carried, so the soft drop shadows under the trend boxes, icons and main panel are lost (A and B).

## deck_lint
House style: A and B 8 E / 0 W (Times New Roman, deck reds, title 28 pt #101011 not bold). With the case profile: 0 E / 1 W (accent fills: the original's red boxes).
