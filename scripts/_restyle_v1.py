"""Fix over-branded product photos: the old pipeline (v8-v17) drew a
translucent alpha=120 fill=(12,12,12) "JAQUART" ribbon over a box or
diagonal band that was often much wider/longer than the actual watermark
needed. Since the real supplier watermark was already removed by the
dewatermark() inpainting step *before* that ribbon was drawn, the ribbon
itself was pure extra branding - we can invert the known alpha blend to
recover the clean inpainted photo underneath, clean up leftover bright
text-stroke artifacts with a local inpaint, and leave only the existing
small corner "JAQUART" credit mark (which is NOT touched/removed).

Usage: python _restyle_v1.py
Operates in-place on public/images/parts/<PART>.jpg (after backing up to
scripts/_restyle_backup/<PART>.jpg), and regenerates the matching -400.jpg
thumbnail (sharp-equivalent: width=400, quality=72).
"""
import os
import math
import cv2
import numpy as np
from PIL import Image

BASE = os.path.join(os.path.dirname(__file__), "..", "public", "images", "parts")
BACKUP = os.path.join(os.path.dirname(__file__), "_restyle_backup")
os.makedirs(BACKUP, exist_ok=True)

ALPHA = 120 / 255.0
FILL = np.array([12, 12, 12], dtype=np.float32)


def _diag_polygon(p1, p2, thickness):
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    nx, ny = -uy, ux
    ht = thickness / 2
    ext = 40
    ex1, ey1 = x1 - ux * ext, y1 - uy * ext
    ex2, ey2 = x2 + ux * ext, y2 + uy * ext
    pts = [
        (ex1 + nx * ht, ey1 + ny * ht),
        (ex2 + nx * ht, ey2 + ny * ht),
        (ex2 - nx * ht, ey2 - ny * ht),
        (ex1 - nx * ht, ey1 - ny * ht),
    ]
    return pts


def band_mask_box(shape, box):
    x0, y0, x1, y1 = box
    bh = y1 - y0
    cy = (y0 + y1) // 2
    ph = max(22, int(bh * 0.5))
    py0, py1 = cy - ph // 2, cy + ph // 2
    mask = np.zeros(shape[:2], dtype="uint8")
    mask[max(py0, 0):min(py1, shape[0]), max(x0, 0):min(x1, shape[1])] = 255
    return mask


def band_mask_diag(shape, p1, p2, thickness):
    pt = max(22, int(thickness * 0.5))
    pts = _diag_polygon(p1, p2, pt)
    mask = np.zeros(shape[:2], dtype="uint8")
    cv2.fillPoly(mask, [np.array(pts, dtype=np.int32)], 255)
    return mask


def recover(bgr, band):
    """Undo the old wide/heavy alpha blend (this reveals the pre-existing
    inpainting blur from the original watermark removal - NOT meant to be
    shown as-is, a new thin ribbon gets redrawn over it afterward)."""
    f = bgr.astype(np.float32)
    rec = (f - ALPHA * FILL) / (1 - ALPHA)
    rec = np.clip(rec, 0, 255).astype("uint8")
    out = bgr.copy()
    out[band == 255] = rec[band == 255]

    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    v, s = hsv[:, :, 2], hsv[:, :, 1]
    text_mask = ((v > 225) & (s < 45)).astype("uint8") * 255
    text_mask = cv2.bitwise_and(text_mask, band)
    text_mask = cv2.dilate(text_mask, np.ones((3, 3), np.uint8), iterations=1)
    out = cv2.inpaint(out, text_mask, 15, cv2.INPAINT_TELEA)
    return out


