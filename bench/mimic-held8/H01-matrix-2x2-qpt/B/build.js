// H01 build B: the design of QPT slide 118 with new content (10 points instead of 9).
// The slide carries only the title from the framework; the deck frame and the stored object are placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Quick-Presentation-Toolkit", title: "Stores by footfall and margin", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
