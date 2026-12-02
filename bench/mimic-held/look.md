# Held-out open-book run (v2.92): results and my own look

Ten slides from seven reference decks other than the four C-case decks, chosen by the rule in `bench/scripts/pick_heldout.py` (seed 20261124, at most 2 per deck, the six kinds first) before any build. Fresh builders, the bench/mimic brief, no hand work-arounds (a builder stops and reports the tool gap), no tool fixed inside the run. Judge v3 answers were written first (`bench/judge-compare/predictions-mimic-held.csv` and `-held-b.csv`, 08:09 UTC); my look came after.

Pictures: `bench/review-mimic-held/` (original | A) and `bench/review-mimic-held-b/` (A | B), Mac VM LibreOffice with the real fonts on. Originals: H09 from PowerPoint's PDF export; the other nine are LibreOffice renders with the real fonts (no PowerPoint render exists for those decks). H01's reference is itself a rebuilt deck, and its LibreOffice render carries the legend and "2B2O" overlaps that A copies.

Each case: build A, build B, layout_raw of A (case floor), hand-over check findings, judge v3, my look.

- **H01 combo chart (BeAnInnovator 17).** A built; B built partly. layout_raw 0.944 (floor 0.676). Hand-over: A 7, B 2, all (b) wraps. Judge: A NOT OK; B NOT OK. My look: A copies the original, including the original render's legend and "2B2O" overlaps, so by v3 it is NOT OK; the flaw is the reference's. B is NOT OK: the waterfall is left with the old numbers (gaps 1 to 3).
- **H02 EY case study (235).** A and B built. layout_raw 0.931 (0.412). Hand-over: A 1, B 2, cell text past its box. Judge: A NOT OK; B OK. My look: both are NOT OK, because the title is hidden under the header picture (place adds on top). The B judge missed it because the copy beside it is A, which has the same fault.
- **H03 AT Kearney org chart (1).** A built. B blocked: a partial is delivered with new labels and the original count. layout_raw 0.966 (0.420). Hand-over: no findings. Judge: A NOT OK; B OK. My look: A is NOT OK, as no connectors are drawn (place breaks the connector links). The builder placed the pieces one by one to keep the broken lines out; I count that as close to a work-around and note it.
- **H04 AT Kearney Gantt (15).** A built; B blocked. layout_raw 0.995 (0.423). Hand-over: A 1. Judge: A OK. My look: A OK. The remark ticks show as boxes (symbol font lost).
- **H05 Roland Berger text columns (217).** A and B built. layout_raw 0.997 (0.408). Hand-over: no findings. Judge: A OK; B OK. My look: A OK; B OK, but its count changed only inside the boxes (extend gap).
- **H06 Shanghai map (8).** A and B built. layout_raw 1.000 (0.451). Hand-over: no findings. Judge: A OK; B NOT OK. My look: A OK. B is NOT OK by v3: "市区 58" sits on the city marker and "宝山 31" crosses a border. The merged 南汇 shows a border line.
- **H07 Roland Berger issue tree (352).** A built; B blocked. layout_raw 1.000 (0.448). Hand-over: no findings. Judge: A OK. My look: A OK.
- **H08 McKinsey Gantt (266).** A and B built. layout_raw 1.000 (0.317). Hand-over: no findings. Judge: A OK; B OK. My look: A OK; B OK, but its rows stay packed at the top (extend keeps the pitch).
- **H09 Deloitte puzzle graphic (220).** A built partly; B blocked. layout_raw 0.673 (0.350). Hand-over: no findings. Judge: A NOT OK. My look: A is NOT OK, as the four text blocks are missing (dropped as instruction text at extraction).
- **H10 EY text columns (242).** A and B built. layout_raw 0.919 (0.425). Hand-over: A 7, B 5, footer overlaps. Judge: A NOT OK; B NOT OK. My look: A copies the original's own overlapping footer, so it is NOT OK by v3 though faithful. B is NOT OK: the old covers are kept and the right quarter is empty.

Totals.
- Built: A 10 of 10, with H09 partial. B 6 of 10 (H01 partial; H03 partial, counted as blocked). Blocked: B of H03, H04, H07 and H09.
- My look OK: A 5 of 10 (H04, H05, H06, H07, H08); B 2 of 7 (H05, H08).
- Judge v3 against my look: A 10 of 10 agree; B 5 of 7 agree (judge OK where I say NOT OK on H02 B and H03 B, because Question 2 compares with A, which has the same fault).
- Hand-over check: it caught the overlaps the judge named on H01 A and H10 A/B. It did not catch H02's hidden title, H03's missing connectors, H06 B's label on the marker, or H09's missing text: those are missing or covered content, which it does not test.

## Tool gaps (next fixes, one per run, ranked by how many cases they block)

1. **extend: cannot change the count.** In H03, H04, H05, H07, H08, H09 and H10, B's count change was blocked or poor. extend cannot count branches baked into a freeform (H07). It ties other branches' boxes to a unit (H03), or moves unrelated shapes (H01, H08). It keeps the old pitch instead of spreading (H08, H10). It squeezes pictures and leaves their outlines behind (H10). It sends puzzles to the wrong generator (H09).
2. **place breaks connector links.** stCxn/endCxn keep the old ids (H03, both builds).
3. **place: no z-order.** An object goes on top of the title (H02, both builds).
4. **set_texts: non-slot text cannot be refilled.** Headers, day letters, calendars (H03, H04, H05, H08).
5. **Extraction drops text blocks with "dummy text" as instruction boxes.** H09: slots 0; H04: banner.
6. **set_chart_data on combo/waterfall charts.** Per-point labels are not rewritten; fewer series crashes; number format reset (H01).
7. **No way to leave out or place one part.** element/place gives ZeroDivisionError on zero-height lines (H01, H04).
8. **Fonts collapsed to the theme font.** Wingdings ticks (H04), Tahoma (H02, H10). No set-picture operation (H10). No per-paragraph alignment kept from defaultTextStyle (H02).
