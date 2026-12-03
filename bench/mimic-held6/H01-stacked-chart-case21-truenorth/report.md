A: built
B: built in part (one brand fewer; the market-size chart keeps its original data: gap 1)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
L.start(ref, title "", deckFrame) (the stored slide brings its own two 27 pt title boxes, "lower-tier cities" after the traced "&"); frame_object(Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx, 4, "case21-truenorth") at (0, 0, 13.333, 7.5), layer back; case21-truenorth-004 as is at its own bbox (158 parts, both native charts), original colours and fonts. Render matches original.png almost pixel for pixel. Parts 82 and 83 (the deck's own picture fragments of the market chart, under native chart1) kept as pictures of the original deck (dropping them loses "~750" and the dashed connectors; DROP=82,83 takes them out).

## B
set_texts (62 boxes) gives new wording throughout (title, panel heads, flow, bullets, callout, trend rows, chart heading, 2021.12). Brand chart 3 -> 2 brands (Nayuki out): drop of its label and logo (parts 142, 55-78) and chart2 (part 157); five Nayuki logo pieces in the frame dropped (drop(frame, [1..5]), frame placed at its re-measured bbox); chart2 lifted alone (drop(full, all but 157)), refilled with set_chart_data (2 categories, series Tier3+/Tier2/Tier1), placed at 2/3 of its width so the bars keep the original pitch under the Starbucks and Heytea labels. Nayuki's slot stays white.

## Tool gaps
1. set_chart_data(obj, cats, series, chart="chart1") updates the values but leaves the per-point custom data labels (c:dLbl/c:tx/c:rich: 72%, 9%, 17% ...) as static old text; only labels past the new count are removed. Blocks B's market-size chart change (chart1, its legend, years, ~1,000/~1,300, CAGR table keep the original numbers).
2. drop(obj, nayuki_parts, respace=True) moved nothing (chart2 counts as a larger part beside the list, the dropped item was last); set_chart_data spreads 2 bars over the full plot width, so labels and bars no longer line up. Worked round with the separate chart placement above.
3. Store data: chart part case21-truenorth-004c2 lacks the per-colour originals (ds:c); with colours="original" its bars come out 4F81BD / 586A81 instead of 032064 / 758698 (the slide object's own chart2 used instead).
4. element(obj, 157) keeps both chart parts in obj["charts"] (an unused chart1 part would be placed); drop used instead.

## Left out
B: chart1's data (gap 1); "Repurchase" and "Urgent need of integration" are traced glyph outlines (parts 5, 4), kept.

## deck_lint (house style, no profile)
A 13 E 16 W; B 12 E 10 W; all from the original's own formatting.
