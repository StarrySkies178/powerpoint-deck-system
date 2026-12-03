// Build A: title from the framework frame (style profile measured by scripts/make_style_profile.py from the
// reference deck, title band/rule/footer removed because the stored object and frame object carry them);
// everything else is placed from the store by build.py.
const path = require("path");
process.env.PROFILES = __dirname;
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Case-2020-Vaccine-rebuilt", title: "Customer trends pose 2 key questions to Supermonkey’s future strategy" });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
