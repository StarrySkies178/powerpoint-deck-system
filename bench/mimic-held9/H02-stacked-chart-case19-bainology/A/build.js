// Build A (same content): the deck's measured look + frame; the slide's own stored object goes in by build.py.
const L = require("../../../lib/bench_lib.js");
const path = require("path");
(async () => {
  const { pres } = L.start({
    ref: "Case-2019-Bainology", deckFrame: true,
    title: "Pandora is suffering from a revenue growth decline after fast growth in Mainland China as a new entrant to the fragmented fashion jewelry market",
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
