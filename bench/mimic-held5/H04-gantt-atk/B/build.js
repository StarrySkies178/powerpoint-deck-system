// Build B: same design, new content (ERP rollout, two workstreams instead of two items).
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "../profiles");   // look read from the original (no profile in Style/refs)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "AT-Kearney-charts", title: "ERP rollout plan – two workstreams over FY2027/28", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
