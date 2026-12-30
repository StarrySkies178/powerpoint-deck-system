A: built (partial: the right-hand table panel and part of the left panel are missing)
B: built (same partial design)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

The reference slide is flawed: CVCJ-JORU (rebuilt) slide 4 is one screenshot of the whole slide (004 part 1) with OCR text pieces, dashed lines and two native charts on top. The red-headed table, the "1"/"2" chips, both legends, the % axis, the mode-types text, the logos and Now/Aim exist only in that screenshot; no vectorised 004v* (vectorize.is_graphic() rejects it as textured). For the reference chat.

Placed (A): frame_object(deck, 4) at full size, layer back; the title rule case24-cvcj-010 part 22 (slide 4 has it only in the picture) at its own position, original colours; case24-cvcj-004, colours/fonts "original", own size, with part 1 (the screenshot) and the 27 OCR pieces and dashed lines that mean nothing without it dropped. Kept: both native charts (= 004c1, 004c2), captions, panel headings, the dashed call-out with its texts, the centre divider. Title from L.start deckFrame with a hard break after "community". Nothing redrawn (table, chips and legends not rebuilt with generators: a work-around).

B: new title, headings, call-out texts (set_texts fixed=), frame source changed; chart 1 set_chart_data with one year more (2017-2027E, 11 bars) and new numbers; chart 2 new channel shares. A third column on chart 2 made the bars narrower than their white data labels (back to 2); a blank first rate (None) became a line drop to 0 (every year has a rate in B).

## Tool gaps
1. vectorize / store (A and B): 004 part 1 has no vectorised version, so the table, chips, legends, mode-types text and logos cannot be placed: a 7.7 x 5.1 in empty block.
2. set_texts(fixed={"market": "- Large market"}) (A): "- Large" and the dash bullets are in the picture; refilling grows the box right across the dashed edge and the divider; no tool moves one text box inside an object. Left as stored ("market" alone).
3. set_chart_data (A and B): no option to turn on a legend, a secondary % axis or chart 2's category axis (Now/Aim). In A, chart 2's stored 1%/3% labels overlap.
4. set_chart_data(..., [None, ...]) (B): writes "None" into the cache (workbook blank); LibreOffice draws 0.
5. set_chart_data with one category more on chart 2 (B): box and data-label size kept, labels spill off the narrower bars.

## deck_lint (house / measured slide-4 profile)
- A: 11 E 4 W / 8 E 2 W (overflow "High growth rate" as stored, 6 pt text x2 as stored, 4 off-palette, body 11 pt, empty 53%, thin).
- B: 10 E 5 W / 7 E 3 W.
