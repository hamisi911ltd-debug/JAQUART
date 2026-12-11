import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = "public/images/parts"
os.makedirs(OUT_DIR, exist_ok=True)

SIZE = 900

NAVY = (16, 42, 74)
NAVY_DARK = (8, 22, 42)
RED = (227, 30, 36)
GREEN = (18, 77, 56)
WHITE = (255, 255, 255)

FONT_PATHS = [
    "C:/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/segoeuib.ttf",
]

def load_font(size):
    for p in FONT_PATHS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def gradient_bg(w, h, top, bottom):
    img = Image.new("RGB", (w, h), top)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        draw.line([(0, y), (w, y)], fill=(r, g, b))
    return img

def gear(draw, cx, cy, r_outer, r_inner, teeth, fill, rotate=0, bg=NAVY):
    pts = []
    n = teeth * 2
    tooth_r = r_outer
    base_r = r_outer * 0.74
    for i in range(n):
        ang = (2 * math.pi * i / n) + rotate
        r = tooth_r if i % 2 == 0 else base_r
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=fill)
    hole_r = base_r * 0.45
    draw.ellipse([cx - hole_r, cy - hole_r, cx + hole_r, cy + hole_r], fill=bg)

def ring(draw, cx, cy, r, width, fill):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=fill, width=width)

def disc_icon(draw, cx, cy, s, accent):
    r = s * 0.30
    ring(draw, cx, cy, r, int(s * 0.03), WHITE)
    for i in range(8):
        ang = 2 * math.pi * i / 8
        x1 = cx + (r * 0.55) * math.cos(ang)
        y1 = cy + (r * 0.55) * math.sin(ang)
        draw.ellipse([x1 - 6, y1 - 6, x1 + 6, y1 + 6], fill=WHITE)
    draw.ellipse([cx - r * 0.25, cy - r * 0.25, cx + r * 0.25, cy + r * 0.25], outline=accent, width=int(s * 0.015))

def battery_icon(draw, cx, cy, s):
    w, h = s * 0.55, s * 0.36
    x0, y0 = cx - w / 2, cy - h / 2
    draw.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=10, outline=WHITE, width=8)
    draw.rectangle([x0 + w * 0.12, y0 - 14, x0 + w * 0.3, y0], fill=WHITE)
    draw.rectangle([x0 + w * 0.7, y0 - 14, x0 + w * 0.88, y0], fill=WHITE)
    draw.line([x0 + w * 0.3, y0 + h / 2, x0 + w * 0.7, y0 + h / 2], fill=WHITE, width=8)
    draw.line([x0 + w * 0.5, y0 + h * 0.25, x0 + w * 0.5, y0 + h * 0.75], fill=WHITE, width=8)

def radiator_icon(draw, cx, cy, s):
    w, h = s * 0.5, s * 0.38
    x0, y0 = cx - w / 2, cy - h / 2
    draw.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=8, outline=WHITE, width=8)
    cols = 7
    for i in range(1, cols):
        x = x0 + w * i / cols
        draw.line([x, y0 + 6, x, y0 + h - 6], fill=WHITE, width=4)

def gearbox_icon(draw, cx, cy, s, accent):
    gear(draw, cx - s * 0.12, cy, s * 0.18, s * 0.1, 8, WHITE)
    gear(draw, cx + s * 0.16, cy - s * 0.08, s * 0.12, s * 0.065, 7, accent)

def panel_icon(draw, cx, cy, s):
    w, h = s * 0.46, s * 0.5
    x0, y0 = cx - w / 2, cy - h / 2
    draw.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=20, outline=WHITE, width=8)
    draw.line([x0 + w * 0.2, y0 + h * 0.3, x0 + w * 0.8, y0 + h * 0.3], fill=WHITE, width=6)
    draw.ellipse([x0 + w * 0.35, y0 + h * 0.5, x0 + w * 0.65, y0 + h * 0.8], outline=WHITE, width=6)

def seat_icon(draw, cx, cy, s):
    w, h = s * 0.4, s * 0.46
    x0, y0 = cx - w / 2, cy - h / 2
    draw.rounded_rectangle([x0, y0, x0 + w, y0 + h * 0.55], radius=16, outline=WHITE, width=8)
    draw.rounded_rectangle([x0 - w * 0.05, y0 + h * 0.5, x0 + w * 1.05, y0 + h], radius=16, outline=WHITE, width=8)

