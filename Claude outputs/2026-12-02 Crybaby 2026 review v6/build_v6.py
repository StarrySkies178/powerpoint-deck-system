# Crybaby 2026 review v6: a visual rebuild of v5 (same facts), in the user's Crybaby template look:
# yellow ground, brown and pink, big pictures in white frames, no empty white blocks. Font 方正兰亭大黑简体.
import json, sys, os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from PIL import Image

LANG = sys.argv[1]; OUTF = sys.argv[2]
ASSET = sys.argv[3] if len(sys.argv) > 3 else '/mnt/user-data/outputs/cb_assets'
X = json.load(open(f'text_{LANG}.json')); ZH = LANG == 'zh'
F = '方正兰亭大黑简体'
I = Inches
def rgb(h): return RGBColor.from_string(h)
YEL, YEL2, BROWN, DARK, PINK, PINKL, CREAM, WHITE = 'FFCE74', 'FFE3A3', 'B17247', '6E3F22', 'D6557A', 'F9C9D4', 'FFF6E3', 'FFFFFF'
A = lambda f: os.path.join(ASSET, f + '.png')

prs = Presentation(); prs.slide_width, prs.slide_height = I(13.333), I(7.5)
NS = '{http://schemas.openxmlformats.org/drawingml/2006/main}'


def runs_of(s, hi=PINK):
    out = []
    for i, part in enumerate(str(s).split('**')):
        if part: out.append((part, {'color': hi} if i % 2 else {}))
    return out


def tb(sl, x, y, w, h, paras, size, color=DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=0, rot=0, line=None):
    """paras: str | list of paragraphs; a paragraph is str or list of (text, opts)."""
    t = sl.shapes.add_textbox(I(x), I(y), I(w), I(h)); t.rotation = rot
    tf = t.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = I(0.03); tf.margin_top = tf.margin_bottom = I(0.01)
    if isinstance(paras, str): paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        if spacing: para.space_after = Pt(spacing)
        if line: para.line_spacing = line
        if isinstance(p, str): p = runs_of(p)
        for txt, o in p:
            r = para.add_run(); r.text = txt; f = r.font
            f.size = Pt(o.get('size', size)); f.color.rgb = rgb(o.get('color', color)); f.name = F; f.bold = False
            rp = r._r.get_or_add_rPr()
            for tag in ('ea', 'cs'):
                rp.append(rp.makeelement(NS + tag, {'typeface': F}))
    return t


def box(sl, x, y, w, h, fill=None, line=None, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, dash=False, rot=0):
    s = sl.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: s.adjustments[0] = min(0.5, radius / max(0.01, min(w, h)))
    if fill: s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    else: s.fill.background()
    if line: s.line.color.rgb = rgb(line); s.line.width = Pt(lw)
    else: s.line.fill.background()
    if dash: s.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    s.shadow.inherit = False; s.rotation = rot
    return s


def dims(f):
    return Image.open(A(f)).size


def photo(sl, f, x, y, w, h, rot=0, border=5, align='c'):
    """picture fitted inside (x,y,w,h), white frame; returns placed rect"""
    pw, ph = dims(f); k = min(w / pw, h / ph); iw, ih = pw * k, ph * k
    X0 = x + (w - iw) / 2 if align == 'c' else x; Y0 = y + (h - ih) / 2
    p = sl.shapes.add_picture(A(f), I(X0), I(Y0), I(iw), I(ih))
    if border: p.line.color.rgb = rgb(WHITE); p.line.width = Pt(border)
    p.rotation = rot
    return X0, Y0, iw, ih


