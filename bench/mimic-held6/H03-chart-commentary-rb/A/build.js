// H03 build A: the slide's frame, title and stored objects (placed in build.py).
// Style profile measured on RB slide 420 by the framework's scripts/make_style_profile.py (unedited), written here.
const path = require("path"), { execFileSync } = require("child_process");
const ROOT = path.resolve(__dirname, "../../../..");
const REF = "/tmp/conv/Roland-Berger-modules.pptx";
execFileSync("python3", [path.join(ROOT, "scripts/make_style_profile.py"), REF,
  path.join(__dirname, "Roland-Berger-modules.profile.json"), "--slides", "420-420"], { stdio: "ignore" });
process.env.PROFILES = __dirname;
const L = require(path.join(ROOT, "bench/lib/bench_lib.js"));
(async () => {
  const { pres } = L.start({ ref: "Roland-Berger-modules", title: "Unit of measure", deckFrame: true });
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
