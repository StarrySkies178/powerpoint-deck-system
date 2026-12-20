// One-page GP introduction: Dingxin Capital (鼎心资本), English, for KVPE. Built with the folder's generators (house default).
// Facts from the GP's own introduction deck (Nov 2026). Pictures are the GP deck's embedded images at their original pixels.
const path = require("path");
const ROOT = process.env.DECK_ROOT;
const pptxgen = require("pptxgenjs");
const G = require(path.join(ROOT, "Generators/patterns.js")), P = require(path.join(ROOT, "Generators/patterns_story.js"));
const H = G.HOUSE, { C } = G, L = H.LAYOUT;
const A = (f) => path.join(ROOT, "Claude outputs/2026-12-02 Dingxin GP one-pager/assets", f);
const pres = H.newDeck(pptxgen, "Dingxin Capital: GP introduction");
const s = pres.addSlide({ masterName: L.titleOnly });
G.frame(pres, s, { title: "Dingxin Capital is a specialist early-stage GP with two top-quartile funds, industry-bred partners and a growing exit record",
  source: "Source: Dingxin Capital introduction (Nov 2026); Dingxin VC fund data as of 30 Sep 2026 (GP, unaudited) and CVSource China fund benchmark (Jun 2026); AMAC manager data 2025Q2 as charted by the GP. Past results do not guarantee future returns" });

// the GP's logo top right, in the space the title box leaves free (title ends at 11.43 in); original pixels 1190 x 481
s.addImage({ path: A("logo.png"), x: 12.93 - 1.45, y: 0.42, w: 1.45, h: 1.45 * 481 / 1190, altText: "Dingxin Capital logo" });
const T = G.txt, LBL = 10;   // panel text at the house label size (11) or 10 where the panel is dense
const runs = (str, o = {}) => str.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map((t) => t.startsWith("**") ? { text: t.slice(2, -2), options: { bold: true, color: C.navy } } : { text: t, options: {} });

