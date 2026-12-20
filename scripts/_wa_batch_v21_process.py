import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCREEN_DIR = r"C:\Users\USER\AppData\Local\Temp\claude-chrome-screenshots-vBApsO"
RAW_DIR = "scripts/_wa_batch_v21/raw"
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
    "PHE000112": (os.path.join(SCREEN_DIR, "screenshot-1797717470453-305.png"), (20, 0, 902, 468)),
    "LR023977": (os.path.join(RAW_DIR, "PollenFilter.jpg"), None),
    "LR134700": (os.path.join(RAW_DIR, "FrontBrakePad.jpg"), None),
    "SEM500070": (os.path.join(RAW_DIR, "FrontWearSensor.jpg"), None),
    "SOE000025": (os.path.join(RAW_DIR, "RearWearSensor.jpg"), None),
    "LR025946": (os.path.join(RAW_DIR, "FrontDisc.jpg"), None),
    "LR189034": (os.path.join(RAW_DIR, "RearDisc.jpg"), None),
}


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for part, (src, box) in JOBS.items():
        if not os.path.exists(src):
            print("MISSING", part, src)
            continue
        bgr = load_crop(src, box)
        bgr = add_credit(bgr)
        save(bgr, part)


if __name__ == "__main__":
    main()
