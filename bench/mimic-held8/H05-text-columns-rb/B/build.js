// H05 build B: changed content (6 columns instead of 5). Title through the harness; frame and blocks in build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Turnaround programme: six workstreams", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
