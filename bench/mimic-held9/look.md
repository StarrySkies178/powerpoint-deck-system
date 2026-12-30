# Ninth held-out set (seed 20261209): look

Ten slides, none of the ninety earlier ones (held 1-8, the bench's own and the C slides). Rule written down before any build (pick_heldout.py, NINTH SET): at least six dense slides (40+ real words after template filler) and at most four near-empty templates. Drawn: six dense (H01, H02, H04, H08, H09, H10), four templates (H03, H05, H06, H07). Before building, handover_check and a look at each reference slide: CVCJ 4, Bainology 5, Harvester-LG 16 and LittleBoat 5 are flawed; they stayed in the set and went to the reference chat as a proposal row. Pictures: Mac LibreOffice with real fonts. Judge v3 (instructions md5 12e11167a1da) answered first: predictions-mimic-held9.csv / -b.csv, written 2026-12-29T10:19:35Z, before this look. My look applies the new rule: a faithful copy of a flawed reference is NOT ok.

Per case: judge A / judge B; my look A / B.

- **H01 combo chart (CVCJ 4, dense).** NOT OK / NOT OK. Me NOT OK / NOT OK: the slide is one screenshot under its text; the table panel, chips, legends and logos cannot be placed (no vectorised version).
- **H02 stacked charts (Bainology 5, dense).** NOT OK / NOT OK. Me NOT OK / NOT OK: A copies the reference's overlaps ("entry-luxury" over the footnote, panel 2's year axis wrapping); B leaves all three column charts out (one freeform per series, no tool can change them).
- **H03 driver tree (Deloitte 43, template).** OK / OK. Me OK / OK (B's legend was lifted out and put back round extend: noted as a route round a tool gap).
- **H04 Gantt (BSTORM 15, dense).** NOT OK / NOT OK. Me NOT OK / NOT OK: Calibri for the deck's Arial (no font records), the whole title bold, the reference's misplaced labels copied; B keeps the baked-in heat-map text under new labels and a blank row band.
- **H05 text columns (RB 216, template).** OK / NOT OK. Me OK / NOT OK (B: a blank band where the dropped workstream was).
- **H06 puzzle (RB 399, template).** OK / OK. Me OK / OK (B could not change the piece count; same count, new labels).
- **H07 chart commentary (McKinsey 282, template).** OK / OK. Me OK / OK (A's footnote tabs spread "* Footnote" where the original reads "*Footnote": a small difference).
- **H08 options around a hexagon (Harvester-LG 16, dense).** NOT OK / NOT OK. Me NOT OK / NOT OK: A copies the reference's flaws (marker box over the title, text past the footer); B lost the sixth arrow and was re-laid round extend.
- **H09 column charts (LittleBoat-GREE 5, dense).** NOT OK / NOT OK. Me NOT OK / NOT OK: the strategy breadcrumb is in no stored object; A copies the reference's overflowing text; B keeps an empty axis slot and a cut source line.
- **H10 projection methodology (BCG 22, dense).** NOT OK / OK. Me NOT OK / NOT OK: the "$" glyphs and bottle caps are OLE objects without preview pictures, dropped at extraction, so the Revenue box is empty (A and B).

**Score.** A: judge 4/10, me 4/10. B: judge 4/10, me 3/10. All four OK copies are near-empty templates; none of the six dense slides passes. The set shows the dense-slide faults the earlier sets hid.

**Copy faults found (next):**
- C24 extraction drops OLE frames without a preview picture (BCG 22: "$" glyphs, bottle caps; empty oleObj frames left in groups).
- C25 store objects without font records (BSTORM 15: Arial runs come back as Calibri; re-extract, as C17 did for Fusion and BeAnInnovator).
- C26 a title that mixes bold and regular runs cannot go through L.start / P.frame (BSTORM 15) and _keep_one_line / the measured title take a large marker run for the title size (Harvester-LG 16).
- C27 extraction drops a breadcrumb or other wide top text as title-like (LittleBoat 5's strategy breadcrumb); frame_object leaves out a title-type placeholder used as a word mark (Harvester-LG 16).
- C28 a tabbed axis row whose last stop lies past its box still wraps (Bainology 5, after v2.223: check why the rule missed it).
- C29 extraction deletes a real "Source" row label as template instruction text (BCG 22).

**B gaps:** freeform charts with several bars in one shape (Bainology 5, BSTORM 15) and drawn ring segments (LittleBoat 5) cannot change; respace mis-picks lists on dense slides (Bainology 5, BSTORM 15) and leaves bands (RB 216, LittleBoat 5); extend drags parts that only sit under a column (Deloitte 43's legend); no count change for a puzzle or a hexagon of options; set_bar_values loses the chart's slide box after ungrouping (McKinsey 282); set_chart_data cannot switch on a legend or a second axis or skip a point (CVCJ 4).

**Reference faults:** CVCJ 4 (one screenshot), Bainology 5, Harvester-LG 16, LittleBoat 5 (proposal row of 2026-12-29); BSTORM 15's heat map with baked text and a poor 015v1.
