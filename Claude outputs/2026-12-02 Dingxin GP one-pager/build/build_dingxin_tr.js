// Slide 2 for KVPE: Dingxin Capital track record, fund by fund (v2, after the user's "list all the funds, their returns and
// quartiles; more visual"). Facts only from the GP intro deck (Nov 2026); "n.d." where the deck gives no figure.
// Form source per exhibit (DECK-SYSTEM Stage 3 rule, v2.98):
//   1 fund-by-fund table -> `marks` ruled table: header text in the main colour on one rule (Polaris 2019 s19), a bar with its
//                           number in the cell (Little Boat s8), a dot column for the quartile (Polaris 2019 s19 / InnoVision s11)
//   2 follow-on rounds   -> 100% bars with the share labelled (Little Boat s8)
//   3 exits by route     -> `panels`: column panels under header boxes (TrueNorth/Pola s15, Mindcraft s12) with logos (Neptune s7)
//   4 portfolio quality  -> percentage rings with labels (OnTheNeptune s7 panel 3, Little Boat s8 donut)
const path = require("path");
const ROOT = process.env.DECK_ROOT;
const pptxgen = require("pptxgenjs");
const G = require(path.join(ROOT, "Generators/patterns.js")), P = require(path.join(ROOT, "Generators/patterns_story.js"));
const H = G.HOUSE, { C } = G, L = H.LAYOUT, T = G.txt, LBL = 10;
const A = (f) => path.join(ROOT, "Claude outputs/2026-12-02 Dingxin GP one-pager/assets", f);
const pres = H.newDeck(pptxgen, "Dingxin Capital: track record");
const s = pres.addSlide({ masterName: L.titleOnly });
const runs = (str) => str.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map((t) => t.startsWith("**") ? { text: t.slice(2, -2), options: { bold: true, color: C.navy } } : { text: t, options: {} });
function fitImg(sl, f, pw, ph, x, y, w, h, alt) { const k = Math.min(w / pw, h / ph), iw = pw * k, ih = ph * k; sl.addImage({ path: A(f), x: x + (w - iw) / 2, y: y + (h - ih) / 2, w: iw, h: ih, altText: alt }); }
s.addImage({ path: A("logo.png"), x: 12.93 - 1.25, y: 0.98, w: 1.25, h: 1.25 * 481 / 1190, altText: "Dingxin Capital logo" });
const ND = "n.d.";

