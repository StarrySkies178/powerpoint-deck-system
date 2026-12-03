// H03 build B: same design, new content, one right-hand panel fewer (2 instead of 3).
// The stored charts (rb-420c1..c4) are drawn shapes: set_chart_data raises NeedsGenerator and names chartIn,
// so the three charts are native line charts from S.chartIn, in the original's colours.
// Frame and boxes are placed in build.py. Style profile measured on RB slide 420 by scripts/make_style_profile.py.
const path = require("path"), { execFileSync } = require("child_process");
const ROOT = path.resolve(__dirname, "../../../..");
const REF = "/tmp/conv/Roland-Berger-modules.pptx";
execFileSync("python3", [path.join(ROOT, "scripts/make_style_profile.py"), REF,
  path.join(__dirname, "Roland-Berger-modules.profile.json"), "--slides", "420-420"], { stdio: "ignore" });
process.env.PROFILES = __dirname;
const L = require(path.join(ROOT, "bench/lib/bench_lib.js"));
const YEARS = ["2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024"];
const DATA = {
  group:  { rev: [235, 252, 273, 262, 293, 317, 338, 363], ebitda: [82, 89, 98, 91, 107, 119, 130, 142], max: 400, unit: 50 },
  europe: { rev: [140, 148, 155, 150, 162, 171, 178, 186], ebitda: [52, 55, 58, 54, 61, 66, 70, 74], max: 200, unit: 50 },
  asia:   { rev: [95, 104, 118, 112, 131, 146, 160, 177], ebitda: [30, 34, 40, 37, 46, 53, 60, 68], max: 200, unit: 50 },
};
(async () => {
  const { pres, slide, S } = L.start({ ref: "Roland-Berger-modules", title: "Revenue and EBITDA by region, EUR m", deckFrame: true });
  const chart = (d, box) => S.chartIn(pres, slide, {
    type: "line", labels: YEARS, colors: ["6CAAC0", "366B7E"],
    series: [{ name: "Revenue", values: d.rev }, { name: "EBITDA", values: d.ebitda }],
    options: { showLegend: false, valAxisHidden: false, valAxisLineShow: true, valAxisMinVal: 0, valAxisMaxVal: d.max,
      valAxisMajorUnit: d.unit, valAxisLabelFontSize: 10, catAxisLabelFontSize: 10, dataLabelFontSize: 10,
      valAxisLineColor: "000000", catAxisLineColor: "000000", valAxisLabelColor: "000000", catAxisLabelColor: "000000",
      dataLabelColor: "000000", valGridLine: { style: "none" } },
  }, box);
  chart(DATA.group, { x: 0.74, y: 2.98, w: 4.12, h: 2.2 });     // left box (rb-420 rect 0.68-4.91 x 2.59-5.22 in)
  chart(DATA.europe, { x: 5.72, y: 1.33, w: 4.12, h: 1.47 });   // top right box (0.92-2.83 in)
  chart(DATA.asia, { x: 5.72, y: 5.40, w: 4.12, h: 1.47 });     // bottom right box (4.99-6.90 in)
  await L.save(pres, path.join(__dirname, "candidate.pptx"));
})();