def redraw_thin_box(bgr, box, old_bh_ref=None):
    from PIL import ImageDraw, ImageFont
    x0, y0, x1, y1 = box
    bh = old_bh_ref if old_bh_ref is not None else (y1 - y0)
    cy = (y0 + y1) // 2
    ph = max(22, int(bh * 0.5))
    py0, py1 = cy - ph // 2, cy + ph // 2
    img = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    d.rectangle([x0, py0, x1, py1], fill=(15, 15, 15, 120))
    try:
        font = ImageFont.truetype("arialbd.ttf", max(14, min(26, ph * 2 // 3)))
    except Exception:
        font = ImageFont.load_default()
    text = "JAQUART"
    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    cx = (x0 + x1) // 2 - tw // 2
    cty = (py0 + py1) // 2 - th // 2
    d.text((cx, cty), text, font=font, fill=(255, 255, 255, 215))
    img = Image.alpha_composite(img, overlay)
    return cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2BGR)


def redraw_thin_diag(bgr, p1, p2, thickness):
    from PIL import ImageDraw, ImageFont
    pt = max(22, int(thickness * 0.5))
    pts = _diag_polygon(p1, p2, pt)
    img = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(overlay).polygon(pts, fill=(15, 15, 15, 120))
    img = Image.alpha_composite(img, overlay)

    angle = math.degrees(math.atan2(p2[1] - p1[1], p2[0] - p1[0]))
    strip = Image.new("RGBA", (300, pt), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(strip)
    try:
        font = ImageFont.truetype("arialbd.ttf", max(14, min(26, pt * 2 // 3)))
    except Exception:
        font = ImageFont.load_default()
    text = "JAQUART"
    bbox = sdraw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    sdraw.text((150 - tw // 2, pt // 2 - th // 2), text, font=font, fill=(255, 255, 255, 215))
    rotated = strip.rotate(-angle, expand=True, resample=Image.BICUBIC)
    cx = (p1[0] + p2[0]) // 2
    cy = (p1[1] + p2[1]) // 2
    img.paste(rotated, (cx - rotated.width // 2, cy - rotated.height // 2), rotated)
    return cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2BGR)


def reinpaint_leak(bgr, box, extra=False):
    """For v6/v7-era images where inpainting itself left visible residue
    (no overlay ribbon involved) - redo the color-based removal with a
    wider mask/dilation over the known watermark box."""
    x0, y0, x1, y1 = box
    roi = bgr[y0:y1, x0:x1]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    colorful = (s > 35) & (v > 45)
    bright_white = (v > 150) & (s < 100)
    mask_roi = ((colorful & (h < 50)) | (colorful & (h > 25) & (h < 95)) | (colorful & (h > 140)) | bright_white).astype("uint8") * 255
    mask = np.zeros(bgr.shape[:2], dtype="uint8")
    mask[y0:y1, x0:x1] = mask_roi
    iters = 5 if extra else 4
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.dilate(mask, kernel, iterations=iters)
    return cv2.inpaint(bgr, mask, 9, cv2.INPAINT_NS)


# part_number -> ("box", (x0,y0,x1,y1)) | ("diag", (p1,p2,thickness)) | ("leak_box", (x0,y0,x1,y1))
JOBS = {
    # Batch A
    "1311289": ("diag", ((100, 660), (860, 345), 180)),
    "4575902": ("box", (0, 505, 860, 585)),
    "C2C39929": ("diag", ((80, 760), (860, 410), 190)),
    "C2C41339": ("diag", ((130, 760), (750, 390), 180)),
    "CXJ500050": ("box", (0, 515, 860, 595)),
    "IED500120": ("diag", ((0, 760), (860, 500), 190)),
    # Batch B
    "LR005819": ("diag", ((0, 760), (860, 460), 200)),
    "LR009163": ("diag", ((110, 650), (820, 180), 170)),
    "LR009570": ("box", (0, 480, 860, 580)),
    "LR010754": ("diag", ((0, 700), (830, 460), 190)),
    "LR012644": ("box", (0, 465, 860, 535)),
    "LR012802": ("diag", ((0, 760), (860, 440), 150)),
    "LR012885": ("diag", ((130, 320), (720, 700), 150)),
    "LR013073": ("diag", ((120, 310), (830, 740), 150)),
    "LR013934": ("diag", ((0, 690), (830, 460), 220)),
    "LR021316": ("box", (30, 460, 860, 767)),
    "LR022460": ("diag", ((80, 700), (780, 500), 120)),
    "LR005254": ("diag_strip", ((90, 710), (860, 300), 200)),  # FALSE_STAMP: clean image, strip entirely
    # Batch C
    "LR023649": ("diag", ((140, 705), (690, 410), 110)),
    "LR023964": ("diag", ((90, 715), (860, 465), 140)),
    "LR024508": ("diag", ((50, 635), (700, 350), 190)),
    "LR024953": ("diag", ((90, 710), (860, 350), 150)),
    "LR025029": ("box", (0, 515, 860, 600)),
    "LR027309": ("diag", ((0, 760), (860, 400), 190)),
    "LR028880": ("box", (0, 345, 860, 415)),
    "LR029078": ("diag", ((100, 740), (860, 510), 160)),
    "LR029269": ("diag", ((60, 800), (850, 300), 240)),
    "LR033178": ("box", (0, 540, 860, 605)),
    "LR034553": ("box", (0, 395, 860, 470)),
    "LR034654": ("box", (0, 520, 860, 610)),
    "LR035493": ("diag", ((130, 330), (720, 760), 150)),
    "LR035556": ("diag", ((40, 720), (820, 495), 190)),
    "LR038445": ("diag", ((100, 740), (820, 440), 150)),
    "LR045270": ("diag", ((60, 210), (820, 760), 190)),
    "LR045803": ("box", (0, 370, 860, 470)),
    "LR045959": ("diag", ((150, 310), (690, 660), 170)),
    "LR036354": ("leak_box", (0, 455, 860, 545)),
    "LR036542": ("leak_box", (0, 270, 860, 767)),
    # Batch D
    "LR047295": ("box", (0, 380, 860, 480)),
    "LR050540": ("box", (0, 495, 860, 585)),
    "LR051702": ("diag", ((70, 700), (860, 360), 150)),
    "LR059341": ("diag", ((0, 767), (860, 330), 230)),
    "LR063711": ("diag", ((0, 700), (860, 310), 190)),
    "LR065349": ("diag", ((100, 700), (750, 420), 220)),
    "LR072305": ("diag", ((0, 745), (860, 430), 210)),
    "LR075993": ("box", (0, 445, 860, 520)),
    "LR078477": ("box", (0, 460, 860, 545)),
    "LR078656": ("diag", ((90, 735), (860, 365), 140)),
    "LR078705": ("box", (0, 535, 860, 610)),
    "LR083610": ("diag", ((90, 735), (860, 420), 200)),
    "LR086040": ("box", (0, 505, 750, 565)),
    "LR086518": ("diag", ((0, 700), (830, 470), 190)),
    "LR098080": ("diag", ((0, 190), (860, 760), 170)),
    "LR105974": ("box", (150, 245, 740, 385)),
    "LR109401": ("diag", ((0, 700), (830, 460), 200)),
    "LR110348": ("box", (0, 355, 860, 425)),
    "LR113307": ("diag", ((0, 660), (770, 330), 220)),
    # Batch E
    "LR116437": ("box", (0, 350, 860, 420)),
    "LR153596": ("box", (0, 345, 860, 465)),
    "LR157390": ("diag", ((100, 768), (830, 100), 200)),
    "LR186860": ("box", (0, 505, 860, 565)),
    "PBC500051": ("diag", ((0, 830), (860, 300), 260)),
    "PQR5002404": ("diag", ((0, 237), (860, 767), 190)),
    # Batch F
    "QJB500050": ("box", (0, 420, 860, 660)),
    "RBJ500222": ("box", (0, 390, 860, 465)),
    "RGX500111": ("diag", ((120, 330), (730, 760), 150)),
    "RNB501580": ("diag", ((0, 720), (860, 390), 200)),
    "SEM000024": ("diag", ((30, 520), (680, 60), 190)),
    "TYK500050": ("diag", ((230, 600), (800, 190), 140)),
    "UBC000070": ("box", (0, 455, 860, 767)),
    "UBC500101": ("diag", ((220, 675), (860, 200), 140)),
    "WGS500012": ("diag", ((120, 745), (860, 430), 140)),
    "WKW00080": ("diag", ((70, 768), (790, 450), 190)),
    "XFB500370": ("diag", ((100, 710), (810, 450), 150)),
    "YUG500320": ("box", (0, 510, 860, 600)),
}


def process(part, job):
    src = os.path.join(BASE, f"{part}.jpg")
    if not os.path.exists(src):
        print(f"MISSING {part}")
        return
    bgr = cv2.imread(src)
    if bgr is None:
        print(f"UNREADABLE {part}")
        return
    backup_path = os.path.join(BACKUP, f"{part}.jpg")
    if not os.path.exists(backup_path):
        cv2.imwrite(backup_path, bgr, [cv2.IMWRITE_JPEG_QUALITY, 95])

    kind = job[0]
    if kind == "box":
        box = job[1]
        mask = band_mask_box(bgr.shape, box)
        out = recover(bgr, mask)
        out = redraw_thin_box(out, box)
    elif kind == "diag":
        p1, p2, thickness = job[1]
        mask = band_mask_diag(bgr.shape, p1, p2, thickness)
        out = recover(bgr, mask)
        out = redraw_thin_diag(out, p1, p2, thickness)
    elif kind == "diag_strip":  # FALSE_STAMP: recover only, no redraw
        p1, p2, thickness = job[1]
        mask = band_mask_diag(bgr.shape, p1, p2, thickness)
        out = recover(bgr, mask)
    elif kind == "leak_box":
        box = job[1]
        out = reinpaint_leak(bgr, box)
    else:
        print(f"UNKNOWN JOB TYPE {part}")
        return

    cv2.imwrite(src, out, [cv2.IMWRITE_JPEG_QUALITY, 92])

    # regenerate -400 thumbnail to match sharp's resize({width:400}) + jpeg q72
    thumb_path = os.path.join(BASE, f"{part}-400.jpg")
    pil = Image.open(src).convert("RGB")
    w, h = pil.size
    if w > 400:
        new_h = int(h * (400 / w))
        pil = pil.resize((400, new_h), Image.LANCZOS)
    pil.save(thumb_path, "JPEG", quality=72)
    print(f"OK {part}")


if __name__ == "__main__":
    for part, job in JOBS.items():
        process(part, job)
    print(f"Done. {len(JOBS)} jobs.")
