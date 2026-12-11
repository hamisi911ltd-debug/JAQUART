import base64
import io
import os

from PIL import Image, ImageOps

ROOT = os.path.join(os.path.dirname(__file__), "..")
SRC = os.path.join(ROOT, "public", "jaquart-logo.png")

PUBLIC = os.path.join(ROOT, "public")
ASSETS = os.path.join(ROOT, "src", "assets")

im = Image.open(SRC).convert("RGB")

# The gear + parts icon badge, cropped out of the full banner logo (no text).
badge_crop = im.crop((0, 20, 395, 480))

# Pad to a square on a white canvas (matches the logo's own white background),
# with a little breathing room so the icon isn't flush with the edges.
def squared(img, pad_frac=0.06, bg=(255, 255, 255)):
    w, h = img.size
    side = max(w, h)
    pad = int(side * pad_frac)
    canvas_side = side + pad * 2
    canvas = Image.new("RGB", (canvas_side, canvas_side), bg)
    canvas.paste(img, ((canvas_side - w) // 2, (canvas_side - h) // 2))
    return canvas

badge_square = squared(badge_crop)

# --- App icons (maskable + any) ---
sizes = [72, 96, 128, 144, 152, 192, 384, 512]
for s in sizes:
    resized = badge_square.resize((s, s), Image.LANCZOS)
    resized.save(os.path.join(PUBLIC, f"icon-{s}x{s}.png"))

# --- Generic logo.png (used for favicon <link> and og:image) ---
badge_square.resize((512, 512), Image.LANCZOS).save(os.path.join(PUBLIC, "logo.png"))
badge_square.resize((1024, 1024), Image.LANCZOS).save(os.path.join(PUBLIC, "logo-large.png"))

# --- favicon.ico (multi-size) ---
ico_sizes = [16, 32, 48, 64]
badge_square.save(
    os.path.join(PUBLIC, "favicon.ico"),
    sizes=[(s, s) for s in ico_sizes],
)

# --- favicon.svg: wraps the raster badge so it still scales cleanly as "any" ---
small = badge_square.resize((256, 256), Image.LANCZOS)
buf = io.BytesIO()
small.save(buf, format="PNG")
b64 = base64.b64encode(buf.getvalue()).decode("ascii")
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
  <image href="data:image/png;base64,{b64}" width="256" height="256"/>
</svg>'''
with open(os.path.join(PUBLIC, "favicon.svg"), "w", encoding="utf-8") as f:
    f.write(svg)

# --- src/assets/logo-badge.png: the circular badge used in ShareProduct.tsx
# and receipt.ts watermarks (those draw/clip it into a circle themselves). ---
badge_square.resize((256, 256), Image.LANCZOS).save(os.path.join(ASSETS, "logo-badge.png"))

print("done")