// ---- panel 1: platform facts + managers by AUM band
function drawPlatform(sl, b) {
  const kw = b.w * 0.43, rh = b.h / 4, vw = 0.78;
  [["2014", "Founded in Shenzhen"], ["10bn+", "RMB cumulative AUM (AMAC)"], ["30+", "Funds led or co-managed"], [">30%", "LP re-up rate"]].forEach(([v, l], i) => {
    const y = b.y + i * rh;
    T(sl, v, b.x, y, vw, rh, { fontSize: 16, bold: true, color: C.navy, valign: "middle", margin: 0 });
    T(sl, l, b.x + vw, y, kw - vw - 0.05, rh, { fontSize: LBL, color: C.text, valign: "middle", margin: 0 });
    if (i < 3) sl.addShape("line", { x: b.x, y: y + rh, w: kw - 0.05, h: 0, line: { color: C.g3, width: 0.5 } }); });
  // AUM pyramid: one step per AUM band (RMB), widest at the base; Dingxin's band (the apex) in the highlight colour
  const bx = b.x + kw + 0.12, bw = b.w - kw - 0.12, pw = bw * 0.5, nh = 0.36, gap = 0.04;
  const tiers = [["≥RMB 10bn", 361, "1.8%", 0.3, true], ["1–10bn", 2669, "13.5%", 0.54], ["0.1–1bn", 6957, "35.2%", 0.77], ["<0.1bn", 9769, "49.4%", 1]];
  const th = (b.h - nh - gap * 3) / 4, lx = bx + pw + 0.1;
  tiers.forEach(([l, v, sh, k, hi], i) => { const y = b.y + i * (th + gap), w = pw * k, x = bx + (pw - w) / 2;
    sl.addShape("rect", { x, y, w, h: th, fill: { color: hi ? C.chartHi : C.g3 }, line: { type: "none" } });
    T(sl, v.toLocaleString("en-US"), x, y, w, th, { fontSize: LBL, bold: true, color: hi ? C.white : C.text, onDark: !!hi, align: "center", valign: "middle", margin: 0 });
    T(sl, [{ text: l + " ", options: { bold: !!hi, color: hi ? C.navy : C.text } }, { text: (hi ? "" : "") + sh, options: { bold: !!hi, color: hi ? C.navy : C.g5 } }], lx, y, b.x + b.w - lx, th, { fontSize: LBL, valign: "middle", margin: 0 }); });
  T(sl, [{ text: "Dingxin's tier: ", options: { bold: true, color: C.navy } }, { text: "361 of 19,756 firms" }], bx, b.y + b.h - nh, bw, nh, { fontSize: LBL, valign: "middle", margin: 0 });
}
// ---- panel 2: partners with photos; each line opens with the partner's edge, then the proof (GP deck pages 6-8, 22)
function drawTeam(sl, b) {
  const ppl = [["hu_hui.png", 262, 268, "Hu Hui 胡慧", "Founding & Managing Partner", "**Platform builder**: founded Dingxin in 2014 and ran 4 early-stage funds end to end; ex-CDH and CICC; CVInfo Top-50 investor"],
    ["deng_ning.png", 262, 262, "Deng Ning 邓宁", "Healthcare Partner", "**Medtech insider**: 12 yrs at Weigao, Edan and Weiguang; leads healthcare since 2016, incl. Tongee (Pre-A lead, >10x)"],
    ["pan_tao.png", 262, 262, "Pan Tao 潘涛", "Hard-tech Partner", "**Chip insider**: 10 yrs at ZTE, MSc microelectronics; has led the hard-tech team since 2020; best early-stage semis VC 2022–23"]];
  const rh = b.h / 3, ph = Math.min(rh - 0.12, 0.56);
  ppl.forEach(([f, pw, phx, name, role, bio], i) => { const y = b.y + i * rh, w = ph * pw / phx;
    sl.addImage({ path: A(f), x: b.x, y: y + (rh - ph) / 2, w, h: ph, altText: name });
    const tx = b.x + w + 0.12, tw = b.w - w - 0.12;
    T(sl, [{ text: name + "  ", options: { bold: true, color: C.navy } }, { text: role, options: { bold: true } }], tx, y + 0.02, tw, 0.2, { fontSize: 11, margin: 0, valign: "middle" });
    T(sl, runs(bio), tx, y + 0.22, tw, rh - 0.24, { fontSize: LBL, margin: 0, valign: "top" }); });
}
// ---- panel 3: fund results (ruled table, PE row with the 5 listed companies' logos) + step-ups of 4 flagship deals (logo + bar)
function drawRecord(sl, b) {
  const tw = b.w * 0.45, c0 = 0.62;
  T(sl, "Fund", b.x, b.y, c0, 0.24, { fontSize: LBL, bold: true, color: C.navy, margin: 0, valign: "bottom" });
  T(sl, "Result", b.x + c0, b.y, tw - c0, 0.24, { fontSize: LBL, bold: true, color: C.navy, margin: 0, valign: "bottom" });
  sl.addShape("line", { x: b.x, y: b.y + 0.27, w: tw, h: 0, line: { color: C.text, width: 1.5 } });
  const rows = [["PE\n2015–16", "5 TMT deals, **all listed** by end-2018", false, 1.45],
    ["VC3\n2018", "**3.53x MOIC, 22.5% IRR**; top quartile", true, 0.95],
    ["VC4\n2022", "Tech fund **top quartile**; healthcare 1.24x", false, 0.95]];
  const wsum = rows.reduce((t, r) => t + r[3], 0), avail = b.h - 0.3;
  let y = b.y + 0.3;
  rows.forEach(([v, t, hi, k], i) => { const rh = avail * k / wsum;
    if (hi) sl.addShape("rect", { x: b.x - 0.02, y: y + 0.03, w: tw + 0.04, h: rh - 0.06, fill: { type: "none" }, line: { color: C.navy, width: 1.25 } });
    T(sl, v, b.x + 0.04, y, c0 - 0.06, rh, { fontSize: LBL, bold: true, margin: 0, valign: "middle" });
    if (i === 0) {
      T(sl, runs(t), b.x + c0, y + 0.03, tw - c0, 0.22, { fontSize: LBL, margin: 0, valign: "middle" });
      const logos = [["pf_focus.png", 222, 87, "Focus Media"], ["pf_360.png", 254, 77, "360"], ["pf_giant.png", 138, 135, "Giant Network"], ["pf_ccoop.png", 264, 79, "CCOOP"], ["pf_idreamsky.png", 268, 67, "iDreamSky"]];
      const lw = (tw - c0) / logos.length, ly = y + 0.27, lh = rh - 0.32;
      logos.forEach(([f, w0, h0, alt], j) => fitImg(sl, f, w0, h0, b.x + c0 + j * lw + 0.02, ly, lw - 0.06, lh, alt));
    } else T(sl, runs(t), b.x + c0, y, tw - c0 - 0.06, rh, { fontSize: LBL, margin: 0, valign: "middle" });
    if (i < rows.length - 1) sl.addShape("line", { x: b.x, y: y + rh, w: tw, h: 0, line: { color: C.g3, width: 0.75 } });
    y += rh; });
  // flagship deals as a `marks` table in the references' ruled form (Polaris 2019 s19 header and rules; OnTheNeptune s7
  // logos in cells; Harvester s7 values in grey chips): logo | entry | value since entry (chip) | where it stands
  const bx = b.x + tw + 0.2, bw = b.w - tw - 0.2;
  const cols = [0.25, 0.18, 0.18, 0.39].map((k) => k * bw), cx = cols.reduce((a, w, i) => a.concat(a[i] + w), [bx]);
  ["Flagship deal", "Entry", "Value", "Since then"].map((h, k) => k === 0 ? "Deal" : h).forEach((h, k) => T(sl, h, cx[k] + (k ? 0.04 : 0), b.y, cols[k] - 0.04, 0.24, { fontSize: LBL, bold: true, color: C.navy, margin: 0, valign: "bottom", align: k === 2 ? "center" : "left" }));
  sl.addShape("line", { x: bx, y: b.y + 0.27, w: bw, h: 0, line: { color: C.text, width: 1.5 } });
  const deals = [["pf_biosis.png", 275, 72, "Biosis Healing 博辉瑞进", ">10x", "Angel\n2016", "Part-exit >5x", true],
    ["pf_tongee.png", 243, 74, "Tongee 糖吉医疗", ">10x", "Pre-A\n2018", "HK IPO filed", false],
    ["pf_zhixin.png", 214, 114, "Zhixin 智芯", ">10x", "Pre-A\n2021", "Part-exit ~8x", true],
    ["pf_minsemi.png", 245, 83, "Minsemi 敏芯", "2x", "Series B\n2020", "Within 3 months", false]];
  const y0 = b.y + 0.3, rh = (b.h - 0.3) / deals.length;
  deals.forEach(([f, w0, h0, alt, mult, entry, since, realised], i) => { const y = y0 + i * rh;
    fitImg(sl, f, w0, h0, cx[0], y + 0.07, cols[0] - 0.08, rh - 0.14, alt);
    T(sl, entry, cx[1] + 0.04, y, cols[1] - 0.04, rh, { fontSize: 9, color: C.text, margin: 0, valign: "middle" });
    const cw = Math.min(cols[2] - 0.12, 0.55), ch = 0.26;
    sl.addShape("rect", { x: cx[2] + (cols[2] - cw) / 2, y: y + (rh - ch) / 2, w: cw, h: ch, fill: { color: mult === "2x" ? C.g3 : C.g5 }, line: { type: "none" } });
    T(sl, mult, cx[2] + (cols[2] - cw) / 2, y + (rh - ch) / 2, cw, ch, { fontSize: 11, bold: true, color: C.white, onDark: true, align: "center", valign: "middle", margin: 0 });
    T(sl, realised ? [{ text: "✓ ", options: { bold: true, color: C.navy } }, { text: since, options: { bold: true, color: C.navy } }] : since, cx[3] + 0.06, y, cols[3] - 0.06, rh, { fontSize: 9, color: C.text, margin: 0, valign: "middle" });
    if (i < deals.length - 1) sl.addShape("line", { x: bx, y: y + rh, w: bw, h: 0, line: { color: C.g3, width: 0.75 } }); });
}
// ---- panel 4: awards (pictures) + selected LPs (logos), both from the GP deck
function fitImg(sl, f, pw, ph, x, y, w, h, alt) {          // whole picture inside the cell, centred, aspect kept
  const k = Math.min(w / pw, h / ph), iw = pw * k, ih = ph * k;
  sl.addImage({ path: A(f), x: x + (w - iw) / 2, y: y + (h - ih) / 2, w: iw, h: ih, altText: alt });
}
function drawAwards(sl, b) {
  const ih = 0.54, pw = ih * 240 / 455, g = 0.04;
  ["tz2021", "tz2022", "tz2023", "tz2024", "tz2025"].forEach((f, i) => sl.addImage({ path: A(f + ".png"), x: b.x + i * (pw + g), y: b.y, w: pw, h: ih, altText: "CVInfo Top 50 20" + f.slice(4) }));
  const cx = b.x + 5 * (pw + g) + 0.06, chh = (ih - 0.04) / 2, cww = chh * 1280 / 912;
  ["cert2025", "cert2026"].forEach((f, i) => sl.addImage({ path: A(f + ".png"), x: cx, y: b.y + i * (chh + 0.04), w: cww, h: chh, altText: "LP投顾 certificate " + f.slice(4) }));
  const tx = cx + cww + 0.1;
  T(sl, runs("**CVInfo VC Top 50**, 2021–25; VC3 top-quartile"), tx, b.y, b.x + b.w - tx, ih, { fontSize: LBL, margin: 0, valign: "middle" });
  const ly = b.y + ih + 0.1;
  sl.addShape("line", { x: b.x, y: ly, w: b.w, h: 0, line: { color: C.g3, width: 0.75 } });
  const cols = [["State capital", [["lp_nj_innov.png", 321, 188, "Nanjing Innovation Capital Group"], ["lp_gulou.png", 398, 66, "Gulou District Government, Nanjing"]]],
    ["FoFs", [["lp_yuanhe.png", 300, 90, "Yuanhe Chenkun"], ["lp_jinduo.png", 1280, 456, "Jinduo Investment"]]],
    ["Insurer", [["lp_sinatay.png", 184, 42, "Sinatay Insurance"]]],
    ["Listed", [["lp_gemdale.png", 500, 229, "Gemdale"], ["lp_grandland.png", 248, 257, "Grandland Group"]]]];
  const cg = 0.06, cw = (b.w - cg * 3) / 4, hy = ly + 0.06, lh = 0.22, gy = hy + lh + 0.03, gh = b.y + b.h - gy, cell = gh / 2;
  cols.forEach(([head, logos], j) => { const x = b.x + j * (cw + cg);
    if (j === 0) T(sl, "Selected LPs (as shown by the GP)", b.x, hy, b.w, lh, { fontSize: 9, bold: true, color: C.navy, margin: 0, valign: "middle" });
    const y0 = logos.length === 1 ? gy + cell / 2 : gy;
    logos.forEach(([f, w0, h0, alt], i) => fitImg(sl, f, w0, h0, x + 0.01, y0 + i * cell + 0.03, cw - 0.02, cell - 0.06, alt)); });
}

