A: built
B: built

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## Stored objects placed
- Frame: frame_object(Templates/Case-2017-LittleBoat-GREE-digital.pptx, 13, "case-littleboat-gree") at the full slide, layer="back": red title band, breadcrumb, grey footer band, source line. B: 4 texts refilled with set_texts(fixed={0..3}).
- case-littleboat-gree-013 (whole converge diagram, 26 shapes, incl. PC/phone and logo pictures) at its own bbox, scale 1, colours and fonts "original". B: set_texts(ob, [], fixed={0..16}).
- Drawn by hand: only the title text box (white bold Arial 35 pt at the source box), because frame_object leaves titles out by design; centred where the source uses a hanging indent (line 2 starts about 0.13 in left).
- Deck: pptxgenjs at the source size (17284700 x 12966700 EMU), HOUSE.finalize with the source theme (Calibri via HOUSE.FONT.latin; Office colour scheme, dk1 000000). See gaps 1 and 2.
A matches a local render of the source pixel for pixel except the title rows.

## Build B
A retail bank's branch and app channels ("Phygital"): new title, breadcrumb, source line and every diagram label; one item more: the A2B bullet list has 3 bullets (3-paragraph item; new bullet takes the existing format). Wording fixes: vertical-bar text shortened (wrapped); breadcrumb "Strategy 1: Phygital network" came out smaller (set_texts keep-one-line step), shortened; "Omni-banking" chosen to fit the red bar's left margin. Accepted: "Personal advice & trust" sits left of centre; the takeaway's second line is close to its box's bottom.
extend(...013, n) raises NeedsGenerator ("NOT REPEATABLE ... single drawing", 'converge'); not needed.

## Tool gaps (none blocked A or B)
1. place(fonts="original"): text on the source theme font is stored as +mn-lt and falls to the target theme (house Arial), re-wrapping every Calibri box. frame_object resolves theme fonts; objects do not.
2. place(colours="original"): text without its own colour inherits the target tx1 (house dk1 313131) instead of the source 000000.
Both handled in deck setup (finalize with the source's theme font and colours), object not edited. Without those two lines: Calibri comes out Arial, black comes out dark grey. Coordinator: counted as tool gaps; the setup lines are kept and noted.

## deck_lint (house style)
A and B: 8 E (slide size, Calibri and Arial MT, C00000 and C40000, title 35 pt white at 0.69 in), 1 W (the source's 83 x 87 px phone picture).
