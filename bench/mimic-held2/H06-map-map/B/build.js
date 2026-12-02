// Build B: H06-map-map, changed content (invented example data). Same reference profile, wider title box.
const path = require("path");
process.env.PROFILES = __dirname;
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Maps-world-US-China", title: "2026年各片区门店数量（示例）" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
