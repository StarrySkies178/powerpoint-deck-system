// Build A (same content): deck frame + the slide's stored object, original colours and fonts (build.py places them).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const title = "Fragmented Chinese Skin Care Market is Dominated by Mature Western Brands with Full Product Lines and Aggressively Expanding J/K brands";
  const { pres } = L.start({ ref: "Case-2016-Synergy-KOSE-expansion", title, deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
