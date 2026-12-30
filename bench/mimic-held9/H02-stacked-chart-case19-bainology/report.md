A: built
B: built in part (the three column charts are left out: no store tool could change them, see Tool gaps)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Placed (A and B): frame_object(Case-2019-Bainology.pptx, 5, "case19-bainology") at (0, 0, 14.042, 7.903), layer="back" (breadcrumb, logo, rules, footnotes, source); case19-bainology-005 (whole slide) at its own bbox, scale 1, colours/fonts "original". L.start({ref, deckFrame: true}) (no profile: measured from slide 5). A is the object as stored; nothing redrawn.

A check: identical to the source slide rendered here (1-2 px title shift). Against original.png one difference: panel 2's year axis is a tabbed text box whose third tab stop lies beyond the box's right edge; here "2018" wraps under "2016" and pushes the panel 3 heading down about a line; in original.png "2018" sits next to "2017". Both renders misplace "2018": a reference flaw.

B (Pandora in Southeast Asia): explode; set_bar_values on the 8 share bars (old_values); Top-5 list to Top-4 by dropping the last brand row (logo, two bars, change chip), no respace (gap 2): one blank row above "Concentration"; all texts via set_texts(fixed=...) (panel heads, legend years, CR4, CAGR chips passed as runs, four trend tiles, store table and chips, frame footnotes and source). The panel 3 heading shares a box with panel 2's axis labels; emptied labels keep their blank paragraphs, so the heading was shortened. Panel 1's market chart area, panel 2's exhibit and panel 3's chart area are empty in B.

## Tool gaps
1. set_bar_values(explode(obj), [8], [...]) -> ValueError "one value per bar": every column chart here is one freeform per series (market size 7-9 columns per shape; revenue and SSS 4 columns in one shape); the SSSG line and bubble links are single multi-path shapes. No tool splits a freeform into one shape per sub-path. Blocked all three charts in B.
2. drop(obj, row, respace=True) on the Top-5 list: on the whole exploded object it also lifted the "Key Market Trends" band 0.29 in onto the CAGR row; on a share-panel-only object it moved the header and legend down across the panel's top rules; a middle row on the raw object moved nothing. B drops the last row without respace.

## deck_lint
- House style: A 7 E 15 W; B 7 E 10 W (slide size, title, Arial MT, pink: the deck's own).
- Measured profile: A 1 E 6 W; B 1 E 6 W (Arial MT).
