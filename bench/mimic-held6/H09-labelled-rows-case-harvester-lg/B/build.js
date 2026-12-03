// H09 build B (changed content, same design): slide, title and breadcrumb from the harness; frame and content from the store (build.py)
const path = require("path"), { execFileSync } = require("child_process");
const ROOT = path.resolve(__dirname, "../../../..");
// The deck has no style card in Style/refs: measure its profile with the framework's own script, from slide 18 itself
// (a whole-deck median adds a title rule at 2.03 in that this slide does not have), into this folder.
execFileSync("python3", [path.join(ROOT, "scripts/make_style_profile.py"), path.join(ROOT, "Templates/Case-2016-Harvester-LG-HH-expansion.pptx"),
  path.join(__dirname, "Case-2016-Harvester-LG-HH-expansion.profile.json"), "--slides", "18-18"], { stdio: "ignore" });
process.env.PROFILES = __dirname;
const L = require(path.join(ROOT, "bench/lib/bench_lib.js"));
const { pres } = L.start({
  ref: "Case-2016-Harvester-LG-HH-expansion",
  title: "C2Mid-tier make-up market: Lead with drugstore chains, grow through social commerce",
  crumb: { items: ["Company Overview", "Industry Analysis", "Expansion Strategy"], current: 2, sep: " → " },
  deckFrame: true,
});
L.save(pres, path.join(__dirname, "candidate.pptx")).then(() => console.log("saved"));
