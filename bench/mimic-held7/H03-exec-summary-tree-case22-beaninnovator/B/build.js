// Build B (changed content): title from the measured profile; deck frame and the slide's stored object, refilled, placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2022-BeAnInnovator-GenkiForest-rebuilt",
    title: "Executive Summary: Lumi Tea should focus on retail reach, pack pricing and a new cold-brew category to lift its growth",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
