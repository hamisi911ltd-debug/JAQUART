"""One-off: hide the supplier's WhatsApp-number watermark in the
汽车配件 catalogue screenshots (scripts/_staging_candidates_v8 sourcing pass)
by inpainting it out where possible, then stamping an opaque Jaquart patch
directly over the watermark's own location so any residual trace is fully
covered, not just faded. A small Jaquart credit is also added in the corner.

Not part of the normal build - run manually, inputs are src_*.png files in
scripts/_staging_photos_v8/.
"""
import os
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC_DIR = sys.argv[1]
OUT_DIR = sys.argv[2]
os.makedirs(OUT_DIR, exist_ok=True)

# filename -> (part_number, watermark_box[x0,y0,x1,y1] or None if clean, or "SKIP")
# a box may also be a dict {"diag": (p1, p2, thickness)} for a diagonal watermark,
# which patches only a rotated band around the text instead of a full rectangle
JOBS = {
    "src_LR034553.png": ("LR034553", (0, 395, 860, 470)),
    "src_LR186860.png": ("LR186860", (0, 505, 860, 565)),
    "src_LR021316.png": ("LR021316", {"diag": ((0, 760), (860, 400), 190)}),
    "src_LR063711.png": ("LR063711", {"diag": ((0, 700), (860, 310), 190)}),
    "src_LR012644.png": ("LR012644", (0, 465, 860, 535)),
    "src_UBC000070.png": ("UBC000070", (0, 455, 860, 767)),
    "src_LR045803.png": ("LR045803", (0, 380, 860, 500)),
    "src_LR175396_fixed.png": ("LR175396", None),  # re-sourced photo, no watermark present
}


def dewatermark(src_path, box):
    bgr = cv2.imread(src_path)
    x0, y0, x1, y1 = box
    roi = bgr[y0:y1, x0:x1]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    colorful = (s > 45) & (v > 50)
    bright_white = (v > 160) & (s < 90)
    mask_roi = ((colorful & (h < 50)) | (colorful & (h > 25) & (h < 95)) | (colorful & (h > 160)) | bright_white).astype('uint8') * 255
    mask = np.zeros(bgr.shape[:2], dtype='uint8')
    mask[y0:y1, x0:x1] = mask_roi
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.dilate(mask, kernel, iterations=3)
    result = cv2.inpaint(bgr, mask, 9, cv2.INPAINT_NS)
    return result


