// H06-puzzle-rb B: same design, new content (texts set in build.py)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "", deckFrame: true });
  await L.save(pres, "candidate.pptx");
})();
