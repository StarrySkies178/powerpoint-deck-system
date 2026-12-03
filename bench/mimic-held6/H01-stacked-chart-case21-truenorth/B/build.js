// Build B (changed content): the slide shell from the harness; build.py then places the deck frame and the stored slide.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
// The title is the stored slide's own two title boxes (27 pt bold, "lower-tier cities" in its own box), so the harness title is left empty.
(async () => {
  const { pres } = L.start({ ref: "Case-2021-TrueNorth-Xianfeng-rebuilt", title: "", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
