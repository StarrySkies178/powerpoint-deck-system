# Fresh held-out set (v2.114): results and my own look

Ten slides chosen by the written rule with seed 20261202, the twenty C and H slides left out (`bench/scripts/pick_heldout.py --seed 20261202 --exclude bench/mimic-held/selection.json --out bench/mimic-held2`), before any build. Fresh builders, the bench/mimic brief plus the store tools for a copy (frame_object, fonts="original", fixed=, layer=), no hand work-arounds, no tool fixed in the run. Judge v3 answers written first (`bench/judge-compare/predictions-mimic-held2.csv`, `-held2-b.csv`, 10:57 UTC); my look after. Pictures: `bench/review-mimic-held2/` (original | A), `-held2-b/` (A | B), Mac VM LibreOffice with the real fonts. Originals: H02 from PowerPoint's PDF export; the other nine LibreOffice renders with the real fonts.

Each case: A, B, layout_raw of A (floor), judge v3 A / B, my look A / B.

- **H01 combo chart (BeAnInnovator 14).** Built, built. 0.959 (0.651). Judge OK / OK. Me: A OK (it copies the original's own crowded labels and doubled year row: reference faults); B OK, with chart3 and the conclusion picture kept as they were (gaps).
- **H02 calendars (Deloitte 203).** Built, built. 0.993 (0.494). Judge OK / OK. Me OK / OK (B's meeting highlights cannot move: per-cell fill gap).
- **H03 stacked chart (Shibaco 14).** Built, blocked. 0.957 (0.604). Judge OK. Me OK.
- **H04 Gantt (AT Kearney 11).** Built, built. 0.949 (0.453). Judge NOT OK / NOT OK. Me NOT OK / NOT OK: the table covers the bars and milestones (place puts a table above the object's other shapes).
- **H05 text blocks (Roland Berger 241).** Built, built. 0.729 (0.391). Judge OK / OK. Me NOT OK / OK: A lacks the header rule, footer and page number (frame_object takes the layout's empty placeholders).
- **H06 Tianjin map.** Built, built. 1.000 (0.384). Judge OK / NOT OK. Me OK / NOT OK (B's centre labels collide; no store tool removes a territory).
- **H07 OCR table (CVCJ 20).** Built, built. 1.000 (0.478). Judge NOT OK / NOT OK. Me: A OK as a copy (the broken labels are the reference's own); B NOT OK (numbers wrap and collide).
- **H08 OCR table (CVCJ 18).** Built, built. 0.992 (0.562). Judge NOT OK / NOT OK. Me: A OK as a copy (reference faults); B NOT OK (row label and numbers collide).
- **H09 radar charts (AT Kearney 51).** Built, built. 0.862 (0.481). Judge NOT OK / OK. Me NOT OK / NOT OK (the radar generator fills the areas; the store has these charts only as pictures).
- **H10 filter (McKinsey 40).** Built, built. 0.991 (0.365). Judge OK / OK. Me NOT OK / NOT OK (page number "40" missing: frame_object's layout placeholder again; otherwise exact).

Totals.
- Built: A 10 of 10; B 9 of 10 (H03 blocked).
- My look OK: A 6 of 10 (two of them, H07 and H08, copy the reference's own broken text and do not count against the tools); B 3 of 9.
- Judge v3 against my look: A 6 of 10 agree (the four differences: H07 and H08, the reference-fault policy; H05 and H10, missing frame pieces the judge passed); B 7 of 9 agree.
- Against the first held-out set (A OK 5 of 10): the copy faults fixed in v2.100 to v2.113 did not recur; the new A failures come from new gaps.
- Hand-over check: clean on H05 A and H10 A (missing frame pieces), H04 A (bars under a table) and H09 A (filled radars). It does not test these.

## New gaps (next fixes, one per run)
1. frame_object takes the layout's empty footer and page-number placeholders instead of going on to the master (H05, H10; also H02's lint crash: no geometry).
2. place puts a native table above the object's other shapes (H04).
3. set_texts re-measures a frame object's box (H01, H04, H07, H09, H10).
4. set_chart_data: fixed per-point data labels stay; dropping a series always drops the last (H01, H03).
5. No store call removes one element of an object; element/place fails on zero-size lines (H03, H04, H05).
6. Native table per-cell fill (H02) and empty cells for set_texts (H02, H04).
7. extend: text-column bodies left behind (H05), legend labels left behind (H02), OCR tables (H07, H08), maps (H06), zero-width lines slanting when n is lower (H10).
8. Radar generator: filled only, fixed colours (H09; a generator, not the store).
