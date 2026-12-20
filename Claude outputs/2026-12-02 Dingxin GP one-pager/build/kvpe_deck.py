# Build a KVPE-template deck from house-built one-slide files: python3 kvpe_deck.py TEMPLATE OUT "src.pptx|Title|Spin" ...
import sys, copy, io, re
from pptx import Presentation
from lxml import etree
tpl_path, out_path, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main", "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
DX = int(-0.22 * 914400)
MAP = {"002776": "10253F", "81BC00": "800000", "4D7100": "800000", "00A1DE": "10253F", "F0F0F0": "EDEDED"}
tpl = Presentation(tpl_path)
layout = tpl.slides[0].slide_layout
def ph(slide, idx):
    for sh in slide.placeholders:
        if sh.placeholder_format.idx == idx: return sh
def ensure_spin(ts):
    if ph(ts, 11) is None:
        el = copy.deepcopy([x for x in layout.placeholders if x.placeholder_format.idx == 11][0]._element)
        for tb in el.findall(".//p:txBody", ns):
            for p in tb.findall("a:p", ns): tb.remove(p)
            etree.SubElement(tb, "{%s}p" % ns["a"])
        ts.shapes._spTree.append(el)
    return ph(ts, 11)
for k, spec in enumerate(specs):
    src_path, title, spin = spec.split("|")
    ss = Presentation(src_path).slides[0]
    ts = tpl.slides[0] if k == 0 else tpl.slides.add_slide(layout)
    ph(ts, 10).text_frame.text = title
    ensure_spin(ts).text_frame.text = spin
    tree = ts.shapes._spTree
    for el in ss.shapes._spTree.iterchildren():
        if etree.QName(el).localname not in ("sp", "pic", "grpSp", "cxnSp", "graphicFrame"): continue
        if el.find(".//p:nvPr/p:ph", ns) is not None: continue
        e = copy.deepcopy(el)
        for blip in e.findall(".//a:blip", ns):
            part = ss.part.related_part(blip.get("{%s}embed" % ns["r"]))
            _, new = ts.part.get_or_add_image_part(io.BytesIO(part.blob)); blip.set("{%s}embed" % ns["r"], new)
        for gd in e.findall(".//a:graphicData", ns):     # native charts (rings): copy the chart part and relink
            for c in gd.iter("{http://schemas.openxmlformats.org/drawingml/2006/chart}chart"):
                rid = c.get("{%s}id" % ns["r"]); cp = ss.part.related_part(rid)
                from pptx.parts.chart import ChartPart
                from pptx.opc.packuri import PackURI
                newpart = ChartPart.load(tpl.part.package.next_partname("/ppt/charts/chart%d.xml"), cp.content_type, tpl.part.package, cp.blob)
                xblob = cp.chart_workbook.xlsx_part.blob if cp.chart_workbook.xlsx_part is not None else None
                for ext in newpart._element.findall("{http://schemas.openxmlformats.org/drawingml/2006/chart}externalData"): newpart._element.remove(ext)
                if xblob: newpart.chart_workbook.update_from_xlsx_blob(xblob)
                c.set("{%s}id" % ns["r"], ts.part.relate_to(newpart, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/chart"))
        x = etree.tostring(e, encoding="unicode")
        for a, b in MAP.items(): x = x.replace('val="%s"' % a, 'val="%s"' % b)
        x = re.sub(r'<a:latin typeface="Arial"([^>]*)/>(?!\s*<a:ea)', r'<a:latin typeface="Arial"\1/><a:ea typeface="Microsoft YaHei"/>', x)
        x = re.sub(r'<a:ea typeface="Arial"', '<a:ea typeface="Microsoft YaHei"', x)
        e2 = etree.fromstring(x)
        off = e2.find(".//a:off", ns) if etree.QName(e2).localname != "graphicFrame" else e2.find("./p:xfrm/a:off", ns)
        if off is not None: off.set("x", str(int(off.get("x")) + DX))
        tree.append(e2)
tpl.save(out_path); print("saved", out_path, len(tpl.slides), "slides")
