# Eleventh held-out set (clone route): the rule, written before the pick (2026-12-29, v2.254)

Command: `python3 bench/scripts/pick_heldout.py --seed 20261211 --exclude bench/mimic-held/selection.json,bench/mimic-held2/selection.json,bench/mimic-held3/selection.json,bench/mimic-held4/selection.json,bench/mimic-held5/selection.json,bench/mimic-held6/selection.json,bench/mimic-held7/selection.json,bench/mimic-held8/selection.json,bench/mimic-held9/selection.json,bench/clone10/selection.json --min-dense 6 --max-template 4 --exclude-listed review/picture-text-remaining-by-value.md --exclude-decks case24-cvcj,case24-bstorm --clonable --out bench/clone11 --write`

- The tenth set's rule (kinds in order, at most two slides a deck, at least six dense slides, at most four near-empty templates), seed 20261211.
- Left out: the hundred slides of held-out sets 1 to 9 and clone10, every slide named in review/picture-text-remaining-by-value.md, the CVCJ-JORU and BSTORM-DAJIA decks (reference chat), slides the clone route cannot reach, and every page quarantined as needs redraw (review/needs-redraw.md: 308 pages still the automatic OCR rebuild; the pool leaves out index entries marked needs_redraw).
- Code frozen before the pick: md5s in frozen.txt (Generators/slideclone.py, scripts/test_slideclone.py 26/26, bench/scripts/pick_heldout.py, this file).
- Build: A = clone_slide(source_for(template), page) (one footer kept); B = new content changed in place by builders with slideclone's helpers only; check_clean and check_b must return []. One .pptx per slide in bench/clone11/ppt/ (clone11-H01-A.pptx ...) with slides.json.
- Not judged here: no LibreOffice pictures, no judge. The planner draws them in PowerPoint.
