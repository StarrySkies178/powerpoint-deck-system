A: built (gaps 1 and 2: title, label wraps)
B: built (gaps 3, 4, 6 visible)

(Saved by the coordinator from the builder's reply, condensed: subagents may not write report files.)

## A
L.start(ref, title, deckFrame); frame_object(deck, 10, "case-sssr-gree") full slide, layer back; case-sssr-gree-010 as is at its own box (scale 1), original colours and fonts. Nothing redrawn. Layout, table, bars, value chain, icons, frame and footer line up with original.png apart from the gaps.

## B
Same frame (source line via set_texts(fixed=)); the object exploded; value chain one row fewer (8 to 7) by drop of the Customer label, icon, dot, rule; every text refilled (Haier service-network story).

## Tool gaps
1. bench_lib.start / P.frame with no profile for this deck: the title goes into the house master's placeholder (navy, bold, about 0.1 in low); the slide needs white 26 pt regular on the frame's red band; no harness option. A and B.
2. place's no-wrap rule (3 words or fewer, and _one_line) sets wrap="none" even at scale 1 where the source wraps: "Industry average" runs into "Gree"; "Hisense Kelon" past the panel edge; "operation" no longer on a second line in the legend; "58" about 0.2 in high; the header line holding panels 1 and 2 no longer wraps as in the original render. A (and B).
3. set_texts -> _keep_one_line on the header box holding both panel headers split by a tab (sz 2100 with baseline, then 1400): measured at 21 pt, both runs shrunk to 12 pt; panel 1's header about 8 pt. B.
4. set_texts on PDF-import label boxes sized to the old words: new labels not centred in their value-chain bars ("Factory", "Online stores", "Installation"); "Product flow" about 0.4 in left. B.
5. Drawn bars (each row one path): no store tool sets bar heights; B keeps the original proportions (about x0.9 / x1.1).
6. extend(..., 7 or 9) on the value chain: with indices only the label boxes moved (icons, dots, rules stayed); without, NeedsGenerator pointing to chevronProcess (wrong form). drop(respace=True) on a middle row moved the legend and the conclusion box too. B drops the last row without respace: the offline line and column rules run about 0.5 in past the last dot; no tool shortens a line.

## deck_lint (house style, no profile)
A 6 E (1 overflow on the tab-joined header, 1 font, 4 off-palette), 6 W. B 5 E, 6 W.
