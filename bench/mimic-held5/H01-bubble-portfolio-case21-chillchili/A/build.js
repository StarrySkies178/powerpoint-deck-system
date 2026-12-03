// Build A: same content. Title and empty slide from the harness; frame and content from the store (build.py).
const path = require("path");
// this deck has no framework profile: a hand-measured one for this case (title look from original.png) is used
process.env.PROFILES = path.resolve(__dirname, "../profile");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({
    ref: "Case-2021-ChillChili-Xianfeng-rebuilt",
    title: "Fruit specialty chain market is fragmented with Pagoda being the top player,\nXF lags behinds in terms of 4 aspects",
    deckFrame: true,
  });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
