// H08 build A: a copy of Harvester LG slide 16. The breadcrumb from the bench harness (measured profile, deck frame);
// the title is the slide's own (part 0 of the stored object, 36 pt "A" + 26 pt text), so the harness title is left
// empty. The deck's frame and the stored objects are placed by build.py.
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres, slide } = L.start({
    ref: "Case-2016-Harvester-LG-HH-expansion", deckFrame: true, title: "",
    crumb: { items: ["Company Overview", "Industry Analysis", "Expansion Strategy"], current: 2, sep: " \u2192 " },
  });
  await L.save(pres, __dirname + "/candidate.pptx");
})();
