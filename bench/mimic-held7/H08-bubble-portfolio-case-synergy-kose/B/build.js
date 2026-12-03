// Build B (changed content): same design, new market (facial masks), the title from the deck-matched frame.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const title = "Concentrated Chinese Facial Mask Market is Led by Local Specialists with Hero Products while J/K and Western Brands Push Premium Masks";
  const { pres } = L.start({ ref: "Case-2016-Synergy-KOSE-expansion", title, deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
