// Build A: H06-map-map, same content. Title from the reference's measured profile (scripts/make_style_profile.py,
// title box set to where the original slide's centred title text sits); the map is placed by build.py.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "..");
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "Maps-world-US-China", title: "天津市地图" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
