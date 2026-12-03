// H06-map-map, build B (changed content): same design, new title; map placed and refilled by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Maps-world-US-China", slide: 37, title: "新疆游客量地图", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
