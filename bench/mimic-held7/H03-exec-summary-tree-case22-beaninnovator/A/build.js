// Build A (same content): title from the measured profile, deck frame and the slide's stored object placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2022-BeAnInnovator-GenkiForest-rebuilt",
    title: "Executive Summary: Genki Forest should focus on channel expansion, pricing and new business opportunities to achieve a better growth performance",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
