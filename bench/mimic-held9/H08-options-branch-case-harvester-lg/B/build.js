// H08 build B: same design as Harvester LG slide 16, new content, one option fewer (five segments, not six).
// Breadcrumb from the bench harness; the title is the stored object's own title box, refilled in build.py.
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres, slide } = L.start({
    ref: "Case-2016-Harvester-LG-HH-expansion", deckFrame: true, title: "",
    crumb: { items: ["Company Overview", "Industry Analysis", "Expansion Strategy"], current: 2, sep: " \u2192 " },
  });
  await L.save(pres, __dirname + "/candidate.pptx");
})();
