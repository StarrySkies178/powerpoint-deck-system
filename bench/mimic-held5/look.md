# Fifth held-out set (v2.172 rule, seed 20261205): results and my own look

Ten slides by the written rule with seed 20261205, the forty earlier held-out slides left out (`pick_heldout.py --seed 20261205 --exclude bench/mimic-held/selection.json,bench/mimic-held2/selection.json,bench/mimic-held3/selection.json,bench/mimic-held4/selection.json --out bench/mimic-held5`), before any build. Tools as of v2.171. Fresh builders, the brief with the store tools for a copy (deckFrame, drop with respace, swap, slot_boxes), no hand work-arounds, no tool fixed in the run; reports saved by me from the builders' replies. Judge v3 answers written first (`bench/judge-compare/predictions-mimic-held5.csv`, `-held5-b.csv`, 08:07 UTC); my look after. Pictures: `bench/review-mimic-held5/` (original | A), `-held5-b/` (A | B), Mac VM LibreOffice with the real fonts; .ppt originals from the .ppt.

Each case: layout_raw of A (floor), judge v3 A / B, my look A / B.

- **H01 bubble portfolio (ChillChili 4).** 0.961 (0.744). Judge OK / NOT OK. Me OK / NOT OK: B leaves out the bubble panel (set_chart_data does not handle bubble series: x, y, size untouched, invalid cat/val added).
- **H02 line chart (Synergy KOSE 16).** 1.000 (0.720). Judge OK / NOT OK. Me OK / NOT OK: B's x-axis label "2017E" wraps under "2016" (set_texts drops the paragraph's marR on the combined year boxes); traced lines and bars cannot take data (relabelled on rescaled axes).
- **H03 pie (Quick Presentation Toolkit 125).** 0.930 (0.501). Judge OK / OK. Me NOT OK / OK: the frame's footer texts ("125", "Quick Presentation Toolkit") come out at about 18 pt, left, not bold (frame_object takes the layout's near-empty list style instead of the master's).
- **H04 Gantt (AT Kearney 14).** 0.988 (0.438). Judge OK / OK. Me OK / OK (B one task line fewer; bars placed from a measured grid).
- **H05 storyboard grid (BearingPoint 114).** 1.000 (0.370). Judge OK / OK. Me OK / OK (B one box fewer, the bottom-right cell empty; respace=True is wrong on a grid, builder kept it off).
- **H06 temple (Roland Berger 400).** 0.970 (0.544). Judge NOT OK / OK. Me NOT OK / OK: A's Chinese pillar texts run on one line into the next pillars: place()'s "short label, no wrap" rule counts words by spaces, and Chinese has none.
- **H07 text columns (Roland Berger 8).** 1.000 (0.421). Judge OK / NOT OK. Me OK / NOT OK: B's fourth column (extend on rb-008p3) keeps brackets and detail boxes at the old width.
- **H08 driver tree (TrueNorth 21).** 0.956 (0.466). Judge OK / NOT OK. Me OK / NOT OK: B splits a dashed box and leaves gaps where a year column was dropped (respace split the "=" sign; picture-held labels).
- **H09 agenda (BASIL 3).** 0.990 (0.557). Judge OK / OK. Me OK / OK (B five items via extend strict=False; strict refused boxes of different widths).
- **H10 labelled rows (EY 94).** 0.995 (0.349). Judge OK / OK. Me OK / OK, noting: A's text is about 12% larger (the EY deck's presentation default 16 pt not carried; 18 pt here) and row 1's box is a second copy of row 2's (the source box is a body placeholder extraction drops: borderline, as held4 H01).

Totals. A: judge OK 9/10, me OK 8/10 (H03 footer, H06 Chinese wrap). B: judge OK 6/10, me OK 6/10. (held4: A 8/10, B 4/10 by my look.)

Copy faults found (next, one per run): C6 place()'s no-wrap rule for short labels must not catch CJK text (H06); C7 frame_object text in layout placeholders without their own list style takes the master's (H03 footer); C8 a copy keeps the source deck's presentation default text size (H10); C9 body placeholders with content on a slide kept as parts (H10 row 1). B gaps: set_chart_data on bubble charts; respace on grids, list direction and split parts (H01, H05, H08); extend drags brackets and detail boxes as labels (H07); set_texts keeps marR on combined boxes (H02); table_size keeps merges (H01, H04); picture-held labels (H08: reference chat).

- 2026-12-03 (v2.179) correction: H02 B "2017E" wrap is in the original render too (LibreOffice, Synergy KOSE 16 axis cell); not a set_texts gap.
