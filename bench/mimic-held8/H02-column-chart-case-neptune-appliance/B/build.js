// H02 build B: same design as slide 7 of Case-2017-OnTheNeptune-appliance-digital, invented content.
// Title + breadcrumb from the framework frame; deck frame and the refilled stored object are placed by build.py.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2017-OnTheNeptune-appliance-digital", deckFrame: true,
    title: "Lower-tier cities offer the fastest growth in refrigerator sales and a weaker field of rivals",
    crumb: { items: ["Background", "Market Sizing & Competition", "Go-to-market"], current: 1, sep: " → " },
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
