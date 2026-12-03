A: built
B: built (one attribute row fewer instead of one persona column fewer: gap 1)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
L.start(ref, title, deckFrame) (10 x 7.5 in); frame_object(deck, 6, "case-jaguar-amorepacific") at (0, 0, 10, 7.5), layer back, original colours and fonts (red rule, logo, footer rule, page, Source, Notes); case-jaguar-amorepacific-006 as is (photos, people icon, money icons, red boxes, brand logos, native table), own bbox, original colours and fonts. Matches the original; three small differences ("Mid-end anti-aging" wraps, wider dashes, "Good taste" drops a line) appear the same in LibreOffice 24.2's render of the source slide itself.

## B
drop(obj, [19, 20, 21, 22]) (brand logos and "?"), table_size(rows=6) removes the "Brand option" row; set_texts(fixed=) new text everywhere; frame Source and Notes refilled; new title. Photos, icons and red boxes kept; the red boxes still line up. A blank band of about 0.9 in above Notes where the row was.

## Tool gaps
1. extend(obj, 3, indices=[2, 1, 3, 4], columns=True) then table_size(obj, cols=4): extend spaces the units over their old span while table_size re-divides the columns over the table width, so the outer units sit about 0.3 in off their column centres. The real fault: table_size(cols=)'s indent step sets every data column's marL and marR to the smallest found in any row (here 0); this PDF-made table centres and indents with marL, so every cell went flush left, bullets lost their hanging indent, money icons sat on the text. Needed: each row keeps its own indents.
2. extend(obj, 3 or 5), with or without columns=True: NeedsGenerator "persona-cards: layout not a regular row/column" (no generator).

## deck_lint
Measured profile: A 0 E 3 W; B 1 E 2 W (median body 10 pt: seems to count the Notes footnote). House style: 7 E 2 W each.
