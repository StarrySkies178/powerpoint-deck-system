"""bc_common.py: shared helpers for the native Baincraft redraws (fix_bc20.py, fix_bc26.py)."""
import sys, numpy as np
from PIL import Image
sys.path.insert(0, "/tmp/h3/tools")
import tn_native as T
T.FONT = "Arial"
RED = "DA1F12"; GREY = "404040"; RULE = "C0201A"
def clear(slide):
    for sh in list(slide.shapes): sh._element.getparent().remove(sh._element)
def crop(native, box, out, scale):
    """box in slide px; crops the native page image at its own resolution, trims white."""
    a = Image.open(native).convert("RGB"); s = scale
    c = a.crop(tuple(int(round(v * s)) for v in box)); c.save(out); return out
def logo_box(native, scale, region=(1240, 772, 1408, 812)):
    a = np.array(Image.open(native).convert("RGB")).astype(int); s = scale
    x0, y0, x1, y1 = (int(v * s) for v in region); r = a[y0:y1, x0:x1]
    m = (r[:, :, 0] > 150) & (r[:, :, 1] < 110) & (r[:, :, 2] < 110)
    ys, xs = np.where(m); bx = (x0 + xs.min() - 2, y0 + ys.min() - 2, x0 + xs.max() + 3, y0 + ys.max() + 3)
    return tuple(v / s for v in bx)
def frame(C, slide, title, page, native, scale, crops, src):
    """title, red rule, source line, logo crop and page number, as on every Baincraft page."""
    C.text(46, 58, 1100, 52, title, 26, "1A1A1A", align="l", name="title")
    C.rect(6, 136, 1432, 4, fill=RULE, name="title rule")
    if src: C.text(46, 784, 1000, 20, src, 11, "9A9A9A", align="l", name="source")
    lb = logo_box(native, scale); p = crop(native, lb, crops + "/logo.png", scale)
    pic = slide.shapes.add_picture(p, C.E(lb[0]), C.E(lb[1]), C.E(lb[2] - lb[0]), C.E(lb[3] - lb[1])); pic.name = "Baincraft logo (crop of the original page)"
    C.text(lb[2] + 4, lb[1] - 2, 1440 - lb[2], lb[3] - lb[1] + 4, page, 14, "8C8C8C", align="r", name="page number")
from PIL import ImageFont
F={False:'/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',True:'/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'}
def fit(t,px,bold=False):
    f=ImageFont.truetype(F[bold],1000); w=f.getlength(t)/1000  # em
    import math; return math.floor(px*0.6527/w*2)/2
def width(t,pt,bold=False):
    f=ImageFont.truetype(F[bold],1000); return f.getlength(t)/1000*pt/0.6527
