// Build A: the slide as is. Frame (title) from the harness; deck frame and the stored object placed by build.py.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "../profiles");   // look read from the original (no profile in Style/refs)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "AT-Kearney-charts", title: "PPT table tool – Gantt chart variation", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
