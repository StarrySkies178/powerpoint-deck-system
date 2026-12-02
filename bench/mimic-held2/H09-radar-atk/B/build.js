// H09 build B: same design, new content: six criteria (one axis more) and seven suppliers (one series fewer).
process.env.PROFILES = process.env.PROFILES || require("path").resolve(__dirname, "..");
const path = require("path");
const L = require(path.resolve(__dirname, "../../../lib/bench_lib.js"));
const { pres, slide, S } = L.start({ ref: "AT-Kearney-charts", title: "Supplier scorecard – Six purchasing criteria" });
const labels = ["Price", "Quality", "Delivery", "Service", "Innovation", "Risk"];
const series = [
  ["Supplier 1", [8.5, 9.0, 7.5, 6.0, 4.0, 5.5]], ["Supplier 2", [4.0, 5.5, 8.0, 7.5, 6.5, 3.0]],
  ["Supplier 3", [6.0, 4.5, 3.0, 2.5, 8.5, 6.0]], ["Supplier 4", [3.5, 2.5, 4.5, 5.0, 2.0, 7.0]],
  ["Supplier 5", [1.5, 2.0, 1.0, 3.0, 1.5, 2.5]], ["Supplier 6", [2.5, 3.5, 2.0, 1.5, 3.0, 4.0]],
  ["Supplier 7", [7.0, 6.5, 6.0, 8.5, 7.5, 8.0]],
].map(([name, values]) => ({ name, values }));
const left = { x: 0.219, y: 2.592, w: 4.443, h: 4.403 }, right = { x: 5.321, y: 2.592, w: 4.443, h: 4.403 };
const opts = { legendPos: "b", legendFontSize: 12, catAxisLabelFontSize: 12, valAxisMaxVal: 10, valAxisMinVal: 0, valAxisMajorUnit: 1 };
S.chartIn(pres, slide, { type: "radar", labels, series, highlight: 0, options: { ...opts, valAxisHidden: false, valAxisLineShow: true, valAxisLineColor: "000000", valAxisMajorTickMark: "cross", valAxisLabelFormatCode: ";;;", catAxisLineShow: true, catAxisLineColor: "000000", catGridLine: { color: "000000", size: 0.5 }, valGridLine: { style: "none" } } }, left);
S.chartIn(pres, slide, { type: "radar", labels, series: series.map((s, i) => ({ name: s.name, values: s.values.map((v) => Math.min(10, v + [0.5, -0.5, 1, 0, -1, 0.5][i % 6])) })), highlight: 0, options: { ...opts, valAxisHidden: true, catAxisLineShow: true, catAxisLineColor: "000000", catGridLine: { color: "000000", size: 0.5 }, valGridLine: { color: "B4B4B4", size: 0.75 } } }, right);
L.save(pres, path.join(__dirname, "candidate.pptx"));
