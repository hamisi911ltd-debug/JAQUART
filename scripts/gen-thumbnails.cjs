// Generates the <sku>-400.jpg card-size twin for every full-resolution photo
// in public/images/parts/ that doesn't already have one. Runs automatically
// before every build (see package.json's "prebuild" script) so a newly added
// product photo always gets its thumbnail, even if nobody remembers to run
// this by hand - src/lib/imageUrl.ts always points card-size requests at the
// -400 file, so a missing one would otherwise make that product's photo fail
// to load anywhere it's shown at card size.
const sharp = require("sharp");
const fs = require("fs");
const path = require("path");

const dir = path.join(__dirname, "..", "public", "images", "parts");

async function main() {
  const files = fs
    .readdirSync(dir)
    .filter((f) => /\.(jpe?g|png|webp)$/i.test(f) && !/-400\.\w+$/i.test(f));

  let made = 0;
  for (const f of files) {
    const ext = path.extname(f);
    const base = f.slice(0, -ext.length);
    const outPath = path.join(dir, `${base}-400${ext}`);
    if (fs.existsSync(outPath)) continue;
    await sharp(path.join(dir, f))
      .resize({ width: 400, withoutEnlargement: true })
      .jpeg({ quality: 72 })
      .toFile(outPath);
    made++;
  }
  if (made > 0) console.log(`gen-thumbnails: made ${made} new -400 thumbnail(s)`);
}

main().catch((err) => {
  console.error("gen-thumbnails failed:", err);
  process.exit(1);
});
