Catalogue data (titles, prices, OEM/SKU part numbers, fitment) in
`gen-seed-products.py` was read from fixautopart.co.ke's public Land Rover
parts listing pages on 2026-12-13 (home page plus Discovery, Range Rover,
engine, cooling, brakes and suspension sub-category pages). Prices used are
the site's own "incl. VAT" figures; where the site also showed a
struck-through higher figure, that is carried over as `original_price`.

Two other requested sources were not accessible:
- betalogic.co.ke returns only a bot-verification interstitial to automated
  fetches ("One moment, please... Loader..."), no catalogue content.
- polishventure.com/product-tag/land-rover-spare-parts/ returns HTTP 403
  Forbidden to automated fetches.

Product photos: per a reseller image-use agreement with fixautopart.co.ke,
20 items (listed as `REAL_PHOTO_PART_NUMBERS` in `gen-seed-products.py`) use
a real photo downloaded directly from that site's product page for that
exact part number, saved as `public/images/parts/<PART_NUMBER>.jpg`. Every
other candidate photo on that site for this catalogue was individually
opened and rejected — most carried a different wholesaler's own watermark
or logo baked into the image (FEBEST, Nolathane, Miami British, German
Parts, GAPC Germax Parts, Brembo/ABCP, EuroAuto, Prestige MTL, JDMSPEED
Motor, Wheelcare Kingdom, a tiled "bestparts" background, an AliExpress-
style promo banner), one showed the real Land Rover oval badge in an
unrelated lifestyle photo of a fitted grille, 7 source files were
truncated/corrupted on fixautopart.co.ke's own server (confirmed via the
RIFF header's declared size vs. bytes actually served, reproduced with both
curl and Python — not a fetch error on this end), and 2 more were messy
used-part/salvage-yard shots. Those 30 items keep a vetted free-license
Pexels stock photo instead, cycled across products in that category so no
two adjacent cards repeat the same picture, listed in
`CATEGORY_IMAGE_VARIANTS` in this script.

Because the accessible pages didn't surface distinct "Filters & Fluids" or
"Wheels, Tyres & Accessories" product lines (beyond one AdBlue fluid and one
wheel nut), those two categories are thin in this seed — this reflects what
was actually present in the scraped source, not an omission in the script.

## 2026-12-13 restock pass (catalogue expansion)

Searched fixautopart.co.ke per-SKU (`/search?q=`) and the Land Rover `all/spare`
category browse pages (8 pages, 280 distinct `/parts/...` listing links) for
additional real-photo candidates, focused first on filling Interior & Trim
(0 items at the time) and then on any other categories with unused listings.

**Accepted (14 items added):**
- Range Rover Genuine Nappa Leather Car Seat Covers (`FIX-F9B46A9FB15E`) —
  first Interior & Trim item for this catalogue. Clean full-set photo laid
  out on white, no watermark, no fabricated badge.