def overlay_patch(bgr, box, patch_ratio=0.5, alpha=120):
    """Stamp a slim, translucent Jaquart ribbon over just the watermark
    text's own line (not the full scrub box), so the product photo stays
    visible around it while the watermark itself is fully hidden."""
    img = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(img, 'RGBA')
    x0, y0, x1, y1 = box
    bh = y1 - y0
    cy_mid = (y0 + y1) // 2
    ph = max(22, int(bh * patch_ratio))
    py0, py1 = cy_mid - ph // 2, cy_mid + ph // 2
    draw.rectangle([x0, py0, x1, py1], fill=(12, 12, 12, alpha))
    try:
        font = ImageFont.truetype("arialbd.ttf", max(16, min(34, ph * 2 // 3)))
    except Exception:
        font = ImageFont.load_default()
    text = "JAQUART"
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    step_x = tw + 60
    cy = (py0 + py1) // 2 - th // 2
    x = x0 - (step_x // 2)
    while x < x1:
        draw.text((x, cy), text, font=font, fill=(255, 255, 255, 235))
        x += step_x
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)


def _diag_polygon(p1, p2, thickness):
    import math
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
    angle = math.degrees(math.atan2(dy, dx))
    return pts, angle


def dewatermark_diag(bgr, p1, p2, thickness):
    """Like dewatermark(), but restricted to a rotated band following the
    diagonal line of the watermark instead of an axis-aligned box, so less
    of the surrounding product photo is touched."""
    pts, _ = _diag_polygon(p1, p2, thickness)
    band_mask = np.zeros(bgr.shape[:2], dtype='uint8')
    cv2.fillPoly(band_mask, [np.array(pts, dtype=np.int32)], 255)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    colorful = (s > 45) & (v > 50)
    bright_white = (v > 160) & (s < 90)
    color_mask = ((colorful & (h < 50)) | (colorful & (h > 25) & (h < 95)) | (colorful & (h > 160)) | bright_white).astype('uint8') * 255
    mask = cv2.bitwise_and(band_mask, color_mask)
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.dilate(mask, kernel, iterations=3)
    return cv2.inpaint(bgr, mask, 9, cv2.INPAINT_NS)


def overlay_patch_diag(bgr, p1, p2, thickness, patch_ratio=0.5, alpha=120):
    """Slim, translucent ribbon that follows the watermark's diagonal line
    but only as thick as needed to cover the text itself, so the product
    photo shows through around and faintly beneath it."""
    pt = max(22, int(thickness * patch_ratio))
    pts, angle = _diag_polygon(p1, p2, pt)
    img = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)).convert('RGBA')
    overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(overlay).polygon(pts, fill=(12, 12, 12, alpha))
    img = Image.alpha_composite(img, overlay)

    import math
    length = int(math.hypot(p2[0] - p1[0], p2[1] - p1[1])) + 160
    strip = Image.new('RGBA', (length, pt), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(strip)
    try:
        font = ImageFont.truetype("arialbd.ttf", max(16, min(34, pt * 2 // 3)))
    except Exception:
        font = ImageFont.load_default()
    text = "JAQUART"
    bbox = sdraw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    step = tw + 60
    cy = pt // 2 - th // 2
    x = -step // 2
    while x < length:
        sdraw.text((x, cy), text, font=font, fill=(255, 255, 255, 235))
        x += step

    rotated = strip.rotate(-angle, expand=True, resample=Image.BICUBIC)
    cx = (p1[0] + p2[0]) // 2
    cyc = (p1[1] + p2[1]) // 2
    paste_x = cx - rotated.width // 2
    paste_y = cyc - rotated.height // 2
    img.paste(rotated, (paste_x, paste_y), rotated)
    return cv2.cvtColor(np.array(img.convert('RGB')), cv2.COLOR_RGB2BGR)


def add_credit(bgr):
    img = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(img, 'RGBA')
    w, h = img.size
    text = "JAQUART"
    try:
        font = ImageFont.truetype("arial.ttf", 22)
    except Exception:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad = 8
    x, y = w - tw - pad - 6, h - th - pad - 6
    draw.rectangle([x - 6, y - 4, x + tw + 6, y + th + 10], fill=(0, 0, 0, 120))
    draw.text((x, y), text, font=font, fill=(255, 255, 255, 230))
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)


def main():
    for fname, (part, box) in JOBS.items():
        src_path = os.path.join(SRC_DIR, fname)
        if not os.path.exists(src_path):
            print(f"MISSING {src_path}")
            continue
        if box == "SKIP":
            print(f"SKIP {part}")
            continue
        if box is None:
            bgr = cv2.imread(src_path)
        elif isinstance(box, dict) and "diag" in box:
            p1, p2, thickness = box["diag"]
            bgr = cv2.imread(src_path)
            bgr = dewatermark_diag(bgr, p1, p2, thickness)
            bgr = overlay_patch_diag(bgr, p1, p2, thickness)
        else:
            bgr = dewatermark(src_path, box)
            bgr = overlay_patch(bgr, box)
        bgr = add_credit(bgr)
        out_path = os.path.join(OUT_DIR, f"{part}.jpg")
        cv2.imwrite(out_path, bgr, [cv2.IMWRITE_JPEG_QUALITY, 92])
        print(f"OK {part} -> {out_path}")


if __name__ == "__main__":
    main()
