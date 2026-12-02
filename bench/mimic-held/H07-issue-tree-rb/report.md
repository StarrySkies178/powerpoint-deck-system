A: built
B: blocked

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

# H07-issue-tree-rb (Roland Berger slide 352, "TOP DOWN")

## Build A (built)
- Placed stored object rb-352 (two downArrowCallout boxes, the five-headed split arrow, five boxes, seven text slots) at its original bbox (scale 1), `colours="original"` (split arrow B2D2DE, black outlines), slots refilled with `set_texts` / `place(texts=["Text"]*7)`. Nothing extended or recoloured.
- Frame drawn in A/build.js (store objects carry no master furniture; the deck has no style profile): an in-memory profile (10.835 x 7.5 in, Arial, title 21 pt bold black) passed to `P.useStyle`, then `P.frame` for the title; the rule under the header, footer lines ("Roland Berger Strategy Consultants", "Module und Variations_E"), "|" divider and page "352" as text boxes and lines at the master's positions. The logo is the master's own picture (image1.jpeg, 371 x 101 px, the only resolution in the deck), read from a LibreOffice conversion of the .ppt in /tmp.
- Render vs original.png: same layout, sizes, colours and positions; after nudging the title up 0.04 in and the footer up about 0.015 in, text edges within 1 px of the original at 1280 px.
- deck_lint: against the house style 4 E, 3 W (slide size, title size, colour and left edge: the RB look the brief asks for); against the build's own RB profile 0 E, 3 W (topic title, empty block, thin text: all from the original slide).

## Build B (blocked, no candidate.pptx)
`extend` tried on rb-352; script and render in B/attempt/.

## Tool gaps
- **`objstore.extend(rb-352, 4)` and `extend(rb-352, 6)`** (also after `set_texts`): re-counts only the repeated white boxes and their slots. The split arrow is one custom-geometry freeform (element 7) with five heads baked into its path, left unchanged: x4 has a fifth head pointing at nothing, x6 has six boxes under five heads. Also (a) with n=4 the boxes keep the old pitch and stay left-aligned instead of spreading over the span, so the bbox shrinks and `place` shifts the tree right; (b) with n=6 the slot text boxes keep their old width (wider than the shrunk boxes), so labels start left of their box edge, and the changed bbox makes `place` scale the text down. Needed: one box more or fewer with the bracket arrow redrawn with a matching number of evenly placed heads. No store tool (extend, swap_geom, transform, element/combine) can re-count the branches of a freeform. Blocked: B. Redrawing the arrow by hand or using the `issueTree` generator would be a work-around, so neither was done. No other rb object has this bracket arrow at another count.
- No profile for Roland-Berger-modules (known; not a store tool): the frame had to be drawn in build.js from the master's measured positions (A only, not blocking).
