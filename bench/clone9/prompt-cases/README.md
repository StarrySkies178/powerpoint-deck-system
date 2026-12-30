# PowerPoint prompt cases (v2.243)

Files PowerPoint could not open cleanly, kept as they were, and three it opened (tests: scripts/test_slideclone.py).

- H07-A.pptx (McKinsey 282) and H10-A.pptx (BCG 22): cloned from the LibreOffice .ppt conversion. Cause: every
  p:oleObj has an empty spid and no preview picture (no p:pic, no mc:AlternateContent Fallback); PowerPoint's own
  conversion (bench/ppt-render/conv) writes progId, spid, and a Fallback p:pic. check_clean now flags both.
  Also found while re-cloning from the PowerPoint conversions: viewProps.xml lists other slides in the outline view,
  which kept six extra slide parts in a one-slide clone (BCG 22). clone_slide now drops them; check_clean flags any
  slide part that is not in the slide list.
- H02-B.pptx (Bainology 5 B): NOT broken. The planner's first PowerPoint stop on it was a glitch; it opened twice in a
  row on a retest (look.md v2.253). Its test now checks that check_clean passes it; the five bisect files were moved
  to _to_delete/bisect-H02B (v2.254). check_b still flags its emptied runs (a B fault, not an opening fault).
- H03-A-ok, H09-A-ok, H08-B-ok: opened by PowerPoint (look.md v2.241); must pass check_clean.
- H05-A-lo, H06-A-lo: the A clones RB 216 and RB 399 B were built on (LibreOffice .ppt conversion; they opened). The
  clone9 A copies of RB 216, RB 399, McKinsey 282 and BCG 22 are now cloned from PowerPoint's conversions.
