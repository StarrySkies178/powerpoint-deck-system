// Build B (changed content): the deck's measured look + frame; the slide's own stored object goes in by build.py.
const L = require("../../../lib/bench_lib.js");
const path = require("path");
(async () => {
  const { pres } = L.start({
    ref: "Case-2019-Bainology", deckFrame: true,
    title: "Pandora is slowing in Southeast Asia as a late entrant to a crowded fashion jewelry market, while its store network keeps growing",
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
