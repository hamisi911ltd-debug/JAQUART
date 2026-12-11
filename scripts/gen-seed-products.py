import uuid

OWNER_ID = "store-owner"

# (title, category, fitment, price, original_price, description)
PRODUCTS = [
    # --- Engine ---
    ("Engine Oil Filter – OEM LR020165", "engine", "Discovery, Discovery Sport, Range Rover Evoque",
     1850, 2300, "Genuine-spec engine oil filter for 2.0L diesel/petrol engines. Replace every oil service for clean, long engine life."),
    ("Air Filter Element – LR018199", "engine", "Range Rover, Range Rover Sport",
     3200, None, "High-flow panel air filter for 3.0L/5.0L engines. Keeps dust and debris out of the intake on rough Kenyan roads."),
    ("Timing Chain Kit – Td4/Td6", "engine", "Discovery Sport, Range Rover Evoque, Range Rover Velar",
     42000, 52000, "Complete timing chain kit with tensioner and guides for the Ingenium diesel engine. Fitting recommended by a qualified mechanic."),
    ("Fuel Injector – Diesel Common Rail", "engine", "Discovery, Range Rover Sport, Defender",
     18500, None, "Reconditioned common-rail diesel injector, tested and calibrated. Fits 3.0L SDV6 engines."),
    ("Glow Plug Set (4pc) – Diesel", "engine", "Discovery Sport, Range Rover Evoque, Freelander",
     6400, None, "Set of 4 genuine-spec glow plugs for reliable cold starts on 2.0L and 2.2L diesel engines."),
    ("Engine Mount – Front", "engine", "Range Rover Sport, Discovery",
     8900, None, "Hydraulic front engine mount. Replace if you feel excess vibration at idle or a clunk on gear changes."),
    ("Turbocharger – Reconditioned", "engine", "Discovery, Range Rover Sport",
     68000, 85000, "Reconditioned turbocharger unit for the 3.0L SDV6 diesel, tested to OEM boost specification."),

    # --- Suspension & Steering ---
    ("Air Suspension Compressor", "suspension", "Range Rover, Range Rover Sport, Discovery",
     32000, 39000, "Air suspension compressor pump for self-levelling air suspension. Fixes sagging rear ride height and compressor fault codes."),
    ("Front Air Spring (Air Bag)", "suspension", "Range Rover, Range Rover Sport",
     24500, None, "Front air suspension spring/bag, direct OEM-fit replacement for a leaking or collapsed air strut."),
    ("Coil Spring Set – Rear (Pair)", "suspension", "Discovery Sport, Range Rover Evoque, Freelander",
     14200, None, "Pair of rear coil springs for models with conventional (non-air) suspension."),
    ("Front Shock Absorber", "suspension", "Defender, Discovery",
     11800, 14500, "Heavy-duty front gas shock absorber built for off-road use and rough terrain."),
    ("Control Arm – Front Lower", "suspension", "Range Rover Evoque, Discovery Sport, Freelander",
     9600, None, "Front lower control arm with bushes and ball joint, OEM-fit."),
    ("Track Rod End", "suspension", "All models",
     3100, None, "Steering track rod end. A worn track rod end causes vague steering and uneven tyre wear — replace in pairs."),
    ("Anti-Roll Bar Link – Front", "suspension", "Discovery, Range Rover Sport",
     2800, None, "Front stabiliser/anti-roll bar drop link. Common source of a clunking noise over bumps."),
    ("Power Steering Pump", "suspension", "Freelander, Discovery Sport",
     15400, None, "Hydraulic power steering pump, OEM-fit replacement for whining or heavy steering."),

    # --- Brakes ---
    ("Front Brake Pads – LR051626", "brakes", "Discovery Sport, Range Rover Evoque",
     6200, 7500, "Genuine-spec front brake pad set with wear sensor. Quiet, low-dust compound."),
    ("Front Brake Discs (Pair) – Drilled & Grooved", "brakes", "Range Rover Sport, Discovery",
     18900, 23000, "Pair of drilled and grooved front brake discs for better heat dissipation and bite."),
    ("Rear Brake Pads", "brakes", "Range Rover, Range Rover Sport",
     5800, None, "Rear brake pad set, OEM-fit, including sensor where applicable."),
    ("Rear Brake Discs (Pair)", "brakes", "Freelander, Discovery Sport",
     12400, None, "Pair of solid rear brake discs, direct replacement for worn or warped discs."),
    ("Brake Caliper – Front Left", "brakes", "Defender, Discovery",
     16800, None, "Reconditioned front brake caliper, pressure-tested, includes seals and pins."),
    ("Brake Fluid DOT 4 (1L)", "brakes", "All models",
     1450, None, "DOT 4 brake fluid, 1 litre. Change every 2 years regardless of mileage for consistent brake feel."),
    ("Handbrake Shoe Kit", "brakes", "Range Rover Sport, Discovery",
     4600, None, "Handbrake shoe kit for the drum-in-disc parking brake mechanism."),

    # --- Filters & Fluids ---
    ("Oil Filter – Petrol V6/V8", "filters", "Range Rover, Range Rover Sport",
     2100, None, "Spin-on oil filter for petrol V6 and V8 engines."),
    ("Cabin Pollen Filter (Carbon)", "filters", "Discovery Sport, Range Rover Evoque, Range Rover Velar",
     2650, None, "Activated carbon cabin air filter — traps dust, pollen and odours from the cabin blower."),
    ("Fuel Filter – Diesel", "filters", "Discovery, Defender",
     3400, None, "Diesel fuel filter with integrated water separator. Replace per service schedule to protect injectors."),
    ("Transmission Oil Filter Kit", "filters", "Range Rover Sport, Discovery",
     7200, None, "Automatic transmission filter and gasket kit for scheduled transmission service."),
    ("Engine Coolant – OAT (5L)", "filters", "All models",
     3300, None, "Long-life OAT coolant, pre-mixed, 5 litres. Correct spec for Land Rover aluminium engines."),
    ("Automatic Transmission Fluid (1L)", "filters", "Range Rover, Range Rover Sport, Discovery",
     2900, None, "Genuine-spec ATF for ZF 8-speed automatic transmissions."),

    # --- Electrical & Lighting ---
    ("Battery – AGM Start-Stop 90Ah", "electrical", "Range Rover Evoque, Discovery Sport, Range Rover Velar",
     22500, 27000, "AGM start-stop battery, 90Ah, required for models with stop-start fuel saving technology."),
    ("Xenon Headlight Bulb (D3S)", "electrical", "Range Rover, Range Rover Sport",
     4800, None, "Genuine-spec D3S xenon HID bulb for the headlight unit."),
    ("LED Tail Light Assembly – Left", "electrical", "Range Rover Evoque, Discovery Sport",
     16500, None, "Complete left rear LED tail light cluster, direct plug-in fit."),
    ("Alternator – Reconditioned", "electrical", "Discovery, Freelander",
     19800, 24000, "Reconditioned alternator, load-tested to OEM output rating."),
    ("Mass Air Flow (MAF) Sensor", "electrical", "Discovery Sport, Range Rover Evoque",
     8700, None, "MAF sensor — a common cause of rough idle and loss of power when faulty."),
    ("Wheel Speed (ABS) Sensor – Front", "electrical", "Range Rover Sport, Discovery",
     5200, None, "Front ABS wheel speed sensor, fixes ABS/traction control warning lights."),
    ("Ignition Coil Pack", "electrical", "Range Rover, Freelander",
     4100, None, "Ignition coil pack for petrol engines — replace in sets if you have a persistent misfire code."),
    ("Starter Motor", "electrical", "Discovery, Defender",
     23500, None, "Reconditioned starter motor, OEM-fit, bench-tested before dispatch."),

    # --- Cooling System ---
    ("Radiator – Aluminium Core", "cooling", "Range Rover Sport, Discovery",
     26500, 32000, "Full aluminium-core radiator, direct replacement for leaks or overheating."),
    ("Water Pump – Diesel Engine", "cooling", "Discovery Sport, Range Rover Evoque, Freelander",
     9800, None, "Water pump with gasket for 2.0L/2.2L diesel engines. A common overheating culprit at higher mileage."),
    ("Cooling Fan Assembly", "cooling", "Range Rover, Discovery",
     18200, None, "Electric cooling fan assembly with shroud, OEM-fit."),
    ("Thermostat with Housing", "cooling", "Range Rover Sport, Range Rover Velar",
     6700, None, "Thermostat and housing unit — replace if the engine runs hot or takes long to warm up."),
    ("Radiator Hose – Upper", "cooling", "All models",
     3900, None, "Reinforced upper radiator coolant hose, OEM-fit."),
    ("Intercooler", "cooling", "Discovery, Range Rover Sport",
     34500, None, "Turbo intercooler for diesel engines, restores full boost cooling after a crack or leak."),

    # --- Transmission & Drivetrain ---
    ("Clutch Kit (3-Piece)", "transmission", "Freelander, Defender",
     28500, 34000, "Complete clutch kit — disc, pressure plate and release bearing — for manual gearboxes."),
    ("Propshaft – Rear", "transmission", "Discovery, Range Rover Sport",
     45000, None, "Rear propshaft assembly with universal joints, OEM-fit for 4x4 drivetrain."),
    ("CV Joint & Driveshaft – Front", "transmission", "Discovery Sport, Range Rover Evoque, Freelander",
     12600, None, "Front driveshaft with CV joint, fixes clicking noise on full steering lock."),
    ("Differential Oil (Rear, 1L)", "transmission", "All models",
     2400, None, "Gear oil for the rear differential, correct viscosity for Land Rover 4x4 axles."),
    ("Transfer Case Motor", "transmission", "Range Rover, Range Rover Sport",
     21000, None, "Transfer case shift motor for 2-speed transfer box (high/low range) actuation."),
    ("Wheel Bearing Kit – Front", "transmission", "Range Rover Sport, Discovery, Defender",
     9400, None, "Front wheel bearing and hub kit, OEM-fit — fixes a rumbling noise that changes with speed."),

    # --- Body & Exterior ---
    ("Front Bumper – Primed", "body", "Range Rover Evoque, Discovery Sport",
     38000, 46000, "Primed front bumper cover, ready for paint, OEM-fit replacement after a knock."),
    ("Side Mirror – Power Fold, Right", "body", "Range Rover, Range Rover Sport",
     17500, None, "Power-folding, heated door mirror with indicator, right side, primed for paint."),
    ("Bonnet (Hood) – Aluminium", "body", "Discovery, Range Rover Sport",
     52000, None, "Aluminium bonnet panel, OEM-fit, unpainted."),
    ("Rear Tail Gate Handle", "body", "Discovery Sport, Freelander",
     4200, None, "Exterior tailgate release handle with lock barrel."),
    ("Door Weather Strip Seal", "body", "All models",
     3600, None, "Door weatherstrip rubber seal, stops wind noise and water ingress."),
    ("Grille – Front Mesh (Chrome)", "body", "Range Rover Sport, Range Rover Evoque",
     12800, None, "Front grille with chrome mesh inserts, direct bolt-on fit."),
    ("Wing Mirror Glass – Heated", "body", "Discovery, Range Rover",
     2900, None, "Heated mirror glass element, snap-fit replacement for a cracked mirror."),

    # --- Interior & Trim ---
    ("Gear Knob – Leather", "interior", "Range Rover Sport, Discovery",
     3800, None, "Leather-wrapped gear selector knob, OEM-fit."),
    ("Door Card Panel – Front Left", "interior", "Range Rover Evoque, Discovery Sport",
     9200, None, "Front left interior door card trim panel, OEM-fit."),
    ("Steering Wheel – Leather, with Controls", "interior", "Range Rover, Range Rover Sport",
     32500, None, "Leather multifunction steering wheel with audio and cruise control buttons."),
    ("Seat Heater Element", "interior", "Discovery, Range Rover Velar",
     6400, None, "Front seat heating pad element, direct replacement for a faulty seat heater."),
    ("Dashboard Instrument Cluster", "interior", "Freelander, Discovery Sport",
     27500, None, "Instrument cluster/speedometer unit — needs coding to the vehicle after fitting."),
    ("Carpet Floor Mat Set (4pc)", "interior", "All models",
     5200, None, "Tailored rubber floor mat set, 4 pieces, for front and rear footwells."),
    ("Sun Visor – Driver Side", "interior", "Range Rover, Discovery",
     3100, None, "Driver side sun visor with vanity mirror, OEM-fit."),

    # --- Wheels, Tyres & Accessories ---
    ("Alloy Wheel – 20 inch", "wheels", "Range Rover Sport, Range Rover Velar",
     34500, 41000, "Genuine-style 20 inch alloy wheel, 5x120 PCD. Sold individually."),
    ("Wheel Nut Set (20pc)", "wheels", "All models",
     3600, None, "Set of 20 wheel nuts with locking key, correct thread for Land Rover alloy wheels."),
    ("Spare Wheel Carrier", "wheels", "Defender",
     18900, None, "Rear-door mounted spare wheel carrier assembly for the Defender."),
    ("Mud Flap Set (4pc)", "wheels", "Discovery, Range Rover Sport",
     4800, None, "Front and rear mud flap set, moulded fit, reduces stone-chip damage."),
    ("All-Terrain Tyre 255/55R19", "wheels", "Range Rover Sport, Discovery",
     22500, None, "All-terrain tyre, size 255/55R19, for mixed tarmac and off-road use. Sold individually."),
    ("Wheel Hub Cap – Centre", "wheels", "Range Rover, Range Rover Evoque",
     2200, None, "Centre wheel hub cap with Land Rover badge, snap-fit."),
]

def esc(s):
    return s.replace("'", "''")

lines = []
lines.append("-- Seed catalogue for Jaquart Auto Parts Limited: genuine and quality")
lines.append("-- aftermarket Land Rover spare parts only. Run after add_fitment_to_products.sql.")
lines.append("")

for title, category, fitment, price, original_price, description in PRODUCTS:
    pid = str(uuid.uuid4())
    orig = str(original_price) if original_price else "NULL"
    lines.append(
        "INSERT INTO products (id, seller_id, title, description, category, price, original_price, "
        "image_url, images, quantity_available, location, rating, reviews_count, fitment, is_available, created_at, updated_at) "
        f"VALUES ('{pid}', '{OWNER_ID}', '{esc(title)}', '{esc(description)}', '{category}', {price}, {orig}, "
        f"NULL, NULL, {5 + (hash(title) % 15)}, 'Nairobi CBD', {3.8 + (hash(title) % 11) / 10:.1f}, {hash(title) % 40 + 2}, "
        f"'{esc(fitment)}', 1, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);"
    )

out_path = "migrations/seed_landrover_parts.sql"
with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print(f"wrote {len(PRODUCTS)} products to {out_path}")
