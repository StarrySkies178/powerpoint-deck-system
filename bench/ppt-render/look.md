# clone9 drawn by PowerPoint (2026-12-29, planner chat's own look; not Mike's)

PDFs in `pdf/`, PowerPoint-converted .pptx of the six old .ppt decks in `conv/` (originals in Templates/ untouched), test copies in `src/`.

| slide | A copy | why | B new content |
|---|---|---|---|
| H01 CVCJ 4 | NOT OK | the rebuilt reference itself is broken (doubled axis, grey smears, crushed text) | NOT OK, same |
| H02 Bainology 5 | OK | pixel-identical to the reference page | opens fine on a retest (the first stop was a glitch, not a fault); B not judged |
| H03 Deloitte 43 | OK | | OK |
| H04 BSTORM 15 | NOT OK | the rebuilt reference is broken (missing equals/plus, "Deliverto", black bar, smears) | NOT OK, same |
| H05 RB 216 | OK | "... weeks" does not wrap in PowerPoint | OK |
| H06 RB 399 | OK | | NOT OK: fourth puzzle piece missing |
| H07 McKinsey 282 | NOT OK | opens only as [Repaired] and draws blank (embedded objects from the LibreOffice .ppt conversion) | does not open |
| H08 Harvester 16 | OK | differs from the reference only in the logo patch, by eye the same; the reference is clean in PowerPoint | NOT OK: title rides up, letter box hits the second line |
| H09 LittleBoat 5 | OK | pixel-identical; the reference is clean in PowerPoint | OK |
| H10 BCG 22 | NOT OK | does not open (same embedded-object cause suspected) | does not open |

A: 6 of 10. B: 3 of 10. LibreOffice had wrongly failed Bainology 5, Harvester 16, LittleBoat 5 and RB 216.
CORRECTION 2026-12-29 23:20: clone9-H02-B opens normally; H07-A and H10-A failed again on a retest, so those two are real.

**STOP (Mike, 2026-12-30): do not open PowerPoint on his Mac while he is using it. Ask him for a time first, every time. This replaces the 2026-12-29 permission.**

## How to render with PowerPoint (needs Mike's Mac; he allowed it 2026-12-29, test copies only)
1. `open -a "Microsoft PowerPoint" <file>` (a script `open` jams on a file-access prompt), wait 8 s (25 s for AT-Kearney).
2. `osascript ppt.applescript <name without ext> <out> pdf|pptx`: about 7 to 12 s a file.
3. NOT OPEN, or "[Repaired]" in the name, means PowerPoint had to repair the file or stopped on a prompt: retest once after a restart, because a single NOT OPEN can be a glitch (it was for clone9-H02-B and clone10-H04-A); a second one is a FAIL of the file. Nothing after it will work until PowerPoint is restarted. Never do this while Mike has a presentation of his own open; check `count of presentations` is 0 first.
