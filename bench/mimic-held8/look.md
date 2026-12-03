# Eighth held-out set (seed 20261208): look

Ten slides, none of the eighty earlier ones; the normal mix with at least three from decks with no style profile (QPT, BearingPoint x2, Roland Berger x2, McKinsey, Neptune: seven slides here come from decks with no profile). Pictures: Mac LibreOffice with real fonts (review-mimic-held8, review-mimic-held8-b). Judge v3 (instructions md5 12e11167a1da) answered first: predictions-mimic-held8.csv / -b.csv, written 2026-12-03T14:54:33Z, before this look.

Per case: judge A / judge B; my look.

- **H01 2x2 matrix (QPT 118).** OK / OK. Me OK (title ~10% larger than the source's: measured profile takes defaultTextStyle 20 pt, the slide inherits ~18 pt from the master titleStyle).
- **H02 column chart (Neptune 7).** NOT OK / NOT OK. Me OK: the overlaps the judge names ("tier-3"/"tier-4", "12.4% / 9.7%" wrap) are in the original's render too (defTabSz 914400 not carried, see C). B: bars cannot change (drawn bars), the axis was relabelled.
- **H03 hub and spoke (BearingPoint 48).** OK / OK. Me OK. B: empty circles cannot take text; one satellite fewer only.
- **H04 Gantt timetable (RB 252).** OK / OK. Me OK. B: week-column count cannot change.
- **H05 text columns (RB 242).** OK / OK. Me OK.
- **H06 exchange (BearingPoint 170).** blocked / blocked: make_style_profile.py crashes (TypeError at line 243) when the slide's title placeholder is empty, so L.start fails. Counted NOT OK.
- **H07 before-after (TrueNorth 12).** NOT OK / NOT OK. Me OK for A (the cut "Business" and the title past the edge are the original's own, matched); B NOT OK (panel 2's picture strip with baked-in text dropped: blank row, no icons).
- **H08 funnel (Bain 77).** OK / OK. Me OK ("Filter 1" on one line where the LibreOffice original wraps).
- **H09 chart commentary (McKinsey 274).** OK / OK. Me OK (axis lines hairline where the original's are ~2 pt).
- **H10 five forces (Deloitte 153).** OK / NOT OK. Me OK / NOT OK (B: the Low arrow sits on its "L").

**Score.** A: judge 7/10, me 9/10 (H06 blocked). B: judge 6/10, me 7/10. Judge and I differ on H02 A and H07 A: both flagged faults the original's render shares.

**Copy faults found (next, one per run):**
- C19 make_style_profile.py crashes when the measured slide has an empty title (H06: blocks the slide).
- C20 the measured title size comes from presentation defaultTextStyle, not the master titleStyle the slide inherits (H01).
- C21 place(fonts="original") does not carry the source's default tab size (defTabSz), so tabbed text lays out differently (H02).
- C22 _original_line_widths lifts a hairline to 0.75 pt but loses a ~2 pt axis line of a vectorised chart (H09).
- C23 a wrap-none title running past the slide edge cannot be drawn by the harness title placeholder (H07; builder used the stored title box).

**B gaps:** set_texts / fixed cannot reach empty text bodies (H03); extend has no route for a hub-and-spoke, a bridge, a funnel or a week grid (H03, H06, H08, H04); drop(respace) on rotated parts leaves a band (H08); dropping a middle bar of a vectorised chart leaves its number behind (H09); recolour_elements drops the part's original colour, so a re-rated arrow is darker than its siblings (H10); drop(respace) of an arrow and its label together moves the label only (H10); respace reads a row as a grid cell when a dashed box above counts as a sibling (H07); set_chart_data cannot change a stored chart's axis min/max (H01); drawn and vectorised bars cannot change length (H02, H09).

**Reference faults (to the reference chat):** TrueNorth 12 panel 2's picture strip and flow picture carry baked-in text with no vectorised version (H07); Neptune 7's donut percentages are pictures (H02) and its breadcrumb ("object 5") is in neither the frame nor the object; BearingPoint's measured profile leaves out the deck's gold D0A660 (H03, H06).
