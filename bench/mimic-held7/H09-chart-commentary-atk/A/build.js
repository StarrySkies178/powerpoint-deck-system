// Build A: same content. Title + measured profile from the harness; frame and graphics placed in build.py.
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "AT-Kearney-charts", title: "Miscellaneous graphics", deckFrame: true });
  await L.save(pres, "candidate.pptx");
})();
