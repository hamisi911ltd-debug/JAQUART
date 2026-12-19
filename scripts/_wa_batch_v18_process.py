import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCREEN_DIR = r"C:\Users\USER\AppData\Local\Temp\claude-chrome-screenshots-vBApsO"
RAW_DIR = "scripts/_wa_batch_v18/raw"
OUT_DIR = "public/images/parts"


def add_credit(bgr):
    img = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(img, 'RGBA')
    w, h = img.size
    text = "JAQUART"
    try:
        font = ImageFont.truetype("arial.ttf", max(14, int(h * 0.045)))
    except Exception:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad = 8
    x, y = w - tw - pad - 6, h - th - pad - 6
    draw.rectangle([x - 6, y - 4, x + tw + 6, y + th + 10], fill=(0, 0, 0, 120))
    draw.text((x, y), text, font=font, fill=(255, 255, 255, 230))
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)


def clean_diagonal_stock_watermark(bgr):
    # Light-gray repeated diagonal stock-site watermark (e.g. alibaba.com text) -
    # targets faint gray pixels that are neither near-white background nor part
    # of a dark/saturated product, then inpaints them out.
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    mask = ((v > 170) & (v < 235) & (s < 25)).astype(np.uint8) * 255
    mask = cv2.dilate(mask, np.ones((2, 2), np.uint8), iterations=1)
    return cv2.inpaint(bgr, mask, 5, cv2.INPAINT_TELEA)


def load_crop(path, box=None):
    im = Image.open(path).convert("RGB")
    if box:
        im = im.crop(box)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


def save(bgr, part, quality=92):
    out = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(out)
    full_path = os.path.join(OUT_DIR, f"{part}.jpg")
    img.save(full_path, quality=quality)
    thumb = img.copy()
    thumb.thumbnail((400, 4000), Image.LANCZOS)
    thumb.save(os.path.join(OUT_DIR, f"{part}-400.jpg"), quality=72)
    print("saved", full_path, img.size)


JOBS = {
    # part_number: (source_path, crop_box_or_None, needs_dewatermark)
    "LR018367":  (os.path.join(SCREEN_DIR, "screenshot-1797706473149-266.png"), (90, 0, 507, 413), False),
    "DKB500680GEN": (os.path.join(RAW_DIR, "DKB500680.jpg"), None, False),
    "FIX-THERM01": (os.path.join(SCREEN_DIR, "screenshot-1797706516878-267.png"), (90, 0, 507, 413), False),
    "LR095544":  (os.path.join(SCREEN_DIR, "screenshot-1797706187291-259.png"), None, False),
    "LR020367":  (os.path.join(RAW_DIR, "LR020367.jpg"), None, False),
    "LR176860":  (os.path.join(RAW_DIR, "LR176860.jpg"), None, False),
    "LR078913D": (os.path.join(RAW_DIR, "DaycoKit.jpg"), None, False),
    "LR013164G": (os.path.join(RAW_DIR, "WaterPump.jpg"), None, False),
    "LR040738":  (os.path.join(SCREEN_DIR, "screenshot-1797706220102-260.png"), None, True),
    "LR032723":  (os.path.join(SCREEN_DIR, "screenshot-1797706241753-261.png"), None, False),
    "LR032107":  (os.path.join(RAW_DIR, "LR032107.jpg"), None, False),
    "ATD359":    (os.path.join(RAW_DIR, "WasherSet.jpg"), None, False),
    "RBJ500232": (os.path.join(RAW_DIR, "RBJ500232.jpg"), None, False),
    "LR075995HD": (os.path.join(RAW_DIR, "MeyleArm.jpg"), None, False),
    "LR073367":  (os.path.join(RAW_DIR, "BlackArm.jpg"), None, False),
    "LR051592":  (os.path.join(SCREEN_DIR, "screenshot-1797710635979-269.png"), None, False),
    "TVB500510": (os.path.join(RAW_DIR, "FrontPropshaft.jpg"), None, False),
    "LR037027":  (os.path.join(SCREEN_DIR, "screenshot-1797706256166-262.png"), (0, 0, 330, 150), False),
    "TWDWN20S":  (os.path.join(SCREEN_DIR, "screenshot-1797710673803-270.png"), None, False),
    "LR173842BX": (os.path.join(RAW_DIR, "WheelNutsBlack.jpg"), None, False),
    "FIXMUDFLAP4PC": (os.path.join(SCREEN_DIR, "screenshot-1797706306350-264.png"), (0, 0, 248, 274), False),
    "LR018346":  (os.path.join(RAW_DIR, "AntiRollBush.jpg"), None, False),
    "DAC50890051KIT": (os.path.join(SCREEN_DIR, "screenshot-1797706320293-265.png"), (0, 0, 360, 160), False),
    "LR014145":  (os.path.join(SCREEN_DIR, "screenshot-1797706552745-268.png"), None, False),
}


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for part, (src, box, dewm) in JOBS.items():
        if not os.path.exists(src):
            print("MISSING", part, src)
            continue
        bgr = load_crop(src, box)
        if dewm:
            bgr = clean_diagonal_stock_watermark(bgr)
        bgr = add_credit(bgr)
        save(bgr, part)


if __name__ == "__main__":
    main()
