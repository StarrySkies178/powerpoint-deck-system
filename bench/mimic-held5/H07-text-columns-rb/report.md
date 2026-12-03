A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Set-up
No RB profile: a small profile in the case folder from original.json (10.835 x 7.5 in, title x 0.804 / y 1.102 in, 21 pt bold black Arial, top-anchored), loaded through PROFILES with L.start({ref, title, deckFrame: true}). Coordinator: a case-folder profile, as earlier held builders did; allowed.

## Stored objects placed
- Both: frame_object("/tmp/conv/Roland-Berger-modules.pptx", 8, "rb") at (0, 0, 10.835, 7.5), layer="back" (logo, rule, footer, page 8).
- A: rb-008 (45 shapes) as is at its bbox, colours and fonts "original"; set_texts puts back the 12 "Heading" slots. Matches original.png almost exactly (title about 3 px lower: the source's 93% line spacing).
- B: rb-008 with variation 4 taken out (drop([29..40, 44])), refilled with set_texts and fixed=; variation 4 as rb-008p3 extended to 4 columns (extend(..., 4)) and refilled; both at their own bbox, original colours and fonts. Nothing redrawn, no generator.

## Build B
Title "Growth plan – four views of the same levers"; squares A-D; new headings and details; variation D one column more (3 to 4).

## Tool gaps
- extend(rb-008p3, 4): header bars shrink to 1.03 in, but bracket outlines and detail boxes are taken as labels and stay 1.15 in, centred on each bar: brackets stick out about 0.06 in each side, Q2-Q4 bullets nearly touch the previous column's rule. Needed: brackets and detail boxes scaled with their bars. Delivered as made.
- extend on rb-008p1: NeedsGenerator "only the labels repeat" (not needed).
- Store parts: rb-008p2 (variation 3) misses its two column rules (elements 6, 7 of rb-008); variation 2 has no part of its own (not needed).

## deck_lint
With the case profile: A 5 E / 2 W, B 5 E / 1 W (the frame's vertical line 0.01 in off-slide; white on #FFAA00 contrast 1.9:1: the source's). House default: A 10 E / 3 W, B 10 E / 1 W.
