// H01 build A: copy of Case-2022-Fusion-GenkiForest slide 7 (temple). Title and breadcrumb from the harness;
// the deck frame and the slide's own stored object are placed by build.py.
const L = require("../../../lib/bench_lib.js");
// plain title: the original's bold runs ("RMB 21", "win", "war” and") are left out (tool gap: a title passed as
// runs comes out of P.frame with an a:pPr before every run, which is not valid DrawingML)
const title = "To achieve RMB 21 Bn revenue in 2026, GF should win \u201CPioneering war\u201D and \u201CDefensive War\u2019, to uphold the healthiness vision for all";
(async () => {
  const { pres } = L.start({ ref: "Case-2022-Fusion-GenkiForest-rebuilt", title, deckFrame: true,
    crumb: { items: ["Executive Summary", "Market Overview", "Strategy Design", "Implementation", "Appendix"], current: 2, sep: " >> " } });
  await L.save(pres, "candidate.pptx");
})();
