// H07 build B: same design as McKinsey 282, new content, three panels instead of four (objects placed by build.py)
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({ ref: "McKinsey-frequently-used", title: "CLOUD SPENDING BY REGION, 2021-24", deckFrame: true });
  await L.save(pres, __dirname + "/candidate.pptx");
})();
