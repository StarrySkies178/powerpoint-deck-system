// Build B: same design as slide 14, new content (revised 2023E-2027E forecast, one more bar in the top-right chart).
// Title from the build's own frame (profile copy in profB/: as A but title box 12.6 in wide, since this title needs no overflow); everything else placed by build.py.
const path = require("path");
process.env.PROFILES = path.resolve(__dirname, "../profB");
const L = require("../../../lib/bench_lib.js");
(async () => {
  const { pres } = L.start({
    ref: "Case-2022-BeAnInnovator-GenkiForest-rebuilt",
    title: "Genki Forest should enter sparkling milk, a 24 Bn CNY market by 2027,\nwhich its own consumers and carbonated-drink buyers already favour",
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
