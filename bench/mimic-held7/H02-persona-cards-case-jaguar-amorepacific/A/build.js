// Build A: same content. The slide frame (title); the deck's frame and the stored object are placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2016-Jaguar-Amorepacific-China",
    title: "AMOG should select brands based on segment-­‐designated consumer groups",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