def chip(sl, cx, cy, label, r=0.24, fill=PINK, col=WHITE, size=14):
    c = box(sl, cx - r, cy - r, 2 * r, 2 * r, fill=fill, line=WHITE, lw=2, shape=MSO_SHAPE.OVAL)
    tb(sl, cx - r - 0.1, cy - r, 2 * r + 0.2, 2 * r, label, size, color=col, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def sticker(sl, x, y, w, h, text, rot=-8, fill=PINK, size=12):
    box(sl, x, y, w, h, fill=fill, line=WHITE, lw=2, radius=h / 2, rot=rot)
    tb(sl, x, y, w, h, text, size, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, rot=rot)


def slide(title=None, crumb=None, bg=YEL, icon=True):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(bg)
    if icon:
        w, h = dims('img_icon'); s.shapes.add_picture(A('img_icon'), I(0.32), I(0.22), I(0.95), I(0.95 * h / w))
    if crumb is not None:
        items = X['crumb']; rr = []
        for i, it in enumerate(items):
            if i: rr.append(('  ·  ', {'color': BROWN}))
            rr.append((it, {'color': PINK if i == crumb else BROWN}))
        tb(s, 6.0, 0.12, 6.98, 0.3, [rr], 10, align=PP_ALIGN.RIGHT)
    if title:
        tb(s, 1.42, 0.36, 11.55, 0.92, title, 21, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
        ln = s.shapes.add_connector(1, I(1.42), I(1.3), I(12.98), I(1.3)); ln.line.color.rgb = rgb(BROWN); ln.line.width = Pt(1.25)
    return s


def band(s, y, h, parts, fill=DARK):
    """full-width brown band with a few statements; parts: list of paragraph-runs"""
    box(s, 0, y, 13.333, h, fill=fill, shape=MSO_SHAPE.RECTANGLE)
    n = len(parts); w = (13.333 - 0.7) / n
    for i, p in enumerate(parts):
        tb(s, 0.35 + i * w + 0.1, y, w - 0.2, h, [p], 13, color=CREAM, anchor=MSO_ANCHOR.MIDDLE)
        if i: s.shapes.add_connector(1, I(0.35 + i * w), I(y + 0.18), I(0.35 + i * w), I(y + h - 0.18)).line.color.rgb = rgb(BROWN)


V = {
 'en': dict(cover_sub='Annual review: products, design, marketing and the IP exhibition tour', cover_note='Review v6',
   exec_title='2026 at a glance', exec_band=[[('¥39.47m ', {'color': YEL, 'size': 20}), ('exhibition revenue', {})], [('¥17.87m ', {'color': YEL, 'size': 20}), ('invested, 2 stops', {})], [('¥12.83m ', {'color': PINK, 'size': 20}), ('project profit', {})]],
   below='Below plan', pvc='PVC', plush='Plush', deriv='Derivatives', large='large plush', soft='soft-face',
   p_band=[[('2 ', {'color': YEL, 'size': 22}), ('PVC series themes', {})], [('3 ', {'color': YEL, 'size': 22}), ('vinyl plush blind-box sets', {})], [('1 ', {'color': YEL, 'size': 22}), ('soft-face blind-box set', {})], [('Care Bears: ', {'color': PINK}), ('sold below even regular series', {})]],
   before='Classic base body', after='2026 new series', nexts='Next',
   ex_lbl=['Revenue (incl. tax)', 'Investment', 'Project profit'], ex_unit='¥m', ex_vals=['39.47', '17.87', '12.83'],
   ex_bars='Shanghai vs Beijing, ¥m', ex_rows=['Revenue (incl. tax)', 'Investment', 'Project profit'], sh='Shanghai', bj='Beijing',
   ex_band=[[('Beijing saved ', {}), ('¥2.66m+ ', {'color': YEL, 'size': 18}), ('in total cost vs Shanghai', {})], [('Cost covers ', {}), ('build, materials, operations, inflatables, venue, promotion', {'color': YEL})]],
   hl_heads=['2027 design reserve', 'Crybaby costumes, first time', 'Team in place'], now='Now', nxt='Next',
   road_lbl='Next for the costumes', gap_band=[[('Response set: ', {'color': YEL}), ('costumes with the artist; screen big collabs harder', {})], [('Still open: ', {'color': PINK}), ('carousel design, new lines, licensing, 2027 brand licensing', {})]],
   resp='→ '),
 'zh': dict(cover_sub='2026年度复盘：产品、设计、营销与IP特展巡展', cover_note='复盘 v6',
   exec_title='2026一页看懂', exec_band=[[('3,946.9万 ', {'color': YEL, 'size': 20}), ('特展销售收入', {})], [('1,786.7万 ', {'color': YEL, 'size': 20}), ('两站成本投入', {})], [('1,282.7万 ', {'color': PINK, 'size': 20}), ('项目利润', {})]],
   below='不及预期', pvc='PVC', plush='毛绒', deriv='衍生品', large='大号', soft='软脸',
   p_band=[[('2 ', {'color': YEL, 'size': 22}), ('个PVC系列盲盒主题', {})], [('3 ', {'color': YEL, 'size': 22}), ('套搪胶毛绒盲盒', {})], [('1 ', {'color': YEL, 'size': 22}), ('套软脸盲盒', {})], [('Care Bears：', {'color': PINK}), ('销售甚至低于常规款', {})]],
   before='经典基本体', after='2026新系列', nexts='下一步',
   ex_lbl=['销售收入（含税）', '成本投入', '项目利润'], ex_unit='万', ex_vals=['3,946.9', '1,786.7', '1,282.7'],
   ex_bars='上海 vs 北京，单位：万元', ex_rows=['销售收入（含税）', '成本投入', '项目利润'], sh='上海', bj='北京',
   ex_band=[[('北京站对比上海整体', {}), ('节约成本266万+', {'color': YEL, 'size': 18})], [('成本含：', {}), ('搭建、物料、运营、气模、场地、宣发', {'color': YEL})]],
   hl_heads=['2027设计储备', 'Crybaby偶装首次落地', '团队搭建完成'], now='现在', nxt='下一步',
   road_lbl='偶装下一步', gap_band=[[('已有方向：', {'color': YEL}), ('与艺术家调整偶装；谨慎筛选大版权联名', {})], [('仍待解决：', {'color': PINK}), ('旋转木马设计、新品线、授权管理、2027品牌授权', {})]],
   resp='→ '),
}[LANG]

# ============ 0. cover ============
s = slide(icon=False)
w, h = dims('img_icon'); s.shapes.add_picture(A('img_icon'), I(0.7), I(0.75), I(1.5), I(1.5 * h / w))
tb(s, 0.7, 2.45, 6.2, 1.2, 'CRYBABY', 66, color=DARK)
tb(s, 0.7, 3.55, 6.2, 1.2, '2026', 66, color=PINK)
tb(s, 0.7, 4.85, 5.8, 0.9, V['cover_sub'], 18, color=BROWN)
box(s, 0.7, 6.25, 1.6, 0.42, fill=DARK, radius=0.21); tb(s, 0.7, 6.25, 1.6, 0.42, V['cover_note'], 12, color=CREAM, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
box(s, 7.2, 0, 6.133, 7.5, fill=YEL2, shape=MSO_SHAPE.RECTANGLE)
for f, x, y, w, h, r in [('img7_teddy_photo', 7.45, 0.55, 2.6, 3.4, -5), ('img7_bunny_photo', 10.3, 0.35, 2.6, 3.4, 4),
                         ('img_aug_plush', 7.4, 4.15, 3.2, 1.6, 3), ('img_may_plush', 10.65, 3.9, 2.2, 2.3, -4),
                         ('img8_carebear', 9.05, 5.2, 1.55, 2.05, -3), ('img_oct_plushA', 10.85, 5.75, 2.2, 1.5, 5)]:
    photo(s, f, x, y, w, h, rot=r, border=7)

# ============ 1. exec summary (dark) ============
s = slide(title=None, crumb=None, bg=DARK, icon=True)
tb(s, 1.42, 0.36, 11.55, 0.92, X['s1']['title'], 20, color=CREAM, anchor=MSO_ANCHOR.MIDDLE)
thumbs = ['img_may_plush', 'img2_carousel', 'img3_sg', 'img3_beijing', 'img7_teddy_photo', 'img8_carebear']
cw, rh, y0 = 6.15, 1.55, 1.5
for i, it in enumerate(X['s1']['items']):
    c, r = i // 3, i % 3; x = 0.45 + c * (cw + 0.3); y = y0 + r * rh
    box(s, x, y, cw, rh - 0.15, fill='7E4B2B', radius=0.12)
    photo(s, thumbs[i], x + 0.15, y + 0.12, 1.35, rh - 0.39, border=3)
    chip(s, x + 0.15, y + 0.12, chr(65 + i), r=0.22, fill=PINK if i == 5 else YEL, col=WHITE if i == 5 else DARK, size=13)
    tb(s, x + 1.65, y + 0.1, cw - 1.8, 0.62, it['conclusion'], 13.5, color=YEL, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 1.65, y + 0.72, cw - 1.8, rh - 0.92, it['points'][0], 10.5, color=CREAM)
band(s, 6.2, 1.3, V['exec_band'], fill='5A3219')

# ============ 2. products ============
x2 = X['s2']; s = slide(x2['title'], 0)
cols = [(0.35, 2.35), (2.83, 3.55), (6.51, 3.3), (9.94, 3.04)]
CB = 2.12; CT = 6.1  # column body top/bottom
for i, ((cx, cwid), (m, d, name)) in enumerate(zip(cols, x2['months'])):
    num = {'FEB': '02', 'MAY': '05', 'AUG': '08', 'OCT': '10', '2月': '02', '5月': '05', '8月': '08', '10月': '10'}[m]
    tb(s, cx, 1.36, 1.05, 0.72, num, 38, color=PINK, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, cx + 1.0, 1.4, cwid - 1.0, 0.68, [[(d, {'color': PINK, 'size': 12})], [(name, {'size': 12.5})]], 12, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    box(s, cx, CB, cwid, CT - CB, fill=CREAM, radius=0.14)
def tag(s, x, y, t, fill=BROWN):
    w = 0.22 + 0.11 * len(t) if not ZH else 0.3 + 0.2 * len(t)
    box(s, x, y, w, 0.28, fill=fill, radius=0.14); tb(s, x, y, w, 0.28, t, 9.5, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
def cell(s, files, x, y, w, h, label, weights=None):
    n = len(files); ww = [w * k for k in (weights or [1 / n] * n)]; xx = x
    for f, wk in zip(files, ww):
        photo(s, f, xx + 0.05, y + 0.05, wk - 0.1, h - 0.1, border=3); xx += wk
    tag(s, x + 0.02, y + 0.02, label)
# Feb: soft-face plush only
cx, cwid = cols[0]; cell(s, ['img_feb_plush'], cx + 0.1, CB + 0.15, cwid - 0.2, 3.3, V['plush'])
tb(s, cx, CB + 3.5, cwid, 0.4, V['soft'], 12, color=BROWN, align=PP_ALIGN.CENTER)
# May
cx, cwid = cols[1]; hh = (CT - CB - 0.3) / 3
cell(s, ['img_may_pvc'], cx + 0.1, CB + 0.1, cwid - 0.2, hh, V['pvc'])
cell(s, ['img_may_plush', 'img_may_large'], cx + 0.1, CB + 0.15 + hh, cwid - 0.2, hh, V['plush'], [0.45, 0.55])
cell(s, ['img_may_deriv'], cx + 0.1, CB + 0.2 + 2 * hh, cwid - 0.2, hh, V['deriv'])
# Aug (Care Bears): plush + derivatives, bigger
cx, cwid = cols[2]; h2 = (CT - CB - 0.25) / 2
cell(s, ['img_aug_plush'], cx + 0.1, CB + 0.1, cwid - 0.2, h2, V['plush'])
cell(s, ['img_aug_deriv'], cx + 0.1, CB + 0.15 + h2, cwid - 0.2, h2, V['deriv'])
box(s, cx - 0.04, CB - 0.04, cwid + 0.08, CT - CB + 0.08, line=PINK, lw=2.5, radius=0.16, dash=True)
sticker(s, cx + cwid - 1.45, CT - 0.3, 1.6, 0.44, V['below'], rot=-7)
# Oct
cx, cwid = cols[3]
cell(s, ['img_oct_pvc'], cx + 0.1, CB + 0.1, cwid - 0.2, hh, V['pvc'])
cell(s, ['img_oct_plushA', 'img_oct_plushB'], cx + 0.1, CB + 0.15 + hh, cwid - 0.2, hh, V['plush'], [0.62, 0.38])
cell(s, ['img_oct_deriv'], cx + 0.1, CB + 0.2 + 2 * hh, cwid - 0.2, hh, V['deriv'])
band(s, 6.3, 1.2, V['p_band'])

# ============ 3. base body ============
x3 = X['s3']; s = slide(x3['title'], 1)
box(s, 0.35, 1.5, 5.75, 3.7, fill=CREAM, radius=0.16); tag(s, 0.5, 1.62, V['before'], fill='8A7A6E')
xx = 0.5
for f, wk in [('img2_body', 1.45), ('img2_heads', 2.25), ('img2_baby', 1.6)]:
    photo(s, f, xx, 2.0, wk, 2.75, border=4); xx += wk + 0.1
tb(s, 0.5, 4.8, 5.45, 0.35, x3['capBefore'], 11, color=BROWN, align=PP_ALIGN.CENTER)
ar = box(s, 6.2, 2.85, 0.95, 1.0, fill=PINK, shape=MSO_SHAPE.CHEVRON)
box(s, 7.25, 1.5, 5.73, 3.7, fill=WHITE, radius=0.16); tag(s, 7.4, 1.62, V['after'], fill=PINK)
photo(s, 'img2_carousel', 7.4, 1.98, 5.45, 1.55, border=0)
photo(s, 'img2_ocean', 7.4, 3.55, 5.45, 1.6, border=0)
tb(s, 0.35, 5.38, 5.5, 0.32, x3['p3'], 12, color=DARK)
for i, t in enumerate(x3['reading']):
    b = box(s, 0.35 + i * 3.25, 5.78, 3.05, 1.12, fill=WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT)
    b.adjustments[0] = -0.3 + i * 0.1; b.adjustments[1] = 0.68
    tb(s, 0.5 + i * 3.25, 5.82, 2.75, 1.04, t, 11, anchor=MSO_ANCHOR.MIDDLE)
box(s, 7.25, 5.45, 5.73, 1.55, fill=DARK, radius=0.16)
tb(s, 7.5, 5.45, 5.3, 1.55, [[(V['nexts'], {'color': PINK, 'size': 13})], x3['soWhat'].split('：', 1)[-1].split(': ', 1)[-1]], 15, color=CREAM, anchor=MSO_ANCHOR.MIDDLE, spacing=4)

# ============ 4. marketing: rising timeline with big photos ============
x4 = X['s4']; r = x4['rows']; s = slide(x4['title'], 2)
X0, Y0, X1, Y1 = 0.45, 7.05, 12.75, 1.95
ly = lambda x: Y0 + (x - X0) * (Y1 - Y0) / (X1 - X0)
tl = s.shapes.add_connector(1, I(X0), I(Y0), I(X1), I(Y1)); tl.line.color.rgb = rgb(BROWN); tl.line.width = Pt(4)
for (x, y), rr in (((X0, Y0), 0.22), ((X1, Y1), 0.28)): box(s, x - rr, y - rr, 2 * rr, 2 * rr, fill=BROWN, shape=MSO_SHAPE.OVAL)
def dot(x, fill=BROWN):
    y = ly(x); box(s, x - 0.14, y - 0.14, 0.28, 0.28, fill=fill, line=YEL, lw=2.5, shape=MSO_SHAPE.OVAL); return y
def dash(x, y0, y1):
    c = s.shapes.add_connector(1, I(x), I(y0), I(x), I(y1)); c.line.color.rgb = rgb(BROWN); c.line.width = Pt(1.5); c.line.dash_style = MSO_LINE_DASH_STYLE.DASH
def cap(x, y, w, date, text, size=10.5, align=PP_ALIGN.LEFT, h=0.5):
    tb(s, x, y, w, h, [[(date + '  ', {'color': PINK}), (text, {})]], size, align=align)
# pop-up cluster
tb(s, 0.45, 1.45, 6.3, 0.35, [[('5.11–7.30  ', {'color': PINK}), (r['global'], {})]], 14)
clus = [('img3_sg', '5.15', r['sg'], 0.45, 1.9, 1.75, -3), ('img3_my', '5.16', r['my'], 0.45, 3.45, 1.75, 2),
        ('img3_pattaya', '6.17', r['pattaya'], 2.45, 1.9, 1.3, 2), ('img3_indigo', '6.12', r['indigo'], 3.95, 1.9, 1.3, -2), ('img3_ph', '6.5', r['ph'], 5.45, 1.9, 1.5, 3)]
for f, d, t, x, y, w, rot in clus:
    _, _, iw, ih = photo(s, f, x, y, w, 2.0 if f in ('img3_pattaya', 'img3_indigo', 'img3_ph') else 1.25, rot=rot, border=5)
    cap(x - 0.05, y + ih + 0.1, {'img3_sg': 1.9, 'img3_my': 1.9, 'img3_ph': 1.45}.get(f, w + 0.15), d, t, 9.5, h=0.55)
n1 = 3.9; y = dot(n1, PINK); dash(n1, y - 0.14, 4.65)
tb(s, n1 + 0.2, y + 0.1, 2.2, 0.9, [[('5.15  ', {'color': PINK, 'size': 14}), (r['launch'], {'size': 14})]], 14)
n2 = 7.25; y = dot(n2); dash(n2, y + 0.14, 4.95)
photo(s, 'img3_beijing', n2 - 0.85, 4.95, 1.7, 2.2, rot=-3, border=6)
cap(6.85, 2.78, 2.1, '8.1–9.5', r['beijing'], 12, h=0.8); dash(n2, 3.3, y - 0.14)
n3 = 9.6; y = dot(n3); dash(n3, y + 0.14, 4.0)
cap(8.6, 3.98, 3.0, '8.1', r['skii'], 12, align=PP_ALIGN.CENTER)
photo(s, 'img3_skii', 8.55, 4.5, 3.6, 2.35, rot=2, border=6)
n4 = 10.75; y = dot(n4, PINK)
photo(s, 'img3_thai_store', 8.95, 1.45, 2.4, 1.12, rot=-2, border=6); dash(n4, 2.62, y - 0.14)
cap(11.0, 2.85, 2.0, '11.7', r['thai'], 12, h=0.9)

# ============ 5. exhibition ============
x5 = X['s5']; s = slide(x5['title'], 3)
for i, (lab, val) in enumerate(zip(V['ex_lbl'], V['ex_vals'])):
    x = 0.45 + i * 2.75
    tb(s, x, 1.45, 2.6, 0.3, lab, 11, color=BROWN)
    tb(s, x, 1.72, 2.6, 0.8, [[(val, {'size': 34, 'color': PINK if i == 2 else DARK}), (' ' + V['ex_unit'], {'size': 14, 'color': PINK if i == 2 else DARK})]], 34, anchor=MSO_ANCHOR.MIDDLE)
box(s, 0.35, 2.75, 8.0, 3.35, fill=CREAM, radius=0.14)
tb(s, 0.55, 2.82, 7.6, 0.32, V['ex_bars'], 11, color=BROWN)
vals = {'sh': [26.811999, 10.263838, 10.233844], 'bj': [12.657499, 7.603047, 2.593610]}
lab = {'sh': x5['values']['sh'], 'bj': x5['values']['bj']}
idx = [0, 2, 3]; mx = 26.811999; bw = 5.3
for k, row in enumerate(V['ex_rows']):
    yy = 3.25 + k * 0.92
    tb(s, 0.55, yy, 1.55, 0.8, row, 11.5, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    for j, (key, colr) in enumerate((('sh', BROWN), ('bj', PINK))):
        v = vals[key][k]; w = max(0.08, bw * v / mx); y = yy + 0.06 + j * 0.36
        box(s, 2.15, y, w, 0.3, fill=colr, shape=MSO_SHAPE.RECTANGLE)
        tb(s, 2.2 + w, y - 0.02, 1.2, 0.34, lab[key][idx[k]], 11, color=colr, anchor=MSO_ANCHOR.MIDDLE)
box(s, 5.6, 2.9, 0.22, 0.2, fill=BROWN, shape=MSO_SHAPE.RECTANGLE); tb(s, 5.87, 2.84, 1.1, 0.3, V['sh'], 10.5, anchor=MSO_ANCHOR.MIDDLE)
box(s, 7.0, 2.9, 0.22, 0.2, fill=PINK, shape=MSO_SHAPE.RECTANGLE); tb(s, 7.27, 2.84, 1.0, 0.3, V['bj'], 10.5, anchor=MSO_ANCHOR.MIDDLE)
for i, (t, x, y, rot) in enumerate(zip(x5['photos'], [8.75, 10.85, 9.6], [1.5, 1.85, 4.05], [-4, 4, -2])):
    b = box(s, x, y, 2.15, 2.0, fill=WHITE, line=WHITE, lw=6, shape=MSO_SHAPE.RECTANGLE, rot=rot)
    b.name = 'Photo placeholder %d' % (i + 1)
    tb(s, x, y, 2.15, 2.0, t, 10.5, color=BROWN, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, rot=rot)
band(s, 6.3, 1.2, V['ex_band'])

# ============ 6. highlights ============
x6 = X['s6']; s = slide(x6['title'], 4)
heads = V['hl_heads']
for i, (x, w) in enumerate([(0.35, 3.6), (4.1, 5.15), (9.4, 3.58)]):
    box(s, x, 1.5, w, 4.0, fill=CREAM if i != 2 else PINKL, radius=0.16)
    tb(s, x + 0.15, 1.55, 0.8, 0.6, '0%d' % (i + 1), 26, color=PINK, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 0.85, 1.55, w - 0.95, 0.6, heads[i], 13.5, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
photo(s, 'img7_grid_a', 0.5, 2.2, 3.3, 1.55, border=3); photo(s, 'img7_grid_b', 0.5, 3.8, 3.3, 1.25, border=3)
tb(s, 0.5, 5.08, 3.3, 0.4, x6['p1'], 9.5, color=BROWN)
for j, (k, (nm, ht)) in enumerate(zip(['teddy', 'bunny'], x6['chars'])):
    bx = 4.25 + j * 2.5
    photo(s, f'img7_{k}_sheet', bx, 2.25, 1.5, 1.05, rot=-4, border=3)
    photo(s, f'img7_{k}_photo', bx + 0.75, 2.6, 1.6, 2.35, rot=3, border=5)
    sticker(s, bx - 0.05, 4.95, 2.1, 0.38, f'{nm}  {ht}', rot=-3, size=10.5)
for j, (role, now, nxt) in enumerate(x6['team']):
    y = 2.25 + j * 1.6
    box(s, 9.55, y, 2.4 if not ZH else 1.3, 0.32, fill=BROWN, radius=0.16)
    tb(s, 9.55, y, 2.4 if not ZH else 1.3, 0.32, role, 10, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 9.55, y + 0.38, 3.3, 1.15, [[(V['now'] + '  ', {'color': BROWN}), (now, {})], [(V['nxt'] + '  ', {'color': PINK}), (nxt, {'color': PINK})]], 10.5, spacing=3)
# road
tb(s, 0.35, 5.75, 2.4, 0.45, V['road_lbl'], 13, color=PINK)
box(s, 2.6, 5.88, 10.38, 0.22, fill=BROWN, radius=0.11)
steps = [st.replace('**', '') for st in x6['insights']]
for i, st in enumerate(steps):
    x = 3.25 + i * 2.85
    chip(s, x, 5.99, str(i + 1), r=0.25, fill=PINK if i == 3 else CREAM, col=WHITE if i == 3 else BROWN, size=13)
    tb(s, x - 1.35, 6.3, 2.7, 0.75, st, 11, color=PINK if i == 3 else DARK, align=PP_ALIGN.CENTER)

# ============ 7. gaps ============
x7 = X['s7']; s = slide(x7['title'], 4)
pics = [['img7_teddy_photo'], ['img8_carebear'], ['img8_carousel'], ['img8_newline', 'img8_blocks'], ['img8_crybuddy']]
cw = 2.5
for i, (row, ps) in enumerate(zip(x7['rows'], pics)):
    x = 0.35 + i * (cw + 0.07)
    box(s, x, 1.5, cw, 4.65, fill=CREAM if i % 2 == 0 else WHITE, radius=0.14)
    if len(ps) == 1: photo(s, ps[0], x + 0.15, 1.7, cw - 0.3, 1.75, rot=(-3 if i % 2 else 3), border=5)
    else:
        photo(s, ps[0], x + 0.12, 1.65, cw - 0.24, 0.8, rot=-2, border=4); photo(s, ps[1], x + 0.12, 2.55, cw - 0.24, 0.9, rot=2, border=4)
    chip(s, x + 0.25, 1.62, str(i + 1), r=0.26, size=15)
    tb(s, x + 0.12, 3.6, cw - 0.24, 0.62, row[0], 13, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 0.12, 4.25, cw - 0.24, 1.15, row[1], 10, color=BROWN)
    if row[2]:
        box(s, x + 0.12, 5.42, cw - 0.24, 0.6, fill=PINK, radius=0.12)
        tb(s, x + 0.17, 5.42, cw - 0.34, 0.6, V['resp'] + row[2], 10, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
band(s, 6.3, 1.2, V['gap_band'])

prs.save(OUTF); print('saved', OUTF)
