// Build B: changed content. New title; frame, refilled header/footer and the graphics set (one fewer) in build.py.
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "AT-Kearney-charts", title: "Balance and momentum visuals", deckFrame: true });
  await L.save(pres, "candidate.pptx");
})();
