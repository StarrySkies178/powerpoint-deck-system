"""dc7_photos.py page.png outdir : the three strategy photo panels of DoubleClick slide 7 cut from the original page
image at its own resolution (1845 px wide), their white headings, italic lines and red letter circles removed
(OpenCV Telea inpainting) so the text can be native on top."""
import sys, os, numpy as np, cv2
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
im = cv2.imread(src); S = 1471 / 1845
P = {"photo_a": (185, 341, 575, 562), "photo_b": (605, 341, 992, 562), "photo_c": (1023, 341, 1414, 562)}
BANDS = [(370, 410), (432, 500)]
for name, (x0, y0, x1, y1) in P.items():
    X0, Y0, X1, Y1 = (int(round(v / S)) for v in (x0, y0, x1, y1))
    crop = im[Y0:Y1, X0:X1].copy(); hsv = crop.astype(int)
    bright = hsv.min(2) > 165; red = (hsv[:, :, 2] > 150) & (hsv[:, :, 1] < 90) & (hsv[:, :, 0] < 90)
    m = np.zeros(crop.shape[:2], np.uint8)
    for a, b in BANDS:
        ya, yb = int(round(a / S)) - Y0, int(round(b / S)) - Y0
        m[ya:yb] = (bright | red)[ya:yb]
    m = cv2.dilate(m * 255, np.ones((7, 7), np.uint8))
    cv2.imwrite(os.path.join(out, name + ".png"), cv2.inpaint(crop, m, 7, cv2.INPAINT_TELEA))
