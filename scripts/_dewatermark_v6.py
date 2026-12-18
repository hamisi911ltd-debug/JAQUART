"""One-off: inpaint the supplier's WhatsApp-number watermark out of the
汽车配件 catalogue screenshots (scripts/_staging_candidates_v6 sourcing pass),
and stamp a small Jaquart credit in its place.

Not part of the normal build - run manually, inputs are src_*.png files in
scripts/_staging_photos_v6/.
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
JOBS = {
    "src_LR072305.png": ("LR072305", "SKIP"),  # smearing + residual digit fragment
    "src_LR036542.png": ("LR036542", (0, 270, 860, 767)),
    "src_LR033302.png": ("LR033302", (0, 490, 860, 610)),
    "src_LR013847.png": ("LR013847", (0, 380, 860, 500)),
    "src_LR175396.png": ("LR175396", None),
    "src_LR027141.png": ("LR027141", (0, 495, 860, 600)),
    "src_LR071758.png": ("LR071758", (100, 510, 860, 767)),
    "src_C2D48654.png": ("C2D48654", (0, 360, 860, 767)),
    "src_LR000865.png": ("LR000865", (0, 480, 860, 767)),
    "src_LR022809.png": ("LR022809", (150, 510, 860, 610)),
    "src_LR128026.png": ("LR128026", (0, 530, 860, 630)),
    "src_T4A2011.png": ("T4A2011", (0, 480, 790, 700)),
    "src_LR004318.png": ("LR004318", (140, 495, 790, 580)),
    "src_RNB501580.png": ("RNB501580", "SKIP"),  # residual "Whats" fragment + heavy smearing
    "src_IED500110.png": ("IED500110", "SKIP"),  # residual "016810" fragment + heavy smearing
    "src_LR057380.png": ("LR057380", (0, 440, 860, 767)),
}


def dewatermark(bgr, box):
    x0, y0, x1, y1 = box
    roi = bgr[y0:y1, x0:x1]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    s, v = hsv[:, :, 1], hsv[:, :, 2]
    colorful = (s > 45) & (v > 50)
    bright_white = (v > 160) & (s < 90)
    mask_roi = (colorful | bright_white).astype(np.uint8) * 255
    kernel = np.ones((3, 3), np.uint8)
    mask_roi = cv2.dilate(mask_roi, kernel, iterations=3)
    mask = np.zeros(bgr.shape[:2], np.uint8)
    mask[y0:y1, x0:x1] = mask_roi
    return cv2.inpaint(bgr, mask, 9, cv2.INPAINT_NS)


def add_credit(pil_img):
    img = pil_img.convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    text = "JAQUART"
    try:
        font = ImageFont.truetype("arialbd.ttf", max(14, img.width // 28))
    except Exception:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad = 8
    x = img.width - tw - pad * 2 - 10
    y = img.height - th - pad * 2 - 10
    draw.rectangle([x, y, x + tw + pad * 2, y + th + pad * 2], fill=(0, 0, 0, 110))
    draw.text((x + pad, y + pad - bbox[1]), text, font=font, fill=(255, 255, 255, 200))
    return Image.alpha_composite(img, overlay).convert("RGB")


def main():
    for fname, (part, box) in JOBS.items():
        if box == "SKIP":
            print("SKIPPED (watermark unsalvageable)", part)
            continue
        path = os.path.join(SRC_DIR, fname)
        bgr = cv2.imread(path)
        if bgr is None:
            print("MISSING", fname)
            continue
        if box:
            bgr = dewatermark(bgr, box)
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        pil_img = Image.fromarray(rgb)
        pil_img = add_credit(pil_img)
        out_path = os.path.join(OUT_DIR, f"{part}.jpg")
        pil_img.save(out_path, quality=90)
        print("wrote", out_path)


if __name__ == "__main__":
    main()
