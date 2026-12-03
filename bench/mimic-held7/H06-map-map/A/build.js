// H06-map-map, build A (same content): title from the measured profile of Maps-world-US-China slide 37,
// frame and map placed from the store by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Maps-world-US-China", slide: 37, title: "新疆省地图", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
