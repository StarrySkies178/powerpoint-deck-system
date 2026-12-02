A: built
B: blocked

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

B is blocked on the change of count. B/candidate.pptx is still delivered as a partial build: same design, new title and new labels in all 16 boxes, original count. Neither build has the elbow connectors (gap 1).

## What was placed
- atk-001 (the slide's own object, 33 shapes), refilled with set_texts (A: XXX + 15 x XX; B: CEO, Operations, Commercial, Finance, ...), colours="original". Because of gap 1 not placed whole: each non-connector piece lifted with element(obj, i) and placed with place() at its own position at scale 1 (18 pieces: red top box, 15 grey and light boxes, bold sub-heading, "Organizational chart" running head). The 15 connectors (cxnSp, elements 0, 5-12, 20-22, 29-31) are left out.
- Frame: P.useStyle + HOUSE.newDeck + P.frame with an inline profile (profile.js; no Style/refs profile for this deck) measured from original-1920.png: 10 x 7.5 in, red rule at 0.35 in, 24 pt black title, 8 pt source, grey footer "A.T. Kearney Format_Library_MS2010" and page number.
- Logo: no AT Kearney logo file in Objects/Brand/logos, so a red text label (rule in Objects/images.md).
- Nothing redrawn by hand; no generator used for the chart.
- Remaining differences in A: no connectors; the running head stays on one line where the original wraps to two (place() sets wrap="none" on short labels); logo is a text label.

## B
New title, note/source and labels in all 16 boxes. The sub-heading and running head could not be changed (gap 3); the count could not be changed (gap 2). New labels fit at the stored sizes.

## Tool gaps
1. **objstore.place() breaks connector links (blocks the connectors in A and B).** place("candidate.pptx", 1, atk-001, bbox, STORE, texts=..., colours="original") renumbers every cNvPr id in the placed group but leaves each connector's a:stCxn / a:endCxn on the old numbers, which now belong to unrelated shapes (other connectors, a slot, even the slide-number placeholder: stCxn 25 points at "Slide Number Placeholder 0"). LibreOffice re-routes the connectors to those shapes so the lines run across the slide; PowerPoint would do the same once a box is moved. Needed: connection ids mapped to the new ids, or removed.
2. **objstore.extend() cannot change the count of one branch (blocks B's count change).** extend(obj, 2, indices=[4,23,24]) (middle branch 3 -> 2) also deleted the left branch's box at (1.92, 5.58 in) and shifted the right branch; extend(obj, 1, indices=[25,26]) also deleted the middle branch's second box; [14,15]->1 and [18,19]->1 each deleted boxes in both left sub-columns; [13,16]->1 also deleted a box in the second left sub-column; [4,23,24]->4 and [25,26]->3 (strict=False) resized neighbouring branches; extend(obj, 3, indices=[25,26]) and extend(obj, 2) with strict=True raise NeedsGenerator ("org-chart: layout not a regular row/column -> generator 'orgChart'"). Cause: _lane_units ties the boxes of other branches at the same level to each repeated item. Needed: one box added to or removed from one branch, the others left alone. The orgChart generator here would be a work-around.
3. **set_texts cannot refill non-slot text boxes (B's labels).** The sub-heading "Elbow connectors, boxes are rectangle or left-right arrows" (element 27) and the running head "Organizational chart" (element 32) are not slots, so B keeps them.

## deck_lint (house style; no AT Kearney profile file exists)
- A: 4 errors (slide size 10 x 7.5 in, #9B1717 off-palette, title black, title not bold: the reference's own look), 9 warnings (6 margins: the original uses 0.27 in; 8 pt source; empty space; thin body text).
- B: the same 4 errors and 9 warnings.
