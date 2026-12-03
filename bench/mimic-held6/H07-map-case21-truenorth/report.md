A: built (keeps the reference's five picture crops: gaps 1 to 4)
B: built (one item more: Year 4; ratings and map content unchanged: gap 5)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
L.start(deckFrame); title two runs at 24 pt #09090A (26 pt wraps to three lines in the house placeholder). frame_object(deck, 10, "case21-truenorth"), layer back; case21-truenorth-010 as is at its own bbox, original colours and fonts. Nearly identical to original.png: title about 0.2 in further left, its second line bold (the placeholder forces bold).

## B
Same object refilled with set_texts over all 31 texts; set_chart_data adds Year 4 (new values for 4 zones and totals); the Year-1 outside label (part 68) taken with element() and placed beside the new Year-1 column; drop([26, 46, 86]) removes the garbled "adopt t su b" left from the rebuild; frame source refilled.

## Tool gaps
1. Map not fully vector: swap(ob, 52, 010v1) works but v1 traces the navy dashed zone rings and leader lines as white gaps; v1 still holds two picture crops (parts 104, 105, the zone zooms); dropping them removes the Southern-zone zoom (picture only).
2. Harvey table not fully vector: 010v3 keeps Harvey balls, the red ellipse and the "A" smudge as pictures (parts 68 to 75), turns the Control / Sub-franchise ball into the text "《)", and its aspect (3.46 vs 3.27) misaligns "Cost" and "Sub-franchise".
3. No vector version of part 53 (Chongqing patch) or parts 55, 56 (Harvey-ball columns).
4. A keeps the five pictures as the reference deck holds them; if the brief's no-picture rule applies to them, neither build can be done with the store objects (map rings, zoom maps, Harvey balls).
5. B could not change the Harvey ratings, the "Cost" / "Sub-franchise" labels and circled row, or which provinces, flags and rings show.
6. element() keeps the whole object's chart parts: placing part 68 alone wrote an unused second chart and workbook (chartObj2, rIdC2); worked round with element(drop(ob, [94]), 68).
7. Title: placeholder bold overrides bold: false for line 2; title runs set pres.title to "[object Object]" (reset in build.js).

## deck_lint (house style, no profile)
A 6 E 6 W (deck colours off-palette, title colour, 7.5 pt in "adopt t su"); B 5 E 5 W.