def wheel_icon(draw, cx, cy, s, accent):
    r = s * 0.3
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=10)
    draw.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], outline=accent, width=6)
    for i in range(5):
        ang = 2 * math.pi * i / 5 - math.pi / 2
        x1 = cx + (r * 0.1) * math.cos(ang)
        y1 = cy + (r * 0.1) * math.sin(ang)
        x2 = cx + (r * 0.52) * math.cos(ang)
        y2 = cy + (r * 0.52) * math.sin(ang)
        draw.line([x1, y1, x2, y2], fill=WHITE, width=8)
    draw.ellipse([cx - r * 0.12, cy - r * 0.12, cx + r * 0.12, cy + r * 0.12], fill=WHITE)

CATEGORIES = [
    ("engine", "ENGINE PARTS", lambda d, cx, cy, s, a: gear(d, cx, cy, s * 0.3, s * 0.17, 10, WHITE)),
    ("suspension", "SUSPENSION", lambda d, cx, cy, s, a: (
        [d.line([(cx, cy - s * 0.32 + i * (s * 0.06)), (cx + (s * 0.13 if i % 2 == 0 else -s * 0.13), cy - s * 0.32 + (i + 1) * (s * 0.06))], fill=WHITE, width=10) for i in range(11)]
    )),
    ("brakes", "BRAKES", lambda d, cx, cy, s, a: disc_icon(d, cx, cy, s, a)),
    ("filters", "FILTERS & FLUIDS", lambda d, cx, cy, s, a: (
        d.rounded_rectangle([cx - s * 0.14, cy - s * 0.28, cx + s * 0.14, cy + s * 0.22], radius=18, outline=WHITE, width=9),
        d.polygon([(cx - s * 0.14, cy - s * 0.28), (cx, cy - s * 0.38), (cx + s * 0.14, cy - s * 0.28)], outline=WHITE, width=9),
    )),
    ("electrical", "ELECTRICAL", lambda d, cx, cy, s, a: battery_icon(d, cx, cy, s)),
    ("cooling", "COOLING SYSTEM", lambda d, cx, cy, s, a: radiator_icon(d, cx, cy, s)),
    ("transmission", "TRANSMISSION", lambda d, cx, cy, s, a: gearbox_icon(d, cx, cy, s, a)),
    ("body", "BODY & EXTERIOR", lambda d, cx, cy, s, a: panel_icon(d, cx, cy, s)),
    ("interior", "INTERIOR & TRIM", lambda d, cx, cy, s, a: seat_icon(d, cx, cy, s)),
    ("wheels", "WHEELS & TYRES", lambda d, cx, cy, s, a: wheel_icon(d, cx, cy, s, a)),
]

for slug, label, draw_icon in CATEGORIES:
    img = gradient_bg(SIZE, SIZE, NAVY, NAVY_DARK)
    draw = ImageDraw.Draw(img)

    # subtle diagonal accent stripes bottom-right (Land Rover green + red)
    stripe_w = 70
    for i, color in enumerate([GREEN, RED]):
        offset = SIZE - 40 - i * (stripe_w + 14)
        draw.polygon(
            [(offset, SIZE), (offset + stripe_w, SIZE), (offset + stripe_w + 220, SIZE - 420), (offset + 220, SIZE - 420)],
            fill=color,
        )
    # center icon medallion
    cx, cy = SIZE * 0.5, SIZE * 0.42
    medallion_r = SIZE * 0.26
    draw.ellipse(
        [cx - medallion_r, cy - medallion_r, cx + medallion_r, cy + medallion_r],
        outline=RED, width=10,
    )
    draw_icon(draw, cx, cy, SIZE, RED)

    # brand wordmark
    font_brand = load_font(40)
    draw.text((SIZE * 0.5, SIZE * 0.08), "JAQUART AUTO PARTS", font=font_brand, fill=WHITE, anchor="mm")

    # category label
    font_label = load_font(54)
    draw.text((SIZE * 0.5, SIZE * 0.82), label, font=font_label, fill=WHITE, anchor="mm")
    font_sub = load_font(28)
    draw.text((SIZE * 0.5, SIZE * 0.89), "GENUINE LAND ROVER SPARES", font=font_sub, fill=(200, 210, 220), anchor="mm")

    out_path = os.path.join(OUT_DIR, f"{slug}.jpg")
    img.convert("RGB").save(out_path, quality=88)
    print(f"wrote {out_path}")
