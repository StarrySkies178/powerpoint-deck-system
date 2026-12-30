// H07 build A: copy of McKinsey-frequently-used slide 282 (title from the frame; objects placed by build.py)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "McKinsey-frequently-used", title: "EXHIBIT TITLE", deckFrame: true });
  await L.save(pres, __dirname + "/candidate.pptx");
})();
