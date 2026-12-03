// Build B: changed content (one attribute row fewer). Title here; the deck frame and the object in build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2016-Jaguar-Amorepacific-China",
    title: "Lumea should tailor each product line to one income-based consumer group",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
