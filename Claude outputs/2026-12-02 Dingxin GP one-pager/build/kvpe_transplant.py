# Put the built slide into the KVPE PPT template: template layout "1_Title and Content", title + spin in its placeholders,
# every drawn shape and picture copied over, house colours mapped to the template's, Chinese runs given Microsoft YaHei.
import sys, copy, io, re
from pptx import Presentation
from lxml import etree
src_path, tpl_path, out_path = sys.argv[1:4]
TITLE = "GP introduction: Dingxin Capital (鼎心资本)"
SPIN = "A specialist early-stage GP with top-quartile returns, industry-bred partners and a growing exit record"
DX = int(-0.22 * 914400)
MAP = {"002776": "10253F", "81BC00": "800000", "4D7100": "800000", "00A1DE": "10253F", "F0F0F0": "EDEDED"}
src = Presentation(src_path); tpl = Presentation(tpl_path)
ss, ts = src.slides[0], tpl.slides[0]
ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
# title placeholder (idx 10) and spin placeholder (idx 11, copied from the layout when the slide lacks it)
def ph(slide, idx):
    for sh in slide.placeholders:
        if sh.placeholder_format.idx == idx: return sh
    return None
t = ph(ts, 10); t.text_frame.text = TITLE
sp = ph(ts, 11)
if sp is None:
    lay = ts.slide_layout
    el = copy.deepcopy([s for s in lay.placeholders if s.placeholder_format.idx == 11][0]._element)
    for tb in el.findall(".//p:txBody", ns):
        for p in tb.findall("a:p", ns): tb.remove(p)
        etree.SubElement(tb, "{%s}p" % ns["a"])
    ts.shapes._spTree.append(el); sp = ph(ts, 11)
sp.text_frame.text = SPIN
tree = ts.shapes._spTree
for el in ss.shapes._spTree.iterchildren():
    tag = etree.QName(el).localname
    if tag not in ("sp", "pic", "grpSp", "cxnSp", "graphicFrame"): continue
    if el.find(".//p:nvPr/p:ph", ns) is not None: continue          # house placeholders are not carried over
    e = copy.deepcopy(el)
    for blip in e.findall(".//a:blip", ns):
        rid = blip.get("{%s}embed" % ns["r"]); part = ss.part.related_part(rid)
        _, new = ts.part.get_or_add_image_part(io.BytesIO(part.blob)); blip.set("{%s}embed" % ns["r"], new)
    x = etree.tostring(e, encoding="unicode")
    for a, b in MAP.items(): x = x.replace('val="%s"' % a, 'val="%s"' % b)
    x = re.sub(r'<a:latin typeface="Arial"([^>]*)/>(?!\s*<a:ea)', r'<a:latin typeface="Arial"\1/><a:ea typeface="Microsoft YaHei"/>', x)
    x = re.sub(r'<a:ea typeface="Arial"', '<a:ea typeface="Microsoft YaHei"', x)
    e2 = etree.fromstring(x)
    off = e2.find("./*/a:off", ns) if e2.find("./*/a:off", ns) is not None else e2.find(".//a:xfrm/a:off", ns)
    if off is not None: off.set("x", str(int(off.get("x")) + DX))          # line the content up with the template's title (x 0.15 in)
    tree.append(e2)
tpl.save(out_path); print("saved", out_path)
