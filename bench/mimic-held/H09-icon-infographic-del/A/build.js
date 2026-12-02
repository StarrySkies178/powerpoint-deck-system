// Build A: frame (title, footer, page number) from the Deloitte-timesaver profile; the puzzle object is placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Deloitte-timesaver", title: "Connectors with puzzle pieces" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
