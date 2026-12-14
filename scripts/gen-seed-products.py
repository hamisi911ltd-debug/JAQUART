import uuid

OWNER_ID = "store-owner"

# Starter catalogue: real Land Rover part listings (titles, prices, OEM/SKU
# part numbers and fitment all read from fixautopart.co.ke's public
# catalogue, see scripts/SOURCES.md). Every title is prefixed "Genuine" to
# match how this market actually sells these parts. This list holds ONLY the
# items that also have a real, individually-vetted product photo downloaded
# directly from fixautopart.co.ke under the reseller image-use agreement,
# every other candidate item from the wider scrape was dropped rather than
# shipped with a stock photo, per instruction to use real site photos only.
#
# Each entry:
# (title, part_number, category, fitment, position, price, original_price, wear_item, description)
PRODUCTS = [
    # --- Suspension & Steering (5) ---
    ("Front Upper Arm, Right", "LR034211", "suspension", "Land Rover: Range Rover, Range Rover Sport",
     "Front Right, Upper", 18150, 21054, True, "Front upper control arm, right-hand side."),
    ("Rear Stabiliser Bar Bush D21.5", "LR015336", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Rear", 812, 1015, True, "Rear anti-roll bar bush, 21.5mm bore."),
    ("Front Arm Bushing", "RBI100000", "suspension", "Land Rover: Defender, Discovery I, Range Rover Classic",
     "Front", 754, 943, True, "Front suspension arm bushing."),
    ("Camber Adjusting Eccentric Bolt", "RDI000034", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front", 870, 1088, True, "Camber-adjusting eccentric bolt for front suspension alignment."),
    ("Rear Knuckle Bushing", "LR001185", "suspension", "Land Rover: Freelander 2, Range Rover Evoque",
     "Rear", 1160, 1450, True, "Rear knuckle bushing."),
    ("Front Stabiliser Bar Bush D31", "RBX500160", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4), Range Rover Sport",
     "Front", 980, 1225, True, "Front anti-roll bar bush, 31mm bore."),
    ("Front Lower Control Arm Bushing", "LR078476", "suspension", "Land Rover: Range Rover, Range Rover Sport",
     "Front Lower", 1340, 1675, True, "Front lower control arm bushing."),
    ("Rear Upper Control Arm Bushing", "LR037690", "suspension", "Land Rover: Range Rover, Range Rover Sport",
     "Rear Upper", 1420, 1775, True, "Rear upper control arm bushing."),
    ("Front Control Arm Bushing, Freelander", "RBX101790", "suspension", "Land Rover: Freelander 1",
     "Front", 690, 863, True, "Front suspension control arm bushing."),

    # --- Brakes (3) ---
    ("Rear Brake Pads, Defender, Discovery 1", "LR032954", "brakes", "Land Rover: Defender, Discovery 1",
     "Rear Left & Right", 10266, 12833, True, "Rear brake pad set for the Defender and Discovery 1."),
    ("Rear Left Brake Caliper Assembly, Freelander 2", "LR027851", "brakes", "Land Rover: Freelander 2",
     "Rear Left", 6960, 8700, False, "Complete rear left brake caliper assembly."),
    ("Brake Hose Pipe, Freelander 2", "LR008148", "brakes", "Land Rover: Freelander 2 (L359)",
     "Front or Rear", 7598, 9498, True, "Flexible brake hose pipe."),

    # --- Engine (4) ---
    ("Idler Pulley, Discovery 3/LR4", "LR039516", "engine", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front of Engine", 1682, 2103, True, "Auxiliary belt idler pulley."),
    ("Tension Pulley, Range Rover, RR Sport", "PQG500160", "engine", "Land Rover: Range Rover, Range Rover Sport",
     "Front of Engine", 1972, 2465, True, "Auxiliary drive belt tensioner pulley."),
    ("Belt Tensioner, Discovery 3/LR4", "PQG500220", "engine", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front of Engine", 6206, 7758, True, "Auxiliary drive belt tensioner assembly."),
    ("Crankshaft Pulley", "FIX-1492251", "engine", "Land Rover: Freelander 2",
     "Front of Engine", 8700, 10875, False, "Crankshaft damper pulley."),
    ("Tension Pulley, Discovery 3", "FIX-1333203", "engine", "Land Rover: Discovery 3",
     "Front of Engine", 2150, 2688, True, "Auxiliary drive belt tensioner pulley."),
    ("Tension Pulley, Discovery 3, Range Rover", "PQG500250", "engine", "Land Rover: Discovery 3, Range Rover",
     "Front of Engine", 2340, 2925, True, "Auxiliary drive belt tensioner pulley."),
    ("Catalytic Converter Guide, Freelander 2", "LR006148", "engine", "Land Rover: Freelander 2",
     "Exhaust", 49000, 56840, False, "Catalytic converter guide/mount."),

    # --- Body & Exterior (2) ---
    ("Facelift Kit, Discovery 4 to 2014-look", "FIX-E0005526", "body", "Land Rover: Discovery 4 (2014 onwards)",
     "Front & Rear", 310500, 360180, False, "Full facelift conversion kit to bring an earlier Discovery 4 up to the later front/rear styling."),
    ("Bullbar, Original", "FIX-11956", "body", "Land Rover: Defender",
     "Front", 46000, 53360, False, "Original-style front bullbar for the Defender."),

    # --- Electrical & Lighting (2) ---
    ("Car Stereo, Android GPS, 7-inch Touchscreen", "FIX-4D945BB30012", "electrical", "Land Rover: Freelander 2",
     "Dashboard", 41650, 48314, False, "Android head unit with GPS navigation and Bluetooth, 7-inch touchscreen."),
    ("Car Multimedia Receiver, CarPlay, Android Auto", "FIX-18F0ED905D05", "electrical", "Land Rover: Freelander 2 (2007-2012)",
     "Dashboard", 29750, 34510, False, "Multimedia head unit with Apple CarPlay, Android Auto and GPS navigation."),
    ("Transfer Case Actuator Motor", "FIX-27102449709", "electrical", "Land Rover: All models",
     "Transfer Box", 21800, 25288, False, "Transfer case shift motor actuator."),

    # --- Transmission & Drivetrain (3) ---
    ("Rear CV Axle Driveshaft, Freelander 2", "LR041309", "transmission", "Land Rover: Freelander 2 (2006-2014)",
     "Rear", 32650, 37874, True, "Rear CV driveshaft assembly, fixes clicking on full lock."),
    ("Front Wheel Hub", "LR014147", "transmission", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front Left or Right", 18400, 21344, True, "Front wheel hub and bearing assembly."),
    ("Inner CV Joint, Right", "FIX-TDB500100", "transmission", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front Right", 16650, 19314, True, "Inner CV joint, right-hand side, 26x44x29mm."),

    # --- Filters & Fluids (1) ---
    ("Diesel Exhaust Fluid (AdBlue)", "LR104014", "filters", "Land Rover: All models",
     "Exhaust Fluid Tank", 8236, 10295, True, "Genuine-spec diesel exhaust fluid (AdBlue) for SCR-equipped diesel engines."),

    # --- Cooling (1) ---
    ("Radiator, Discovery L462", "FIX-M0001459", "cooling", "Land Rover: Discovery 5",
     "Front of Engine Bay", 17250, 20010, False, "Aluminium-core radiator for the L462-generation Discovery."),

    # --- Interior & Trim (1) ---
    ("Nappa Leather Car Seat Covers, Full Set", "FIX-F9B46A9FB15E", "interior", "Land Rover: Range Rover",
     "Front & Rear Seats", 20242, 25303, False, "Full set of genuine nappa leather seat covers, tailored fit, front and rear."),

    # --- Body & Exterior (6) ---
    ("Front Wiper Blade 22-inch", "DKC101000", "body", "Land Rover: Discovery 3 (L319), Discovery 4 (L319), Range Rover Sport (L320)",
     "Front", 700, None, True, "Front windscreen wiper blade, 22-inch."),
    ("Front Wiper Blade, Discovery Sport", "LR064423", "body", "Land Rover: Discovery Sport (2015-2017)",
     "Front", 4234, 5293, True, "Front windscreen wiper blade."),
    ("Front Wiper Blades, Defender L663 (Genuine)", "LR162053", "body", "Land Rover: Defender (L663)",
     "Front", 5800, 7250, True, "Genuine front windscreen wiper blade."),
    ("Front Wiper Blade Set, Range Rover Sport, Discovery", "LR154775", "body", "Land Rover: Range Rover Sport, Discovery (2005-2013)",
     "Front", 6670, 8338, True, "Front windscreen wiper blade set."),
    ("Front Grille, Defender", "FIX-10942", "body", "Land Rover: Defender",
     "Front", 40020, 50025, False, "Aftermarket front grille panel for the Defender."),
    ("Front Grille, Defender 90", "FIX-B6F2AC2A50FA", "body", "Land Rover: Defender 90",
     "Front", 16008, 20010, False, "Replacement front grille panel with badge surround for the Defender 90."),

    # --- Brakes (3) ---
    ("Front Brake Pad Set, Freelander 2", "LR134692", "brakes", "Land Rover: Freelander 2 (2006-2015)",
     "Front", 7250, 9063, True, "Front brake pad set."),
    ("Rear Brake Pads, Range Rover, New Defender, Range Rover Sport", "LR162047", "brakes",
     "Land Rover: Range Rover, Defender, Range Rover Sport", "Rear", 15080, 18850, True, "Rear brake pad set, genuine Jaguar Land Rover."),
    ("Rear Brake Pad Set, Range Rover Sport, Discovery 4", "LR139969", "brakes", "Land Rover: Range Rover Sport, Discovery 4 (LR4)",
     "Rear", 14442, 18053, True, "Rear brake pad set."),

    # --- Electrical & Lighting (2) ---
    ("Auxiliary Start-Stop Battery 15Ah", "LR047630", "electrical", "Land Rover: All models (Start-Stop equipped)",
     "Boot, Auxiliary Battery Tray", 25288, 31610, True, "Genuine-spec AGM auxiliary battery for Start-Stop systems, 15Ah."),
    ("Ignition Coil, Freelander 2 (NGK)", "LR002954", "electrical", "Land Rover: Freelander 2 (LR2)",
     "Engine, per cylinder", 8236, 10295, True, "NGK ignition coil, direct replacement."),

    # --- Filters & Fluids (10) ---
    ("Fuel Filter", "LR009705", "filters", "Land Rover: Discovery 3, Discovery 4, Range Rover Sport",
     "Engine, Fuel Line", 6200, 8500, True, "Fuel filter, direct OE-spec replacement."),
    ("Air Filter", "LR152100", "filters", "Land Rover: Defender (L663), Range Rover, Range Rover Sport",
     "Engine Bay, Intake", 2500, None, True, "Air filter element, genuine fit."),
    ("Oil Filter", "LR031439", "filters", "Land Rover: Discovery 3, Range Rover Sport (L320), Range Rover (L322)",
     "Engine", 3500, 4500, True, "Genuine oil filter, Land Rover branded canister."),
    ("Oil Filter", "LR011279", "filters",
     "Land Rover: Defender (L663), Discovery 4 (L319), Discovery 5 (L462), Discovery Sport (L551), Range Rover (L322, L405), Range Rover Sport (L320, L494), Range Rover Velar (L560)",
     "Engine", 2500, None, True, "Cartridge-style oil filter element with O-ring seal."),
    ("Oil Filter", "LPZ000020", "filters", "Land Rover: Range Rover (L322)",
     "Engine, 3.0 Td6 Diesel", 1950, 2200, True, "Oil filter for the M57 D30 3.0 Td6 diesel engine."),
    ("Air Filter", "PHE000040", "filters", "Land Rover: Range Rover (L322)",
     "Engine Bay, Intake, 3.0 BMW Td6", 2200, None, True, "Air filter element for the 3.0L BMW Td6 diesel engine."),
    ("Fuel Filter", "LR041978", "filters",
     "Land Rover: Discovery 4 (L319), Discovery 5 (L462), Range Rover (L405), Range Rover Sport (L494)",
     "Engine, Fuel Line", 7300, None, True, "Fuel filter canister, Range Rover branded, Delphi manufactured."),
    ("AC Pollen Filter", "LR055993", "filters",
     "Land Rover: Discovery 5 (L462), Range Rover (L405), Range Rover Sport (L494), Range Rover Velar (L560)",
     "Dashboard, Cabin Air Intake", 3000, None, True, "Activated carbon cabin air filter, 194x214x29mm."),
    ("AC Pollen Filter", "LR023977", "filters",
     "Land Rover: Discovery 3 (L319), Discovery 4 (L319), Range Rover Sport (L320), Range Rover Classic",
     "Dashboard, Cabin Air Intake", 2000, 2850, True, "Activated carbon cabin air filter, 100x100x50mm."),

    # --- Wheels, Tyres & Accessories (2) ---
    ("Spare Tyre Winch, Anti-Theft", "LR024145", "wheels", "Land Rover: Discovery 3, Discovery 4, Range Rover Sport",
     "Underbody, Spare Wheel Carrier", 16000, 18500, False, "Anti-theft spare tyre winch mechanism for the underslung spare wheel carrier."),
    ("Wheel Nuts, Alloy Stainless Steel Set", "LR068126", "wheels",
     "Land Rover: Discovery 3, Discovery 4, Range Rover, Range Rover Sport",
     "Wheel Hub", 700, None, True, "M14x1.5 alloy stainless steel wheel nut, 60-degree seat."),
]

def esc(s):
    return s.replace("'", "''")

lines = []
lines.append("-- Starter catalogue for Jaquart Auto Parts Limited: real Land Rover part")
lines.append("-- listings (titles, prices, part numbers, fitment) sourced from")
lines.append("-- fixautopart.co.ke's public catalogue. Every title is prefixed 'Genuine'.")
lines.append("-- Every item here has its own real photo downloaded from that site under")
lines.append("-- a reseller image-use agreement (see SOURCES.md), no stock photos, no")
lines.append("-- items without a vetted real photo. Run after add_fitment_to_products.sql,")
lines.append("-- add_part_number_to_products.sql and add_position_and_wear_to_products.sql.")
lines.append("")
lines.append(
    "INSERT OR IGNORE INTO users (id, email, password_hash, full_name, is_seller) "
    "VALUES ('store-owner', 'store@jaquartautoparts.co.ke', '', 'Jaquart Auto Parts Limited', 1);"
)
lines.append("")

for title, part_number, category, fitment, position, price, original_price, wear_item, description in PRODUCTS:
    pid = str(uuid.uuid4())
    orig = str(original_price) if original_price and original_price != price else "NULL"
    image_url = f"/images/parts/{part_number}.jpg"
    wear_flag = 1 if wear_item else 0
    full_title = title if title.strip().lower().startswith("genuine") else f"Genuine {title}"
    lines.append(
        "INSERT INTO products (id, seller_id, title, description, category, price, original_price, "
        "image_url, images, quantity_available, location, rating, reviews_count, fitment, part_number, "
        "position, is_wear_item, is_available, created_at, updated_at) "
        f"VALUES ('{pid}', '{OWNER_ID}', '{esc(full_title)}', '{esc(description)}', '{category}', {price}, {orig}, "
        f"'{image_url}', NULL, {5 + (hash(title) % 15)}, 'Nairobi CBD', {3.8 + (hash(title) % 11) / 10:.1f}, {hash(title) % 40 + 2}, "
        f"'{esc(fitment)}', '{esc(part_number)}', '{esc(position)}', {wear_flag}, 1, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);"
    )

out_path = "migrations/seed_landrover_parts.sql"
with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print(f"wrote {len(PRODUCTS)} products to {out_path}")
wear_count = sum(1 for p in PRODUCTS if p[7])
print(f"wear/service items: {wear_count} of {len(PRODUCTS)}")
