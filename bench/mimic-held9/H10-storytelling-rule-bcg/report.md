A: built (the four "$" signs and seven bottle caps are missing, see Tool gaps)
B: built (same gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Placed objects:
- frame_object(BCG-writing-clear-slides.pptx, 22, "bcg") whole at (0, 0, 10.83, 7.5), layer="back" (page number "22"; B sets it to "7").
- bcg-022 (whole slide) at its own bbox, scale 1, colours/fonts "original": drop([3]) takes out its own title box; the title goes into the frame's placeholder via L.start({ref, title, deckFrame: true}) as runs (22 pt headline centred, "Projection Methodology" 18 pt); ~0.1 in right of the original (measured box x 1.03 vs 0.93). The three "X" slots refilled. clone_parts({5: (0, 1.463)}, texts={5: "Source"}) repeats the slide's own "Drivers" label as the "Source" row label, which the store lost (gap 2).
- Nothing redrawn; no generators.

B: India infant-formula forecast; two-line title (line break set to clear the "Example" box), subtitle "Forecast Approach", new row labels, panel headers (Units / Value / Outlook), 5 parameter boxes, 6 driver lists, 3 evidence lists (set_texts fixed= with exact-text keys). One item more: Outlook 5 to 6 bottles, extend(obj, 6, indices=<5 bottle groups>, columns=True) (fills moved, even spacing). One manual fix: a 3-bullet list in the 2-line "Store checks" box overflowed; kept at 2 items.

## Tool gaps
1. Extraction drops OLE frames with no preview picture (A and B): on slide 22 the 4 "$" glyphs and the 7 bottle caps are OLE objects. The 4 top-level "$" frames are not in bcg-022; the caps are kept inside the bottle groups as empty <p:oleObj spid=""><p:embed/></p:oleObj> frames that draw nothing (7 in A, 8 in B after extend). drop() cannot reach parts inside groups (ungroup does nothing with more than one top-level part). Unchecked whether PowerPoint asks to repair the file. Bottles without caps, no "$".
2. The "Source" row label is missing from bcg-022: objstore _clean_text's INSTRUCTION regex (^source$) deletes an unfilled box reading "Source" as a note to the template's user; here it is a real row label. Restored with clone_parts (builder asks whether that counts as a store tool or a work-around).

## deck_lint (house style)
- A: 6 E 7 W; B: 6 E 10 W (errors: the source deck's own size, yellow/red, title 22 pt black at x 1.03; warnings: margins, tight, thin).
