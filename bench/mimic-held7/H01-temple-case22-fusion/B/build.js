// H01 build B: same design as Case-2022-Fusion-GenkiForest slide 7 (temple), invented content.
// Title and breadcrumb from the harness; the deck frame and the slide's stored object are placed by build.py.
const L = require("../../../lib/bench_lib.js");
const title = "To reach RMB 22 Bn revenue in 2029, PS should win the “Expansion battle” and the “Renewal battle”, to make low-sugar tea a daily habit";
(async () => {
  const { pres } = L.start({ ref: "Case-2022-Fusion-GenkiForest-rebuilt", title, deckFrame: true,
    crumb: { items: ["Executive Summary", "Market Overview", "Strategy Design", "Implementation", "Appendix"], current: 2, sep: " >> " } });
  await L.save(pres, "candidate.pptx");
})();
