// H03 build A: copy of Case-2024-BSTORM-DAJIA slide 11.
// build.js makes the slide and its title; build.py (run after, with A/ as working directory) places the
// deck's frame and the slide's stored object (case24-bstorm-011, its two pictures swapped for their
// vectorised versions 011v1 and 011v3) with their original colours and fonts.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
// the title's two lines and its look (not bold, "B" in red, 26.5 pt, at the source position) are set in build.py
const title = "B Operation: Creating a virtuous operating cycle by upgrading the community service and HRM mechanism to increase profitability and social responsibility";
(async () => {
  const { pres } = L.start({ title });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
