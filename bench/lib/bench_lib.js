// bench_lib.js: what a build.js uses. It only calls the framework's own generators (GEN dir).
// start({ ref }) applies the reference's style profile (Style/refs/<deck>.profile.json) when the generators support it.
// start({ ref, deckFrame: true }) (v2.168): footer and page number come from objstore.frame_object, not the profile.
// v2.186: a deck with no profile gets one measured from its source slide (start({ ref, slide }), or the case's case.json).
const path = require("path"), fs = require("fs");
const GEN = process.env.GEN || path.resolve(__dirname, "../../Generators");
const PROFILES = process.env.PROFILES || path.resolve(__dirname, "../../Style/refs");   // <deck>.profile.json
const pptxgen = require("pptxgenjs");
const HOUSE = require(path.join(GEN, "house.js"));
const P = require(path.join(GEN, "patterns.js"));
const S = require(path.join(GEN, "patterns_story.js"));
// v2.186 (C10): a deck with no style profile. The copy takes the source deck's own page size, title look and frame:
// the profile is measured from the source slide itself (scripts/make_style_profile.py --slides N-N) instead of
// falling back to the house style (a 11.7 x 8.3 in mono slide was fitted into 13.333 x 7.5 at 0.906, an SSSR
// title landed navy and bold on the deck's red band). The source deck is Templates/<ref>.pptx, or the .ppt's
// conversion in CONV (default /tmp/conv, the Mac uses $HOME/conv); the slide is f.slide, else the case's case.json.
const ROOT = path.resolve(__dirname, "../..");
function measuredProfile(ref, slide) {
  const cands = [path.join(ROOT, "Templates", ref + ".pptx"),
                 path.join(process.env.CONV || "/tmp/conv", ref + ".pptx"), path.join(process.env.HOME || "", "conv", ref + ".pptx")];
  const deck = cands.find((p) => fs.existsSync(p));
  if (!deck || !slide) return null;
  const out = path.join(require("os").tmpdir(), `measured-${ref}-${slide}.profile.json`);
  // v2.204 (C20): a cached measurement older than the deck or than make_style_profile.py is measured again (a fix to
  // the profile never reached builds while an old /tmp file stood)
  const msp = path.join(ROOT, "scripts", "make_style_profile.py");
  const stale = fs.existsSync(out) && [deck, msp].some((p) => fs.statSync(p).mtimeMs > fs.statSync(out).mtimeMs);
  if (!fs.existsSync(out) || stale) {
    require("child_process").execFileSync("python3", [path.join(ROOT, "scripts", "make_style_profile.py"), deck, out,
      "--slides", `${slide}-${slide}`], { stdio: "ignore" });
  }
  return fs.existsSync(out) ? JSON.parse(fs.readFileSync(out, "utf8")) : null;
}
function caseSlide(ref) {          // the case's own source slide, when start() is called from <case>/A or <case>/B
  try {
    const cj = path.resolve(path.dirname(require.main.filename), "..", "case.json");
    const c = JSON.parse(fs.readFileSync(cj, "utf8"));
    return c.deck === ref ? c.slide : null;
  } catch (e) { return null; }
}
function start(f) {
  let prof = null;
  if (f.ref && P.useStyle) {
    const pf = path.join(PROFILES, f.ref + ".profile.json");
    if (fs.existsSync(pf)) prof = JSON.parse(fs.readFileSync(pf, "utf8"));
    else prof = measuredProfile(f.ref, f.slide || caseSlide(f.ref));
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