// 1 fund-by-fund table: data from the GP's fund sheet (VC funds as of 30 Sep 2026); quartiles as the GP gives them,
//   re-checked against the CVSource benchmark by vintage (published 23 Jun 2026). Each metric: bar + value + quartile chip.
function drawFunds(sl, b) {
  const cols = [["Fund", 1.5], ["Vintage", 0.72], ["Strategy", 2.25], ["Paid-in, RMB m", 0.9], ["Deals", 0.5], ["MOIC", 2.2], ["DPI", 2.2], ["Gross IRR", 0]];
  const fixed = cols.reduce((a, c) => a + c[1], 0); cols[cols.length - 1][1] = b.w - fixed;
  const xs = cols.reduce((a, c, i) => a.concat(a[i] + c[1]), [b.x]);
  cols.forEach(([h, w], k) => T(sl, h + (k >= 5 ? "  (quartile)" : ""), xs[k] + 0.04, b.y, w - 0.06, 0.28, { fontSize: LBL, bold: true, color: C.navy, margin: 0, valign: "bottom", align: [3, 4].includes(k) ? "center" : "left" }));
  sl.addShape("line", { x: b.x, y: b.y + 0.31, w: b.w, h: 0, line: { color: C.text, width: 1.5 } });
  // [name, vintage, strategy, paid-in, deals, [MOIC, q], [DPI, q], [IRR, q]]   q: 1-3, 0 = no benchmark
  const rows = [
    ["VC1 (5 funds)", "Jan 2016", "Early VC: healthcare, TMT, consumer", "88.7", "4", [2.53, 2], [1.16, 2], [0.135, 2]],
    ["VC2", "Mar 2017", "Early VC: healthcare, TMT, consumer", "273.0", "24", [1.99, 2], [0.63, 3], [0.097, 3]],
    ["VC3 (鼎心晖弘)", "Mar 2018", "Early VC: semis + healthcare", "136.5", "11", [3.53, 1], [0.54, 2], [0.225, 1]],
    ["VC4 tech", "Feb 2022", "Semiconductor-led hard tech", "117.5", "12", [1.59, 1], [0, 0], [0.171, 1]],
    ["VC4 healthcare", "Aug 2022", "Healthcare angel", "173.3", "10", [1.24, 2], [0, 0], [0.084, 2]],
    ["VC5 tech", "Dec 2025", "Semiconductor-led hard tech", "232.4", "4", [1.79, 0], [0, 0], [null, 0]]];
  const scale = [4.0, 1.5, 0.25], fmt = [(v) => v.toFixed(2) + "x", (v) => v.toFixed(2) + "x", (v) => (v * 100).toFixed(1) + "%"];
  const y0 = b.y + 0.34, rh = (b.h - 0.34 - 0.26) / rows.length;
  rows.forEach((r, i) => { const y = y0 + i * rh;
    r.slice(0, 5).forEach((v, k) => T(sl, v, xs[k] + 0.04, y, cols[k][1] - 0.08, rh, { fontSize: k === 0 ? LBL : 9, bold: k === 0, color: C.text, margin: 0, valign: "middle", align: [3, 4].includes(k) ? "center" : "left" }));
    r.slice(5).forEach(([v, q], m) => { const k = 5 + m, x = xs[k] + 0.06, w = cols[k][1] - 0.12, chipW = 0.36, barMax = w - chipW - 0.62;
      const chipX = x + w - chipW, bh = Math.min(0.18, rh * 0.5);
      if (v === null) { T(sl, "n.m.", x, y, w - chipW - 0.05, rh, { fontSize: 9, color: C.g5, margin: 0, valign: "middle" }); }
      else { const bw = Math.max(0.03, barMax * Math.min(1, v / scale[m]));
        sl.addShape("rect", { x, y: y + (rh - bh) / 2, w: bw, h: bh, fill: { color: q === 1 ? C.navy : C.g4 }, line: { type: "none" } });
        T(sl, fmt[m](v), x + bw + 0.05, y, 0.6, rh, { fontSize: 9, bold: q === 1, color: q === 1 ? C.navy : C.text, margin: 0, valign: "middle" }); }
      const ch = Math.min(0.22, rh - 0.08), cy = y + (rh - ch) / 2;     // quartile chip (Harvester s7 value chips)
      if (q) { sl.addShape("rect", { x: chipX, y: cy, w: chipW, h: ch, fill: { color: q === 1 ? C.navy : q === 2 ? C.g4 : C.g2 }, line: { type: "none" } });
        T(sl, "Q" + q, chipX, cy, chipW, ch, { fontSize: 9, bold: true, color: q === 3 ? C.text : C.white, onDark: q !== 3, align: "center", valign: "middle", margin: 0 }); }
      else T(sl, "–", chipX, cy, chipW, ch, { fontSize: 9, color: C.g5, align: "center", valign: "middle", margin: 0 }); });
    if (i < rows.length - 1) sl.addShape("line", { x: b.x, y: y + rh, w: b.w, h: 0, line: { color: C.g3, width: 0.75 } }); });
  T(sl, "Q1 = top quartile of funds of the same vintage (CVSource China fund benchmark, data to end-2025). – = no meaningful benchmark: 2022 DPI is zero at every quartile; VC5 is too new. n.m. = VC5 gross IRR (197.5%) not meaningful after one year",
    b.x, b.y + b.h - 0.24, b.w, 0.24, { fontSize: 8, keepSize: true, color: C.g5, margin: 0, valign: "middle" });
}
// 2 follow-on rounds (new on this slide; source: GP fund sheet, 30 Sep 2026): share of a fund's deals that raised again,
//   as 100% bars with the share labelled (Little Boat s8 labelled bars), and who led or joined those rounds
function drawFollowOn(sl, b) {
  const items = [["VC2", 19, 24, "19 of 24 deals raised follow-on rounds"], ["VC4 healthcare", 7, 10, "70% of 10 deals raised follow-on rounds"]];
  const lw = 1.05, bw = b.w - lw - 0.65, rh = 0.46;
  items.forEach(([lab, k, n, txt], i) => { const y = b.y + i * (rh + 0.1);
    T(sl, lab, b.x, y, lw, 0.24, { fontSize: LBL, bold: true, color: C.text, margin: 0, valign: "middle" });
    sl.addShape("rect", { x: b.x + lw, y: y + 0.03, w: bw, h: 0.2, fill: { color: C.g2 }, line: { type: "none" } });
    sl.addShape("rect", { x: b.x + lw, y: y + 0.03, w: bw * k / n, h: 0.2, fill: { color: C.navy }, line: { type: "none" } });
    T(sl, Math.round(100 * k / n) + "%", b.x + lw + bw + 0.06, y, 0.6, 0.26, { fontSize: 12, bold: true, color: C.navy, margin: 0, valign: "middle" });
    T(sl, txt, b.x + lw, y + 0.24, bw + 0.6, 0.2, { fontSize: 9, color: C.g5, margin: 0, valign: "middle" }); });
  const ty = b.y + 2 * (rh + 0.1) + 0.04;
  sl.addShape("rect", { x: b.x, y: ty, w: b.w, h: b.y + b.h - ty, fill: { color: C.g1 }, line: { type: "none" } });
  T(sl, runs("**Followed on by** 礼来亚洲基金, 凯辉基金, 复健资本, 天士力 and other industry investors (VC4 healthcare)"),
    b.x + 0.1, ty + 0.05, b.w - 0.2, b.y + b.h - ty - 0.1, { fontSize: 9, margin: 0, valign: "middle" });
}
// 3 exits by route: route blocks beside rows (E-Cluster s23 rowblocks) and company -> arrow -> buyer/market -> result
//   across aligned columns (OnTheNeptune s12, Old Driver s13 arrows between columns); logos as in Neptune s7
function drawExits(sl, b) {
  const groups = [["IPO", [[["pf_impact.png", 265, 75, "Impact Therapeutics"], { icon: "building-bank", label: "HKEX" }, "Listed May 2026", "Next: Tongee filed"]]],
    ["M&A", [[["pf_polyrey.png", 263, 70, "Polyrey Medical"], ["ex_cbc.png", 105, 84, "CBC Group"], "Full exit, 2021"], [["ex_warm.png", 168, 76, "Warm+"], ["ex_gemdale.png", 138, 43, "Gemdale"], "Full exit, 2018"]]],
    ["Old\nshares", [[["logo.png", 1190, 481, "Dingxin Capital (VC3)"], ["lp_jinduo.png", 1280, 456, "Jinduo Investment"], "VC3 S-deal, 2025"],
      [[["pf_biosis.png", 275, 72, "Biosis Healing"], ["pf_zhixin.png", 214, 114, "Zhixin"]], { icon: "users", label: "Buyers" }, "Part-sales, >5x and ~8x"]]]];
  const n = groups.reduce((a, g) => a + g[1].length, 0), gap = 0.06, rh = (b.h - gap * (groups.length - 1)) / n;
  const gw = 0.66, cw = 1.2, aw = 0.2, x1 = b.x + gw + 0.08, xa = x1 + cw + 0.05, x2 = xa + aw + 0.05, x3 = x2 + cw + 0.1, rw = b.x + b.w - x3;
  const logo = (it, x, y, w, h) => fitImg(sl, it[0], it[1], it[2], x, y, w, h, it[3]);
  const box = (item, x, y) => {     if (Array.isArray(item) && Array.isArray(item[0])) item.forEach((it, k) => logo(it, x + 0.04 + k * (cw - 0.08) / item.length, y + 0.05, (cw - 0.08) / item.length - 0.04, rh - 0.1));
    else if (Array.isArray(item)) logo(item, x + 0.05, y + 0.05, cw - 0.1, rh - 0.1);
    else if (item && item.icon) { const isz = Math.min(0.26, rh - 0.12); G.icon(sl, item.icon, x + cw / 2 - 0.36, y + (rh - isz) / 2, isz, { color: C.navy });
      T(sl, item.label, x + cw / 2 - 0.05, y + 0.03, cw / 2, rh - 0.06, { fontSize: 10, bold: true, color: C.navy, margin: 0, valign: "middle" }); }
    else T(sl, item, x, y + 0.03, cw, rh - 0.06, { fontSize: 10, bold: true, color: C.text, align: "center", valign: "middle", margin: 0 }); };
  let y = b.y;
  groups.forEach(([g, rows]) => { const gh = rows.length * rh;
    sl.addShape("rect", { x: b.x, y, w: gw, h: gh - 0.03, fill: { color: C.navy }, line: { type: "none" } });
    T(sl, g, b.x, y, gw, gh - 0.03, { fontSize: 10, bold: true, color: C.white, onDark: true, align: "center", valign: "middle", margin: 0 });
    rows.forEach(([from, to, res, sub], k) => { const ry = y + k * rh;
      box(from, x1, ry);
      sl.addShape("rightArrow", { x: xa, y: ry + rh / 2 - 0.08, w: aw, h: 0.16, fill: { color: C.g4 }, line: { type: "none" } });
      box(to, x2, ry);
      T(sl, sub ? [{ text: res, options: { bold: true, color: C.navy, breakLine: true } }, { text: sub, options: { fontSize: 9, color: C.g5 } }] : res, x3, ry, rw, rh, { fontSize: 10, bold: true, color: C.navy, margin: 0, valign: "middle" }); });
    y += gh + gap; });
}
// 4 portfolio quality: rings drawn as block arcs
function drawQuality(sl, b) {
  const items = [[75, "75%+", "hold one or more national sci-tech credentials", true], [64, "64%", "specialised SMEs (专精特新)"], [27, "27%", "national \"little giants\""],
    [24, "24%", "national key R&D plan or major project"], [18, "18%", "university or institute tech transfer"]];
  const rh = b.h / items.length, d = Math.min(rh - 0.08, 0.36);
  items.forEach(([v, lab, text, hi], i) => { const y = b.y + i * rh + (rh - d) / 2;
    sl.addShape("blockArc", { x: b.x, y, w: d, h: d, angleRange: [0, 359.9], arcThicknessRatio: 0.28, fill: { color: C.g2 }, line: { type: "none" } });
    sl.addShape("blockArc", { x: b.x, y, w: d, h: d, angleRange: [270, (270 + v * 3.6) % 360], arcThicknessRatio: 0.28, fill: { color: hi ? C.navy : C.g4 }, line: { type: "none" } });
    T(sl, [{ text: lab + " ", options: { bold: true, color: hi ? C.navy : C.text } }, { text }], b.x + d + 0.1, b.y + i * rh, b.w - d - 0.1, rh, { fontSize: 9, margin: 0, valign: "middle" }); });
}

