// Build A: the slide's title and empty slide; build.py places the deck frame and the stored objects.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Case-2024-CVCJ-JORU-rebuilt", deckFrame: true,
    title: "Competitive Analysis: The whole market is very prospective; the community\ncare and mid-end service may become the blue ocean of the market" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
