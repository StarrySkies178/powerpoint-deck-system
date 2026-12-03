// bench_lib.js: what a build.js uses. It only calls the framework's own generators (GEN dir).
// start({ ref }) applies the reference's style profile (Style/refs/<deck>.profile.json) when the generators support it.
// start({ ref, deckFrame: true }) (v2.168): footer and page number come from objstore.frame_object, not the profile.
const path = require("path"), fs = require("fs");
const GEN = process.env.GEN || path.resolve(__dirname, "../../Generators");
const PROFILES = process.env.PROFILES || path.resolve(__dirname, "../../Style/refs");   // <deck>.profile.json
const pptxgen = require("pptxgenjs");
const HOUSE = require(path.join(GEN, "house.js"));
const P = require(path.join(GEN, "patterns.js"));
const S = require(path.join(GEN, "patterns_story.js"));
function start(f) {
  let prof = null;
  if (f.ref && P.useStyle) {
    const pf = path.join(PROFILES, f.ref + ".profile.json");
    if (fs.existsSync(pf)) prof = JSON.parse(fs.readFileSync(pf, "utf8"));
    // v2.168 (G18): deckFrame: the deck's own frame (objstore.frame_object) brings footer and page number, so the
    // profile's are left out (they were drawn twice: "1" over "161", two copyright lines)
    if (prof && f.deckFrame) { prof = JSON.parse(JSON.stringify(prof)); delete prof.footer; delete prof.page; }
    P.useStyle(prof);
  }
  const pres = HOUSE.newDeck(pptxgen, f.title);
  const slide = pres.addSlide({ masterName: HOUSE.LAYOUT.titleOnly });
  P.frame(pres, slide, { title: f.title, subtitle: f.subtitle, source: f.source, crumb: f.crumb });
  if (f.deckFrame) slide.slideNumber = null;
  return { pres, slide, B: P.BODY, P, S, HOUSE, prof };
}
async function save(pres, out) { await pres.writeFile({ fileName: out }); await HOUSE.finalize(out); }
module.exports = { start, save, P, S, HOUSE };
