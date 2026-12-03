// H03 build B: changed content (other title, one factor fewer). Frame and hub-spoke come from the store (build.py).
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "BearingPoint-diagrams", title: "Retention drivers (3)", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
