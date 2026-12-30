// Build B: same design as A with new content; build.py places the deck frame and the refilled stored objects.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Case-2024-CVCJ-JORU-rebuilt", deckFrame: true,
    title: "Competitive Analysis: Pet-care spending keeps growing fast; mobile\ngrooming and mid-price clinics may become the open field of the market" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