const YA = 1.72, HA = 2.62, YB = YA + HA + 0.1, HB = 6.6 - YB;
P.composeSlide(pres, s, { regions: { panels: [{ x: 0.4, y: YA, w: 12.53, h: HA }, { x: 0.4, y: YB, w: 3.9, h: HB }, { x: 4.45, y: YB, w: 5.1, h: HB }, { x: 9.7, y: YB, w: 3.23, h: HB }] },
  panels: [
    { icon: "chart-bar", headline: "Six VC funds: VC3 and VC4 tech are top-quartile on MOIC and IRR, and VC1 has returned 1.16x in cash", draw: drawFunds },
    { icon: "trending-up", headline: "Portfolio companies keep raising: 70–79% won follow-on rounds", draw: drawFollowOn },
    { icon: "coins", headline: "Exits come from IPO, M&A and old-share sales, not IPO alone", draw: drawExits },
    { icon: "certificate", headline: "75%+ of health and hard-tech holdings carry national credentials", draw: drawQuality }] });
T(s, "Source: Dingxin Capital VC fund data as of 30 Sep 2026 (GP, unaudited); CVSource China fund benchmark, published 23 Jun 2026; Dingxin Capital introduction (Nov 2026), pp. 5, 13–15. Portfolio shares are of invested healthcare and hard-tech companies. Past results do not guarantee future returns",
  0.4, 6.64, 12.53, 0.32, { fontSize: 8, keepSize: true, color: C.g5, margin: 0, valign: "middle" });
const out = process.argv[2];
(async () => { await pres.writeFile({ fileName: out }); console.log("written", out); })();
