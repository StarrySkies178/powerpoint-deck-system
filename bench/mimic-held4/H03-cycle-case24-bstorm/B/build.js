// H03 build B: the design of Case-2024-BSTORM-DAJIA slide 11 with new content (a fitness club).
// build.js makes the slide and its title; build.py (run after, with B/ as working directory) places the
// deck's frame and the slide's stored object (case24-bstorm-011, its two pictures swapped for their
// vectorised versions 011v1 and 011v3) with their original colours and fonts, refilled with new text and one facet fewer.
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
// the title's two lines and its look (not bold, "B" in red, 26.5 pt, at the source position) are set in build.py
const title = "B Operation: Building a virtuous member cycle by upgrading club coaching and HR mechanism to grow revenue and the club's community health impact";
(async () => {
  const { pres } = L.start({ title });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
