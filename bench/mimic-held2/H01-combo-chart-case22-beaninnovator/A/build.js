// Build A: copy of case22-beaninnovator slide 14. Title from the build's own frame (deck profile measured by
// scripts/make_style_profile.py into this case folder; its rule, footer and page number switched off because the
// deck's own frame object and the stored slide object carry them). Everything else is placed by build.py.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "../prof");
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({
    ref: "Case-2022-BeAnInnovator-GenkiForest-rebuilt",
    title: "We recommend Genki Forest to seize the potential growth point of sparkling milk,\nwhich is well-accepted by existing consumers of Genki Forest as well",
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
