A: built
B: built (with gaps: the chart's bar heights and the donut percentages could not change)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

Both builds:
- frame_object(Case-2017-OnTheNeptune-appliance-digital.pptx, 7, "case-neptune-appliance") at (0, 0, 10, 7.5), layer="back", colours/fonts "original" (navy title band, logo, panel heads "1" "2", source line, page number).
- case-neptune-appliance-007 (all three panels) at its own bbox, scale 1, colours/fonts "original".
- Title and breadcrumb from L.start({ref, deckFrame: true, crumb: {..., sep: " → "}}).
- A: every text as stored; pictures kept are pictures in the original deck (logos, donuts, houses, buildings).
- Redrawn: only the breadcrumb, with P.frame's crumb (neither the object nor the frame carries it).

B: set_texts refills slots 0-19, all 15 table cells and the frame's source line (title, breadcrumb, panel heads, unit, axis 0/25/50%, years 2019-2022, growth callouts, categories, legend, insights label, table labels and numbers, stores per city, recommendation, source). One item more: four insight bullets instead of three (fit with no fixes). Shortened by hand: the peer cell "11.9% / 9.4% 13.1% / 10.2%" (wrapped to 3 lines and clipped the next row) and the panel-3 head (wrapped and pushed its legend into the donuts).

## Tool gaps
1. set_chart_data(007) raises NeedsGenerator: the chart is drawn bars, not native; no store tool changes a bar's height. B keeps the original bars with the axis relabelled (0/25/50% instead of 0/20/40%). (B)
2. extend(007 / 007p1, 3 or 5) raises NeedsGenerator ("layout not a regular row/column"); drop(respace=True) cannot take out a tier: the 2016 bars of tiers 3 and 4 are one custGeom shape. The chart's count could not change; the insights carry the count change. (B)
3. The donut percentages (61/69/71/72%) are pictures with no vectorised version in the store; B keeps them. (B)
4. The breadcrumb ("object 5") is in neither frame_object nor 007; P.frame draws it but has no separator colour option, so the arrows are navy, not grey C0C0C0. (A and B)
5. place(fonts="original") does not carry the source's default tab size (defTabSz=914400): text past its last tab stop lays out differently in LibreOffice ("tier-4" wraps under "tier-2", "Top 4" drops into the donut row). Shape XML otherwise matches the source (cs typeface becomes +mn-cs); the table XML is identical. (A and B)

## deck_lint (A and B the same)
- House style: 13 E 15 W (4:3 Calibri, white title on navy band; 14 margin warnings).
- Measured slide-7 profile: 4 E (insights box to 10.04 in, as the original; SimSun and Arial MT, as the original; #297ED4 off-palette x5), 1 W (8 accent-filled shapes).
