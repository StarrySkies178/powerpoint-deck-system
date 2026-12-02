A: built
B: built (content changed; the extra/fewer phase row could not be made, see Tool gaps)

(Saved by the run's coordinator from the builder's reply: the builder's own Write of report.md was refused as a subagent report file.)

# H05-text-columns-rb: Roland Berger modules slide 217 ("Project procedure")

## Objects placed
- rb-217, the slide's only stored object (38 shapes: header bars, 6 phase/weeks chevrons, 4 feature boxes, number chips 1-4), placed in both builds at its own bbox (scale 1) with colours="original" (accent1 366B7E, accent2 B2D2DE).
- A: refilled via place(..., texts=...) / set_texts with the slide's own placeholder text ("...", "…", "Phase I / / ...", "… / weeks"), which the store had emptied into its 14 slots.
- B: same object, all 14 slots refilled: phases Diagnosis / Concept / Roll-out, 4 box headings, 2-3 bullets per box instead of 1, 4 / 6 / 8 weeks; title "Integration project: three phases in 18 weeks".
- No picture embedded; all native shapes and text.

## Drawn outside the store (frame)
- Frame via P.useStyle(profile) + L.start + L.save, the profile written inline (no RB profile exists): 10.835 x 7.5 in, title Arial 21 pt bold black at 0.80 / 1.06 in, thin dark rule 173037 at 0.83 in.
- Footer "Module und Variations_E | 217" as two text boxes.
- No RB logo in Brand/logos: text label "Roland Berger / Strategy Consultants" (rule in Objects/images.md).

## Result
- A: almost identical to original.png; differences: "Project features" and "Phase II" on one line instead of two (gap 2); logo is a text label.
- B: clean; longer bullets wrap inside their boxes; nothing overflowed or needed manual fixing.

## deck_lint
- House style: A 4 E / 2 W, B 4 E / 0 W (all 4 E are the reference's own frame: slide size, title 21 pt, black, left edge 0.80 in).
- Measured profile: A 0 E / 2 W (topic title, thin: 22 words), B 0 E / 0 W.

## Tool gaps
1. **extend (blocks the count change in B).** objstore.extend(rb-217, n) for n = 2, 3, 4, 5, and with indices= the phase chevrons [12,13,22], weeks chevrons [24,25,28], chips [34,35,36,37], row-1 boxes [6,9]: every call raised NeedsGenerator "text-columns: layout not a regular row/column -> generator 'textColumns'". Needed: one phase row more or fewer (chevron + feature box + weeks chevron together; rows differ in height and row 1 holds two boxes), or one box more or fewer in a row. Using textColumns only because extend failed would be a work-around, so B keeps 3 rows / 4 boxes and changes the count only inside the boxes. Blocked: B (the structural item change).
2. **set_texts on non-slot text (minor, A and B).** With slots, set_texts fills only the 14 slots: the column headers ("Phases", "Project features", "Time required") and chips 1-4 cannot be refilled (B keeps them). The stored "Project features" and "Phase II" boxes carry wrap="none", so they render on one line where the original wraps to two; no store call changes a non-slot box's text or wrap.
