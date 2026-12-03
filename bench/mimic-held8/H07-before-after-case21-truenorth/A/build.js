// H07 build A. The title is the stored object's own (case21-truenorth-012, its OCR title box, placed by build.py):
// the source's first title line runs past the slide's right edge (wrap="none"), and the harness title placeholder
// (box to the slide edge, v2.195) wraps "community" onto a third line that runs into the "1 Front Distribution
// Center (FDC)" heading. So the harness slide is started with an empty title (deck frame mode).
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Case-2021-TrueNorth-Xianfeng-rebuilt", title: "", deckFrame: true });
  pres.title = "Channel expansion: Xianfeng should improve O2O business in community stores for different purchasing scenarios with focused on quality";
  await L.save(pres, "candidate.pptx");
})();
