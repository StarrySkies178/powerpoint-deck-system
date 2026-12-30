# clone10: the tenth held-out set, built by the clone route (v2.243)

Rule written before the pick: rule.md (md5s of the frozen code in frozen.txt, taken before the pick). Selection:
selection.json (seed 20261210; six dense slides, four near-empty templates). One .pptx per slide in ppt/:
clone10-Hxx-A.pptx (the clone) and clone10-Hxx-B.pptx (new content changed in place, built by ten builders with the
frozen Generators/slideclone.py; scripts in work/Hxx/build.py, their reports in work/Hxx/report.md; brief: brief-B.md).
ppt/slides.json gives each slide's reference deck, the file it was cloned from and the page number.

Checks run on all twenty files: check_clean [] (file integrity, OLE previews, slide list), check_b(A, B) [] (no
narrowed text box, no moved title, no hole, no emptied runs). Open XML SDK 3.1: no errors, except Deloitte 79's chart
axis ids written as negative numbers (H01 A and B; PowerPoint writes these itself and opens them).

Not judged here: no LibreOffice pictures and no judge. The planner draws them in PowerPoint.
