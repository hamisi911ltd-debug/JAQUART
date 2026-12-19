import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCREEN_DIR = r"C:\Users\USER\AppData\Local\Temp\claude-chrome-screenshots-vBApsO"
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


def shot(n):
    import glob
    return glob.glob(os.path.join(SCREEN_DIR, f"screenshot-*-{n}.png"))[0]


JOBS = {
    "LR010297":     (shot("271"), (0, 0, 357, 230)),
    "BMSE304106":   (shot("272"), (0, 270, 178, 385)),
    "DA1635RINGS":  (shot("273"), (0, 0, 357, 210)),
    "FIXOILJET30":  (shot("274"), (0, 0, 357, 150)),
    "CASTROLEDGE4L": (shot("275"), (0, 22, 357, 290)),
    "ENOCPROTEC4L": (shot("276"), (0, 0, 357, 300)),
    "LR032646":     (shot("277"), (0, 22, 357, 230)),
    "RPD000309":    (shot("278"), (0, 265, 178, 405)),
    "LR078650":     (shot("279"), (0, 22, 357, 200)),
    "FIXAIRPIPEKIT": (shot("280"), (0, 0, 357, 160)),
    "FIXAMKCOVER":  (shot("281"), (0, 22, 357, 290)),
    "LR056648":     (shot("283"), (0, 22, 357, 230)),
    "FIXARCHCOVERSET": (shot("286"), (0, 160, 357, 320)),
    "LR162961":     (shot("287"), (0, 0, 357, 300)),
    "LR052397":     (shot("289"), (0, 40, 357, 250)),
    "FIXHIBRAKELIGHT": (shot("290"), (0, 300, 178, 420)),
    "FQY500011":    (shot("292"), (0, 0, 357, 255)),
    "LR015457":     (shot("293"), (0, 280, 178, 380)),
    "FIXDOORLOCKACT": (shot("294"), (0, 0, 357, 255)),
    "LR013222":     (shot("296"), (0, 280, 178, 420)),
    "FIXHOODLETTER": (shot("297"), (0, 0, 357, 210)),
    "FIXD4EMBLEM":  (shot("298"), (0, 255, 178, 375)),
    "FIXGRILLEBADGE": (shot("299"), (0, 160, 357, 270)),
    "FIXFRONTGRILLE": (shot("300"), (0, 265, 178, 405)),
    "FIXSTEALTHLED": (shot("301"), (0, 22, 357, 230)),
    "FIXAUXBATTERY": (shot("302"), (0, 0, 357, 245)),
    "FIXARCHTRIMFL": (shot("303"), (90, 0, 490, 203)),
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
