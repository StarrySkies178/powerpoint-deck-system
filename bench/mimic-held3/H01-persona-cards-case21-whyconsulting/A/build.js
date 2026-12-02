// Build A: copy of case21-whyconsulting slide 7. The JS part makes the slide and its title (profile measured from the
// reference deck into ../prof/); build.py then places the deck's frame and the slide's stored object.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "../prof");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2021-WhyConsulting-Pagoda-rebuilt",
    title: "There are 3 consumption trends, embodied by 4 types of Pagoda customers, and\ncustomer experience, convenience, proximity and product quality are KPCs",
  });
  await L.save(pres, path.resolve(__dirname, "candidate.pptx"));
})();