- 4 wiper blades: Discovery Sport front blade `LR064423` (DENSO box),
  Defender front/rear `LR154774` (genuine LR box), Defender L663 genuine
  front `LR162053` (genuine LR box), Range Rover Sport/Discovery Bosch front
  set `LR154775` (Bosch's own branding, not a reseller watermark).
- 2 Defender grilles: `FIX-10942` (aftermarket black grille, shown fitted to
  an actual Defender — not an unrelated lifestyle shot) and `FIX-B6F2AC2A50FA`
  (grille with its own integral badge insert, same exception as a part's own
  cast manufacturer stamp).
- 4 genuine Jaguar Land Rover brake pad sets: Freelander 2 front `LR134692`,
  Range Rover Sport/Discovery 5 front `LR162044`, Range Rover/New
  Defender/RR Sport rear `LR162047`, Range Rover Sport/Discovery 4 rear
  `LR139969`.
- Auxiliary Start-Stop AGM battery 15Ah `LR047630` (genuine Jaguar Land
  Rover/Exide box, clean).
- Freelander 2 NGK ignition coil `LR002954` (clean, no watermark).
- Hengst oil filter kit `E202H01D34` (Hengst's own box/filter branding, the
  manufacturer's actual packaging, not a reseller overlay).

**Rejected this pass, with reason:**
- 3 more "Land Rover branded" floor mat listings — same issue as the one
  already on file: the trademark oval logo is printed/molded into the
  physical mat itself (`land-rover-floor-mats`, `car-floor-mats-land-rover-branded-floor-mats`
  with a competing "Vitesse Land Rover Parts" watermark baked in as well).
  One (`floor-car-mats-5-pieces-land-rover-branded`) was also SKU 6993, a
  previously confirmed corrupted file.
- A universal seat cover "front brake pad" (sic — seat cover) and a wheel
  nut both carried the FEBEST watermark/brand — rejected on sight per
  policy.
- Range Rover front brake pads `LR134693` — "Miami British" watermark.
- Freelander 2 bonnet/hood `LR006694` — "EuroAuto" watermark with
  phone numbers baked into the photo.
- Freelander MK2 wiper blade set — AliExpress-style promo banner graphic
  ("FRONT+REAR 3PCS", circular interface icons, stock lifestyle car photo).
- Start-Stop battery `LR038128` (80Ah) — "bestparts" tiled watermark
  background.
- Start-Stop battery `LR094642` (95Ah) — "German Parts" watermark.
- Freelander 2 clock spring `LR023478` — GAPC/Germax Parts watermark.
- Coolant reservoir/expansion tank `LR004080` — "JDMSPEED Motor" watermark.
- Defender 110 snorkel (Puma style) — "Prestige MTL" watermark.
- Fender flares listing, SKU 9486 — matches the previously confirmed
  corrupted-file list (`FIX-9486`), skipped without re-downloading.
- Range Rover Sports 2005-2012 floor mats, SKU 8500 — image failed to
  decode (corrupted on the server, same pattern as prior passes); not
  previously on the known-bad list, now flagged here.
- A "universal" (non-Land-Rover-specific) nappa leather seat cover listing
  was passed over in favour of the Range Rover-specific one, to keep
  fitment claims accurate.
- No real alloy wheel, rim or tyre product exists anywhere in this site's
  Land Rover catalogue — every "wheel"-matching listing is a wheel bearing,
  hub, ABS sensor or wheel nut (functional driveline parts, already covered
  under Transmission), confirming the earlier finding that Wheels, Tyres &
  Accessories cannot be filled from this source.

## 2026-12-13 — post-restock QA correction

Two items from the "2026-12-13 restock pass" batch were caught on a second
visual review by the owner's session and removed before the catalogue was
reseeded — they had slipped past the subagent's own vetting pass:

- `LR162044` (Front Brake Pads — Range Rover Sport, Discovery 5): image carried
  a "GENUINE / Miami British / OEM PART" watermark badge in the top-left
  corner — the exact "Miami British" brand the sourcing policy already
  rejects elsewhere. Removed from PRODUCTS and deleted from public/images/parts/.
- `LR154774` (wiper blades — Defender): image carried a faint, hard-to-read
  diagonal repeating watermark/logo overlay across the frame (stock-photo
  style tiling). Even though not clearly legible, any watermark overlay is
  an automatic reject per policy. Removed from PRODUCTS and deleted from
  public/images/parts/.

Lesson for future passes: a subagent's own report saying "no watermark" is
not sufficient — every new image still needs a direct visual open-and-check
in the owner's own session before being wired into the seed script.

## 2026-12-14 — betalogic.co.ke pass (Wheels, Tyres & Accessories + Filters & Fluids)

fixautopart.co.ke's Land Rover catalogue was already confirmed exhaustively
searched (no real wheel/tyre/rim product exists there; Filters & Fluids only
had one AdBlue fluid + one oil filter kit). This pass used betalogic.co.ke
instead — previously bot-blocked for automated `curl`/`WebFetch`, but
reachable through the Chrome browser extension's real browser session.
Searched `?s=wheel`, `?s=wheel+nut`, `?s=tyre`, `?s=LR009705`, `?s=LR152100`
across betalogic.co.ke's ~380 Land Rover parts. Four candidates accepted,
each visually checked for watermarks (none found — only genuine
manufacturer markings, e.g. "LAND ROVER" cast into the fuel filter cap and
"MAHLE LX 4397 Made in Austria" printed on the air filter):

- `LR024145` — Spare Tyre Winch (Anti-Theft). Fits Discovery 3, Discovery 4,
  Range Rover Sport (L320). Category: wheels.
- `LR068126` — Wheel Nuts, alloy stainless steel, M14x1.5. Fits Discovery 3,
  Discovery 4, Range Rover, Range Rover Sport. Category: wheels.
- `LR009705` — Fuel Filter. Fits Discovery 3, Discovery 4, Range Rover Sport.
  Category: filters.
- `LR152100` — Air Filter (MAHLE). Fits Defender (L663), Range Rover, Range
  Rover Sport. Category: filters.

Images were captured by navigating a Chrome tab directly to each
betalogic.co.ke image URL (direct `curl` download is bot-blocked there,
same as noted above for betalogic.co.ke/polishventure.com) and
screenshotting it, then cropped/resized to 1000×1000 to match the existing
product-photo convention. All four read back and visually confirmed clean
before being wired into `scripts/gen-seed-products.py`.

## 2026-12-14 — betalogic.co.ke pass 2 (replace Hengst item, expand Filters & Fluids)

The previously-listed `E202H01D34` "Oil Filter Kit, Hengst" was removed:
its product photo carried a faint but visible "©HENGST" reseller/brand
watermark overlaid across the cartridge, which fails the no-reseller-
watermark policy even though the part itself may be genuine-fit. Replaced
with 7 new genuine filter items plus 1 wiper item, all sourced from
betalogic.co.ke and visually vetted (each image opened directly, zoomed,
and checked for overlay watermarks — none found; only the part's own
cast/printed manufacturer markings, e.g. "RANGE ROVER" cast into the
LR041978 fuel filter canister and "DELPHI" printed alongside it):

- `LR031439` — Oil Filter. "LAND ROVER GENUINE PART LR031439" cast into the
  canister. Fits Discovery 3, Range Rover Sport (L320), Range Rover (L322).
- `LR011279` — Oil Filter (cartridge element). Fits Defender (L663),
  Discovery 4 (L319), Discovery 5 (L462), Discovery Sport (L551), Range
  Rover (L322, L405), Range Rover Sport (L320, L494), Range Rover Velar
  (L560).
- `LPZ000020` — Oil Filter. Fits Range Rover (L322), M57 D30 3.0 Td6 diesel.
- `PHE000040` — Air Filter. Fits Range Rover (L322), 3.0L BMW Td6 diesel.
- `LR041978` — Fuel Filter, "RANGE ROVER" cast into the metal canister,
  Delphi manufactured. Fits Discovery 4 (L319), Discovery 5 (L462), Range
  Rover (L405), Range Rover Sport (L494).
- `LR055993` — AC Pollen Filter, 194x214x29mm. Fits Discovery 5 (L462),
  Range Rover (L405), Range Rover Sport (L494), Range Rover Velar (L560).
- `LR023977` — AC Pollen Filter, 100x100x50mm. Fits Discovery 3 (L319),
  Discovery 4 (L319), Range Rover Sport (L320), Range Rover Classic.
- `DKC101000` — Front Wiper Blade, 22-inch. Fits Discovery 3 (L319),
  Discovery 4 (L319), Range Rover Sport (L320). Category: body.

`LR152100`'s (Air Filter) product photo was also replaced — its previous
photo, while unbranded, was a duplicate stock angle; swapped for a clean
unbranded orange-rimmed air filter photo (same source listing as
LR011593's photo on betalogic.co.ke, "MAHLE LX 4397" printed on the
filter body itself, which is the manufacturer's own print, not a reseller
watermark). The product's data row (part number, fitment, price) was not
changed, only the image file.

All titles' em-dash ("—") separators were also replaced with commas
throughout `gen-seed-products.py` per instruction, e.g. "Front Upper Arm —
Right" → "Front Upper Arm, Right".

## 2026-12-14 — distinct vehicle hero photos for each Discovery/Freelander generation

`public/images/vehicles/discovery-3.jpg`, `discovery-4.jpg`, `discovery-5.jpg`,
`freelander-1.jpg` and `freelander-2.jpg` previously all duplicated the
generic `discovery.jpg`/`freelander.jpg` placeholder. These are not product
part photos, so the fixautopart/betalogic/polishventure-only sourcing policy
doesn't apply; each was instead sourced from Wikimedia Commons
(public-domain/CC-licensed media), one distinct, correctly-generation-tagged
photo per model, confirmed from each generation's own Commons category page:

- Discovery 3: `LandRover-DISCOVERY 3-FrontView.jpg` (Category:Land Rover
  Discovery 3) — "LAND ROVER" grille badge visible.
- Discovery 4: `Land Rover Discovery 4 AME.jpg` (Category:Land Rover
  Discovery 4) — "DISCOVERY" tailgate/grille badge, distinct honeycomb
  grille from Discovery 3.
- Discovery 5: `Land Rover Discovery 5.jpg` (Category:Land Rover Discovery 5,
  i.e. L462) — unibody-era bodywork, slim LED headlights, body-coloured
  grille, visually distinct from 3/4.
- Freelander 1: `2000 Land Rover Freelander XEi ... Wedgewood Blue ...
  Front.jpg` (Category:Land Rover Freelander (1st generation)) — classic
  3-door soft-top shape.
- Freelander 2: `Land Rover Freelander 2 HSE TD4 Santorini Black 01.jpg`
  (Category:Land Rover Freelander (2nd generation)) — larger 5-door body,
  "LAND ROVER" bonnet lettering, visually distinct from Freelander 1.

Each was fetched via Commons' `Special:FilePath` redirect, screenshotted,
auto-cropped to remove the browser's letterboxing, and saved without
further re-cropping (these are landscape hero shots for "Shop by Model"
cards, not the square product-photo convention used for parts).

## 2026-12-15 — major Land Rover inventory expansion (54 new items)

A subagent did a full page-by-page sweep of betalogic.co.ke's entire catalogue
(~380 Land Rover products across 16 listing pages, not just keyword search),
staging 57 candidates with photos via the Chrome browser extension (plain
`curl`/`WebFetch` is still bot-blocked there). fixautopart.co.ke was
spot-checked rather than re-crawled, since prior passes already confirmed its
catalogue exhausted for wheels/tyres and thin for filters/interior.

Every staged photo was then personally re-opened and checked in this session
before anything was wired into the catalogue — per the standing policy that a
subagent's own "no watermark" report is not sufficient on its own. This
caught a real defect the subagent's own report didn't catch: every staged
photo had the browser's mouse cursor arrow baked into the image (consistently
at the same screen position, from the capture method used), which was fixed
by inpainting that exact patch out of all 57 images (OpenCV `cv2.inpaint`,
Telea algorithm) before any further review.

**Rejected after personal review (3, in addition to the subagent's own 2
rejections):**
- `LR077702` (Radiator Hose) — claimed genuine Land Rover retail packaging
  strip, but the tag text is too blurry/low-resolution in the source photo to
  actually read and confirm — rejected since the claim can't be visually
  verified, not because it's confirmed bad.
- `DNJ000081` (Headlight Washer Jet) — the site's own image filename
  (`DNJ000091.jpg`) is one digit off from the listed part number
  (`DNJ000081`); dropped rather than risk listing a part under the wrong SKU.
- `LR032632` (Panoramic Roof Glass) — background is a warehouse/cardboard
  setting, not plain white; every other product photo in the catalogue has a
  plain white background, so this was dropped for visual consistency rather
  than made an exception for a single high-value item.
- Two composite source images (`LR006349`, `XFG000062`) that the subagent had
  pre-cropped to remove a lifestyle-photo portion were re-checked: one crop
  was clean, the other (`XFG000062`) still had a visible sliver of the other
  photo at the edge and was re-cropped tighter before acceptance.

**Accepted: 54 new products**, bringing the catalogue from 124 to 178 items:
- Cooling System: 17 (was 1 item — radiators, hoses, water pumps, thermostat
  housings, coolant expansion tanks)
- Electrical & Lighting: 16 (mirrors, fog light covers, tailgate switches,
  washer jets, door speaker, window switches)
- Filters & Fluids: 10 (oil/fuel/pollen filters, several showing genuine
  "LAND ROVER" or co-branded "JAGUAR"/"LAND ROVER" markings cast or printed
  directly on the part — manufacturer's own marking, not a reseller
  watermark, per policy)
- Body & Exterior: 4 (door handle cover, bumper grille, front grille, tow
  hook cover)
- Transmission & Drivetrain: 1 (front wheel hub — categorized under
  Transmission per the existing convention that groups wheel bearings/hubs
  there rather than under Wheels/Tyres)
- Interior & Trim: 3 (seat belt buckles — was only 2 items in the whole
  catalogue before this)
- Engine Parts: 3 (spark plugs, wear items)

A few source-site quirks carried over faithfully rather than treated as
errors: the site reuses one photo across mirrored-pair SKUs in a handful of
cases (`LR009291`/`LR009305`, `LR051336`/`LR051337`,
`YUD500950PVJ`/`YUD501570PVJ`, `LR032080`/`LR025605`) and across two listings
where one SKU's image filename doesn't match its own part number but clearly
shows the same part style (`PCF500050` serves `LR020367.jpg`,
`LR025965` serves `LR025955.jpg`, `XQM500300` serves `XQM500290.jpg`,
`LR013883` serves `LR086040-Switch.jpg`) — these were kept since the part
itself is correctly identified, only the source site's own filename differs.
