"""One-off: inpaint the supplier's WhatsApp-number watermark out of the
汽车配件 catalogue screenshots (scripts/_staging_candidates_v7 sourcing pass),
and stamp a small Jaquart credit in its place.

Not part of the normal build - run manually, inputs are src_*.png files in
scripts/_staging_photos_v7/.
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
    "src_LR036354.png": ("LR036354", (0, 455, 860, 545)),
    "src_LR132787.png": ("LR132787", (0, 515, 860, 580)),
    "src_LR095472.png": ("LR095472", (0, 480, 860, 767)),
    "src_LR117072.png": ("LR117072", "SKIP"),  # heavy smearing over product + residual text fragment
    "src_LR135292.png": ("LR135292", "SKIP"),  # heavy smearing obscures lower door handle cover
    "src_LR104725.png": ("LR104725", "SKIP"),  # heavy smearing over pistons + residual "6810" fragment
    "src_LR077887.png": ("LR077887", (90, 565, 700, 615)),
    "src_LR035556.png": ("LR035556", "SKIP"),  # residual "Whats"/"810" fragments + smearing on bracket
    "src_LR056364.png": ("LR056364", (0, 450, 860, 545)),
    "src_LR117568.png": ("LR117568", (190, 445, 860, 700)),
}


def dewatermark(src_path, box):
    bgr = cv2.imread(src_path)
    x0, y0, x1, y1 = box
    roi = bgr[y0:y1, x0:x1]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    colorful = (s > 45) & (v > 50)
    bright_white = (v > 160) & (s < 90)
    mask_roi = ((colorful & (h < 50)) | (colorful & (h > 25) & (h < 95)) | bright_white).astype('uint8') * 255
    mask = np.zeros(bgr.shape[:2], dtype='uint8')
    mask[y0:y1, x0:x1] = mask_roi
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.dilate(mask, kernel, iterations=3)
    result = cv2.inpaint(bgr, mask, 9, cv2.INPAINT_NS)
    return result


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
        else:
            bgr = dewatermark(src_path, box)
        bgr = add_credit(bgr)
        out_path = os.path.join(OUT_DIR, f"{part}.jpg")
        cv2.imwrite(out_path, bgr, [cv2.IMWRITE_JPEG_QUALITY, 92])
        print(f"OK {part} -> {out_path}")


if __name__ == "__main__":
    main()
