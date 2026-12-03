// H02 build A: copy of Case-2017-OnTheNeptune-appliance-digital slide 7. Title + breadcrumb from the framework frame;
// deck frame and the slide's stored object are placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2017-OnTheNeptune-appliance-digital", deckFrame: true,
    title: "Tier 3 & 4 cities show huge potential of growth in refrigerator consumption with lower competition",
    crumb: { items: ["Overview", "Market Landscape & Status Analysis", "Strategy"], current: 1, sep: " \u2192 " },
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