const X = 0.4, LW = 9.3, IX = 9.85, IW = 12.93 - 9.85, YA = 1.65, HA = 2.45, YB = 4.25, HB = 6.86 - 4.25;
P.composeSlide(pres, s, { regions: { panels: [
    { x: X, y: YA, w: 4.45, h: HA }, { x: 5.0, y: YA, w: X + LW - 5.0, h: HA },
    { x: X, y: YB, w: 5.7, h: HB }, { x: 6.25, y: YB, w: X + LW - 6.25, h: HB }],
    insight: { x: IX, y: YA, w: IW, h: 6.86 - YA } }, insightsLabel: "Why Dingxin stands out",
  panels: [
    { icon: "building-bank", headline: "12 years, RMB 10bn+ managed: top 2% of China's managers on the GP's AMAC chart", draw: drawPlatform },
    { icon: "users", headline: "A finance-bred founder and two partners from the industries they back", draw: drawTeam },
    { icon: "chart-bar", headline: "5 of 5 PE deals listed; VC3 and VC4 tech top-quartile on MOIC and IRR", draw: drawRecord },
    { icon: "award", headline: "Top 50 every year since 2021, backed by guidance funds, insurers and FoFs", draw: drawAwards }],
  insights: ["**Early on each theme**: healthcare from 2016, semiconductors from 2020, AI infrastructure from 2023",
    "**Leads, not follows**: Pre-A lead in semiconductors, angel lead in healthcare, by partners with 12 years in medtech and 10 at ZTE",
    "**Gains are turning into cash**: part-exits at 5–8x; a portfolio company listed in Hong Kong in May 2026 and another has filed",
    "**Skin in the game**: the firm and team have ~RMB 60m of their own money in VC1–4; LP re-up rate over 30%"],
  soWhat: "A specialist early-stage GP: two top-quartile funds, with gains already partly in cash" });

const out = process.argv[2];
(async () => { await pres.writeFile({ fileName: out }); await H.finalize(out); console.log("written", out); })();
