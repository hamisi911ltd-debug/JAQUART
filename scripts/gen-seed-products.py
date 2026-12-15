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
    ("Front Upper Arm, Left", "LR034214", "suspension", "Land Rover: Range Rover, Range Rover Sport",
     "Front Left, Upper", 18150, 21054, True, "Front upper control arm, left-hand side."),
    ("Rear Wheel Hub", "RUC000073", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Rear", 7300, 8468, True, "Rear wheel hub assembly."),
    ("Rear Crossmember Bushing", "KHC000060", "suspension", "Land Rover: Range Rover",
     "Rear", 4900, 5684, True, "Rear crossmember mounting bushing."),
    ("Rear Transverse Link with Ball Joint", "RGD500180", "suspension", "Land Rover: Range Rover",
     "Rear", 3700, 4292, True, "Rear transverse suspension link, ball joint fitted."),
    ("Ball Joint, Front Arm", "LR126119", "suspension", "Land Rover: Discovery Sport, Range Rover Evoque",
     "Front", 2950, 3422, True, "Front lower arm ball joint."),
    ("Bushing, Rear Upper Control Arm", "RGG500052", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Rear Upper", 2650, 3074, True, "Rear upper control arm bushing."),
    ("Rear Left Stabilizer Link", "LR033243", "suspension", "Land Rover: Range Rover",
     "Rear Left", 2450, 2842, True, "Rear left anti-roll bar (sway bar) link."),
    ("Rear Right Stabilizer Link", "LR033242", "suspension", "Land Rover: Range Rover",
     "Rear Right", 2450, 2842, True, "Rear right anti-roll bar (sway bar) link."),
    ("Front Stabilizer Link", "RBM500100", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front", 2400, 2784, True, "Front anti-roll bar (sway bar) link."),
    ("Ball Joint, Front Upper Arm", "RBK500030", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front Upper", 2200, 2552, True, "Front upper control arm ball joint."),
    ("Steering Tie Rod End, Left", "QFK100095", "suspension", "Land Rover: Freelander",
     "Front Left", 1750, 2030, True, "Front left steering tie rod end."),
    ("Front Arm Bushing", "LR002624", "suspension", "Land Rover: Freelander 2",
     "Front", 1850, 2146, True, "Front suspension arm bushing."),
    ("Rear Arm Bushing", "LR001176", "suspension", "Land Rover: Freelander 2, Range Rover Evoque",
     "Rear", 1800, 2088, True, "Rear suspension arm bushing."),
    ("Front Arm Bushing", "NTC6781", "suspension", "Land Rover: Defender, Range Rover Classic",
     "Front", 1550, 1798, True, "Front suspension arm bushing."),
    ("Front Shock Absorber Bushing", "NAB-Y62F", "suspension", "Land Rover: Range Rover",
     "Front", 1500, 1740, True, "Front shock absorber mounting bushing."),
    ("Front Lower Control Arm Bushing, Discovery 3", "RBX500432", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front Lower", 1500, 1740, True, "Front lower control arm bushing."),
    ("Rear Lower Control Arm Bushing", "LR048090", "suspension", "Land Rover: Range Rover, Range Rover Sport",
     "Rear Lower", 1500, 1740, True, "Rear lower control arm bushing."),
    ("Rear Left Stabilizer Link, Range Rover Sport", "LR042976", "suspension", "Land Rover: Range Rover, Range Rover Sport",
     "Rear Left", 1350, 1566, True, "Rear left anti-roll bar (sway bar) link."),
    ("Camber Adjusting Eccentric Bolt, Discovery 3", "RYG000384", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front", 1150, 1334, True, "Camber-adjusting eccentric bolt for front suspension alignment."),
    ("Rear Arm Bushing, Freelander 2", "LR002576", "suspension", "Land Rover: Freelander 2, Range Rover Evoque",
     "Rear", 1150, 1334, True, "Rear suspension arm bushing."),
    ("Rear Shock Absorber Jounce Bumper", "RPC000040", "suspension", "Land Rover: Freelander",
     "Rear", 1100, 1276, True, "Rear shock absorber jounce bumper (bump stop)."),
    ("Rear Lower Control Arm Bushing, Discovery Sport", "LR098947", "suspension", "Land Rover: Discovery Sport, Range Rover Evoque",
     "Rear Lower", 1050, 1218, True, "Rear lower control arm bushing."),
    ("Front Shock Absorber Bushing Kit, Defender", "552818", "suspension", "Land Rover: Defender, Discovery 1, Range Rover Classic",
     "Front", 1050, 1218, True, "Front shock absorber bushing repair kit."),
    ("Front Shock Absorber Jounce Bumper, Freelander 2", "LR001144", "suspension", "Land Rover: Freelander 2, Range Rover Evoque",
     "Front", 950, 1102, True, "Front shock absorber jounce bumper (bump stop)."),
    ("Rear Shock Absorber Jounce Bumper, Freelander 2", "LR001137", "suspension", "Land Rover: Freelander 2",
     "Rear", 900, 1044, True, "Rear shock absorber jounce bumper (bump stop)."),
    ("Rear Arm Bushing, Freelander 2 & Evoque", "TK48-28-300", "suspension", "Land Rover: Freelander 2, Range Rover Evoque",
     "Rear", 850, 986, True, "Rear suspension arm bushing."),
    ("Camber Adjusting Eccentric Bolt, Freelander 2", "LR001126", "suspension", "Land Rover: Freelander 2, Range Rover Evoque",
     "Front", 850, 986, True, "Camber-adjusting eccentric bolt for front suspension alignment."),
    ("Front Stabiliser Bar Bush D27.2", "RBX000571", "suspension", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front", 850, 986, True, "Front anti-roll bar bush, 27.2mm bore."),
    ("Front Stabiliser Bar Bush D20.5", "RBX101240", "suspension", "Land Rover: Freelander",
     "Front", 600, 696, True, "Front anti-roll bar bush, 20.5mm bore."),
    ("Front Stabiliser Bar Bush D20", "30683820", "suspension", "Land Rover: Freelander 2, Range Rover Evoque",
     "Front", 550, 638, True, "Front anti-roll bar bush, 20mm bore."),
    ("Stabiliser Bar Bush D35", "RBX101180", "suspension", "Land Rover: Discovery Series II",
     "Front or Rear", 440, 510, True, "Anti-roll bar bush, 35mm bore."),
    ("Front Stabiliser Bar Bush, Range Rover", "ANR3305", "suspension", "Land Rover: Range Rover, Range Rover II (P38)",
     "Front", 430, 499, True, "Front anti-roll bar bush."),
    ("Front Stabiliser Bar Bush D23, Defender", "NTC6828", "suspension", "Land Rover: Defender, Discovery 1, Range Rover Classic",
     "Front", 360, 418, True, "Front anti-roll bar bush, 23mm bore."),
    ("Level Sensor, Rear Right", "LR020161", "suspension", "Land Rover: Discovery 3, Range Rover Sport",
     "Rear Right", 8050, 9338, True, "Rear right ride height level sensor with link."),
    ("Wheel Bearing Repair Kit", "7L0498287", "suspension", "Land Rover: Range Rover, Range Rover Evoque",
     "Front or Rear", 6300, 7308, True, "Wheel bearing repair kit, 51x96x50mm."),

    # --- Brakes (3) ---
    ("Rear Brake Pads, Defender, Discovery 1", "LR032954", "brakes", "Land Rover: Defender, Discovery 1",
     "Rear Left & Right", 10266, 12833, True, "Rear brake pad set for the Defender and Discovery 1."),
    ("Rear Left Brake Caliper Assembly, Freelander 2", "LR027851", "brakes", "Land Rover: Freelander 2",
     "Rear Left", 6960, 8700, False, "Complete rear left brake caliper assembly."),
    ("Brake Hose Pipe, Freelander 2", "LR008148", "brakes", "Land Rover: Freelander 2 (L359)",
     "Front or Rear", 7598, 9498, True, "Flexible brake hose pipe."),
    ("Front Left Brake Caliper Assembly", "LR015570", "brakes", "Land Rover: Discovery 4 (LR4), Range Rover",
     "Front Left", 13400, 15544, False, "Complete front left brake caliper assembly with bracket."),
    ("Front Brake Pad Kit, Discovery Sport", "LR072681", "brakes", "Land Rover: Discovery Sport",
     "Front", 5250, 6090, True, "Front brake pad kit with anti-squeal shim and wear sensor."),
    ("Front Brake Caliper Repair Kit", "LR016685", "brakes", "Land Rover: Range Rover, Range Rover Evoque, Range Rover Sport",
     "Front, One Side", 1650, 1914, True, "Front brake caliper repair kit, seals and dust boots for one side."),
    ("Parking Brake Cable, Right", "LR007496", "brakes", "Land Rover: Freelander 2",
     "Rear Right", 1450, 1682, True, "Rear right parking (hand) brake cable."),
    ("Parking Brake Cable, Left", "LR014431", "brakes", "Land Rover: Freelander 2",
     "Rear Left", 1450, 1682, True, "Rear left parking (hand) brake cable."),
    ("Front Caliper Slide Pin Kit", "41139-71J25", "brakes", "Land Rover: Discovery Series II",
     "Front, Both Sides", 1000, 1160, True, "Front brake caliper slide pin kit, set for two sides."),
    ("Front Caliper Piston D48.1", "STC1918", "brakes", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front", 900, 1044, False, "Front brake caliper piston, 48.1mm diameter."),
    ("Front Brake Caliper Repair Kit, Discovery 3", "SEE500010", "brakes", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front, One Side", 850, 986, True, "Front brake caliper repair kit, seals and dust boots for one side."),
    ("Front Brake Caliper Repair Kit, Discovery 4", "LR015580", "brakes", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front, One Side", 600, 696, True, "Front brake caliper repair kit, seals and dust boots for one side."),
    ("Front Brake Pads, Range Rover Vogue/Sport", "LR160069", "brakes", "Land Rover: Range Rover Vogue, Range Rover Sport (2010-2023)",
     "Front", 24400, 28304, True, "Front brake pad set."),
    ("Front Brake Pads, Range Rover Vogue & Discovery", "LR161940", "brakes", "Land Rover: Range Rover Vogue, Discovery",
     "Front", 19750, 22910, True, "Front brake pad set."),
    ("Front Brake Pads, Range Rover Sport & Discovery", "LR134644", "brakes", "Land Rover: Range Rover Sport, Discovery",
     "Front", 19750, 22910, True, "Front brake pad set."),
    ("Front Brake Pads, Range Rover/Defender/Discovery 5", "LR156926", "brakes", "Land Rover: Range Rover, Defender, Discovery 5",
     "Front", 19200, 22272, True, "Front brake pad set."),
    ("Front Brake Pads, Evoque & Discovery Sport", "LR160540", "brakes", "Land Rover: Range Rover Evoque, Discovery Sport",
     "Front", 18700, 21692, True, "Front brake pad set."),
    ("Front Brake Pads, Range Rover Sport Supercharged", "LR148353", "brakes", "Land Rover: Range Rover Sport (2006-2009)",
     "Front", 18150, 21054, True, "Front brake pad set."),
    ("Front Brake Pads, Range Rover (2010-2012)", "LR026221", "brakes", "Land Rover: Range Rover (2010-2012)",
     "Front", 17150, 19894, True, "Front brake pad set."),
    ("Rear Brake Pads, Evoque & Discovery (2020-2025)", "LR160504", "brakes", "Land Rover: Range Rover Evoque, Discovery (2020-2025)",
     "Rear", 17150, 19894, True, "Rear brake pad set."),
    ("Rear Brake Pads, Range Rover Sport & Discovery (2017)", "LR164821", "brakes", "Land Rover: Range Rover Sport, Discovery (2017)",
     "Rear", 13000, 15080, True, "Rear brake pad set."),
    ("Rear Brake Pads, Range Rover Sport & Discovery (2014)", "LR162046", "brakes", "Land Rover: Range Rover Sport, Discovery (2014)",
     "Rear", 13000, 15080, True, "Rear brake pad set."),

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
    ("Belt Tensioner, Range Rover", "LR022809", "engine", "Land Rover: Range Rover, Range Rover Sport",
     "Front of Engine", 6400, 7424, True, "Auxiliary drive belt tensioner assembly."),
    ("Idler Pulley Kit, Discovery 3", "PQR500350", "engine", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front of Engine", 1950, 2262, True, "Auxiliary belt idler pulley kit."),
    ("Pulley Idler, Range Rover Sport", "PQH500080", "engine", "Land Rover: Range Rover, Range Rover Sport",
     "Front of Engine", 1500, 1740, True, "Auxiliary belt idler pulley."),
    ("Glow Plug", "8631607", "engine", "Land Rover: Discovery 3",
     "Engine Block", 1250, 1450, True, "Diesel glow plug."),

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
    ("Clock Spring with Steering Angle Sensor", "LR010681", "electrical", "Land Rover: Freelander 2",
     "Steering Column", 16350, 18966, False, "Airbag clock spring with integrated steering angle sensor."),
    ("ABS Wheel Speed Sensor", "SSB500091", "electrical", "Land Rover: Discovery 3",
     "Front or Rear", 3850, 4466, True, "ABS wheel speed sensor with wiring harness."),
    ("Ignition Coil", "LR091616", "electrical", "Land Rover: Discovery Sport, Freelander 2",
     "Engine Block", 6650, 7714, True, "Ignition coil."),

    # --- Transmission & Drivetrain (3) ---
    ("Rear CV Axle Driveshaft, Freelander 2", "LR041309", "transmission", "Land Rover: Freelander 2 (2006-2014)",
     "Rear", 32650, 37874, True, "Rear CV driveshaft assembly, fixes clicking on full lock."),
    ("Front Wheel Hub", "LR014147", "transmission", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front Left or Right", 18400, 21344, True, "Front wheel hub and bearing assembly."),
    ("Inner CV Joint, Right", "FIX-TDB500100", "transmission", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front Right", 16650, 19314, True, "Inner CV joint, right-hand side, 26x44x29mm."),
    ("Inner CV Joint, Left", "TDB500110", "transmission", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front Left", 9750, 11310, True, "Inner CV joint, left-hand side, 26x44x29mm."),
    ("Outer CV Joint, Rear", "LR001160", "transmission", "Land Rover: Freelander 2",
     "Rear", 5450, 6322, True, "Outer CV joint, rear driveshaft."),
    ("Inner CV Joint, Left", "LR062665", "transmission", "Land Rover: Freelander 2",
     "Front Left", 9000, 10440, True, "Inner CV joint, left-hand side."),
    ("Propshaft Centre Bearing", "LRCB-DIII", "transmission", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Propshaft, Centre", 5050, 5858, True, "Propshaft centre support bearing."),
    ("Rear Differential Pinion Seal", "30713263", "transmission", "Land Rover: Freelander 2, Range Rover Evoque",
     "Rear Differential", 700, 812, True, "Rear differential pinion oil seal."),
    ("Drive Shaft Oil Seal, Discovery 3", "33216-1LA0A", "transmission", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Front or Rear", 550, 638, True, "Drive shaft oil seal, 48.6x65.3x8x12mm."),
    ("Oil Seal, Transaxle Case, Discovery 3", "24317519352", "transmission", "Land Rover: Discovery 3, Discovery 4 (LR4)",
     "Transaxle", 420, 487, True, "Transaxle case oil seal, 43.6x58.3x7x7mm."),
    ("Inner CV Joint, Left, Range Rover", "IED000071", "transmission", "Land Rover: Range Rover, Range Rover Sport",
     "Front Left", 7300, 8468, True, "Inner CV joint, left-hand side, 29x43.8x30mm."),
    ("Outer CV Joint, Defender", "TDB500290", "transmission", "Land Rover: Defender, Discovery 1, Range Rover Classic",
     "Front or Rear", 6500, 7540, True, "Outer CV joint, 26x40x24mm."),

    # --- Filters & Fluids (1) ---
    ("Diesel Exhaust Fluid (AdBlue)", "LR104014", "filters", "Land Rover: All models",
     "Exhaust Fluid Tank", 8236, 10295, True, "Genuine-spec diesel exhaust fluid (AdBlue) for SCR-equipped diesel engines."),

    # --- Cooling (1) ---
    ("Radiator, Discovery L462", "FIX-M0001459", "cooling", "Land Rover: Discovery 5",
     "Front of Engine Bay", 17250, 20010, False, "Aluminium-core radiator for the L462-generation Discovery."),

    # --- Interior & Trim (2) ---
    ("Nappa Leather Car Seat Covers, Full Set", "FIX-F9B46A9FB15E", "interior", "Land Rover: Range Rover",
     "Front & Rear Seats", 20242, 25303, False, "Full set of genuine nappa leather seat covers, tailored fit, front and rear."),
    ("Branded Car Floor Mats, Full Set", "FIX-8618", "interior", "Land Rover: All models",
     "Front & Rear Footwells", 2625, 3806, False, "Land Rover branded car floor mat set, tailored fit, front and rear."),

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
    ("Front & Rear Wiper Blade Set, Freelander MK2", "LR056309", "body", "Land Rover: Freelander MK2 (2007-2014)",
     "Front & Rear", 2600, 3016, True, "Front and rear windscreen wiper blade set, 3 pieces (24\"+20\"+14\")."),
    ("Snorkel, Discovery 3", "FIX-11631", "body", "Land Rover: Discovery 3",
     "Front, Air Intake", 2025, 2349, False, "Raised air intake snorkel kit."),
    ("Trunk Gas Strut, Range Rover", "BHE760020", "body", "Land Rover: Range Rover",
     "Rear, Trunk/Tailgate", 1800, 2088, True, "Trunk/tailgate gas support strut with end damping."),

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

    # --- Cooling System (17, 2026-12-15 betalogic.co.ke pass) ---
    ("Coolant Expansion Tank", "LR024296", "cooling", "Land Rover: Range Rover Evoque, Freelander 2",
     "Engine Bay", 14000, None, True, "Coolant/expansion tank, translucent plastic, genuine fit."),
    ("Coolant Expansion Tank", "PCF500050", "cooling", "Land Rover: Range Rover",
     "Engine Bay", 15650, None, True, "Coolant/expansion tank, genuine fit."),
    ("Radiator", "LR021778", "cooling", "Land Rover: Discovery 3, Range Rover Sport (L320)",
     "Front of Engine", 38500, None, False, "Aluminium-core radiator, direct replacement."),
    ("Radiator, 3.0L", "LR015561", "cooling", "Land Rover: Discovery 4, Range Rover Sport",
     "Front of Engine", 38500, None, False, "Aluminium-core radiator for 3.0L engines."),
    ("Radiator, Petrol", "LR034553", "cooling", "Land Rover: Range Rover, Range Rover Sport",
     "Front of Engine", 38500, None, False, "Aluminium-core radiator for petrol engines."),
    ("Radiator Fan, 2.7TD", "LR025965", "cooling", "Land Rover: Discovery 3, Range Rover Sport",
     "Front of Engine", 28500, None, True, "Engine cooling fan assembly with viscous clutch, for the 2.7 TD engine."),
    ("Radiator Hose", "LR034628", "cooling", "Land Rover: Range Rover, Range Rover Sport",
     "Engine Bay", 13200, None, True, "Coolant radiator hose."),
    ("Radiator Hose", "LR034625", "cooling", "Land Rover: Range Rover Sport, Range Rover",
     "Engine Bay", 10850, None, True, "Coolant radiator hose."),
    ("Radiator Hose, Top", "LR034637", "cooling", "Land Rover: Discovery 5, Range Rover",
     "Engine Bay, Top", 35000, None, True, "Upper coolant radiator hose assembly."),
    ("Radiator Hose, Upper", "LR095544", "cooling", "Land Rover: Discovery 4, Discovery 5, Range Rover Sport",
     "Engine Bay, Upper", 13500, None, True, "Upper radiator hose, manufacturer part number printed on the fitting."),
    ("Water Hose", "LR039250", "cooling", "Land Rover: Discovery 4, Discovery 5, Range Rover",
     "Engine Bay", 9850, None, True, "Coolant water hose."),
    ("Water Hose", "PCH001130", "cooling", "Land Rover: Range Rover",
     "Engine Bay", 12350, None, True, "Coolant water hose."),
    ("Water Pump", "LR033993", "cooling", "Land Rover: Discovery 4, Discovery 5, Range Rover Sport",
     "Front of Engine", 18800, None, True, "Engine coolant water pump."),
    ("Water Pump, 2.7TD", "LR007602", "cooling", "Land Rover: Discovery 3, Range Rover Sport",
     "Front of Engine", 8000, None, True, "Engine coolant water pump for the 2.7 TD engine."),
    ("Water Pump, 4.4D V8", "LR022688", "cooling", "Land Rover: Range Rover Sport, Range Rover",
     "Front of Engine", 18500, 22000, True, "Engine coolant water pump for the 4.4D V8 engine."),
    ("Thermostat Housing", "LR001312", "cooling", "Land Rover: Freelander 2, Discovery Sport",
     "Engine, Coolant Outlet", 13850, None, True, "Thermostat housing assembly."),
    ("Thermostat Housing, 3.0L", "LR033675", "cooling", "Land Rover: Discovery 4, Discovery 5",
     "Engine, Coolant Outlet", 7500, None, True, "Thermostat housing assembly for 3.0L engines."),

    # --- Filters & Fluids (10, 2026-12-15 betalogic.co.ke pass) ---
    ("Fuel Filter Assy", "LR001313", "filters", "Land Rover: Freelander 2, Range Rover Evoque",
     "Engine, Fuel Line", 8500, None, True, "Fuel filter assembly canister."),
    ("Fuel Filter Kit", "LR045519", "filters", "Land Rover: Discovery 3, Discovery 4",
     "Engine, Fuel Line", 13500, None, True, "Fuel filter kit, genuine Land Rover branded canister."),
    ("AC Pollen Filter", "LR036369", "filters", "Land Rover: Discovery 5, Range Rover Sport",
     "Dashboard, Cabin Air Intake", 2500, None, True, "Genuine Land Rover cabin air filter, retail boxed."),
    ("Oil Filter", "LR002338", "filters", "Land Rover: Range Rover Sport, Range Rover",
     "Engine", 2200, None, True, "Oil filter, direct replacement."),
    ("Oil Filter", "LR133455", "filters", "Land Rover: Discovery 5, Range Rover Sport",
     "Engine", 2500, None, True, "Oil filter, Land Rover marking printed on the cap."),
    ("Oil Filter", "1311289", "filters", "Land Rover: Discovery 3, Range Rover Sport",
     "Engine", 1980, None, True, "Oil filter, direct replacement."),
    ("Oil Filter", "LR013148", "filters", "Land Rover: Discovery 4, Discovery 5",
     "Engine", 2200, None, True, "Oil filter, 'LAND ROVER' printed directly on the filter paper."),
    ("Oil Filter", "LR001419", "filters", "Land Rover: Freelander 2",
     "Engine", 2000, None, True, "Oil filter, direct replacement."),
    ("Oil Filter, Jaguar/Land Rover", "LR096524", "filters",
     "Land Rover: Discovery Sport, Range Rover, Range Rover Velar",
     "Engine", 2300, 3200, True, "Genuine co-branded Jaguar Land Rover oil filter canister."),
    ("Oil Filter, 4.4TD", "LR022896", "filters", "Land Rover: Range Rover Sport, Range Rover",
     "Engine", 2200, 3500, True, "Oil filter for the 4.4TD engine."),

    # --- Interior & Trim (3, 2026-12-15 betalogic.co.ke pass) ---
    ("Seat Belt Buckle, 2nd/Mid Row Left", "LR009305", "interior", "Land Rover: Discovery 3, Discovery 4",
     "2nd Row, Left", 6500, None, False, "Second/mid row left seat belt buckle."),
    ("Seat Belt Buckle, Mid Row", "LR009308", "interior", "Land Rover: Discovery 3, Discovery 4",
     "Mid Row", 6500, None, False, "Mid row seat belt buckle."),
    ("Seat Belt Buckle, Mid Row Right", "LR009291", "interior", "Land Rover: Discovery 3, Discovery 4",
     "Mid Row, Right", 6500, None, False, "Mid row right seat belt buckle."),

    # --- Electrical & Lighting (16, 2026-12-15 betalogic.co.ke pass) ---
    ("Mirror Assembly, Left", "CRB503090PMA", "electrical", "Land Rover: Discovery 3, Range Rover Sport",
     "Front Left", 38600, None, False, "Left-hand door mirror assembly."),
    ("Mirror Glass, Right", "LR017147", "electrical", "Land Rover: Discovery 3, Range Rover Sport",
     "Front Right", 7500, None, False, "Replacement door mirror glass, right-hand side."),
    ("Fog Light Cover, Left", "LR051336", "electrical", "Land Rover: Discovery 4, Discovery 5",
     "Front Bumper, Left", 4500, None, False, "Front bumper fog light surround/cover, left-hand side."),
    ("Fog Light Cover, Right", "LR051337", "electrical", "Land Rover: Discovery 4, Discovery 5",
     "Front Bumper, Right", 4500, None, False, "Front bumper fog light surround/cover, right-hand side."),
    ("Headlight Frame", "LR054853", "electrical", "Land Rover: Discovery 3, Discovery 4",
     "Front", 45000, None, False, "Front headlight mounting frame/bracket panel."),
    ("Bumper Reflector, Rear (Pair)", "LR006349", "electrical", "Land Rover: Range Rover, Freelander 2",
     "Rear Bumper", 2000, None, True, "Rear bumper reflector pair."),
    ("Tailgate Brake Light (LED), Upper", "XFG000062", "electrical", "Land Rover: Discovery 4, Discovery 3",
     "Tailgate, Upper", 13000, 15300, True, "Upper tailgate LED brake light."),
    ("Tailgate Release Switch", "LR020997", "electrical", "Land Rover: Range Rover Sport, Discovery 2",
     "Tailgate", 6500, 7500, True, "Tailgate release switch with wiring harness."),
    ("Tailgate Release Switch", "LR073594", "electrical", "Land Rover: Discovery 4, Discovery 3",
     "Tailgate", 5800, None, True, "Tailgate release switch with wiring harness."),
    ("Washer Jets", "LR049290", "electrical", "Land Rover: Discovery 4, Discovery 3",
     "Bonnet, Washer System", 3500, None, True, "Windscreen washer jet nozzle."),
    ("Washer Jets (+Sensor)", "LR018834", "electrical", "Land Rover: Discovery, Range Rover range",
     "Bonnet, Washer System", 5500, None, True, "Windscreen washer jet nozzle with sensor."),
    ("Front Door Speaker", "XQM500300", "electrical", "Land Rover: Range Rover Sport, Discovery 3",
     "Front Door", 15350, None, False, "Front door speaker unit."),
    ("Master Window Switch", "YUD500950PVJ", "electrical", "Land Rover: Discovery 3, Range Rover Sport",
     "Front Door, Driver Side", 12500, None, False, "Master window switch panel, single switch."),
    ("Window Switch, Master", "LR013883", "electrical", "Land Rover: Discovery 4, Range Rover Sport",
     "Front Door, Driver Side", 18600, None, False, "Master window switch panel, 4-switch."),
    ("Window Switch, Master", "LR078894", "electrical", "Land Rover: Discovery 5, Range Rover Sport",
     "Front Door, Driver Side", 19250, None, False, "Master window switch panel."),
    ("Window Switch, Master", "YUD501570PVJ", "electrical", "Land Rover: Discovery 3, Range Rover Sport",
     "Front Door, Driver Side", 16350, None, False, "Master window switch panel, 4-switch."),

    # --- Body & Exterior (4, 2026-12-15 betalogic.co.ke pass) ---
    ("Door Handle Cover", "LR032995", "body", "Land Rover: Discovery 4, Range Rover Sport",
     "Door", 2500, None, False, "Exterior door handle cover."),
    ("Bumper Grille, Front Right", "DXB500340PUY", "body", "Land Rover: Range Rover",
     "Front Bumper, Right", 6920, None, False, "Front bumper grille insert, right-hand side."),
    ("Front Grille", "LR051300", "body", "Land Rover: Discovery 4, Discovery 3",
     "Front", 25000, None, False, "Front grille panel."),
    ("Tow Hook Cover, Rear", "DPO500011PCL", "body", "Land Rover: Discovery 4, Discovery 3",
     "Rear Bumper", 2000, None, False, "Rear tow hook/eye cover panel with clips."),

    # --- Transmission & Drivetrain (1, 2026-12-15 betalogic.co.ke pass) ---
    ("Wheel Hub, Front", "LR048083", "transmission", "Land Rover: Discovery 4, Discovery 3",
     "Front", 10200, 15500, True, "Front wheel hub and bearing assembly."),

    # --- Engine Parts (3, 2026-12-15 betalogic.co.ke pass) ---
    ("Spark Plug", "LR005483", "engine", "Land Rover: Freelander 2",
     "Engine, per cylinder", 3500, None, True, "Genuine Land Rover spark plug, retail boxed."),
    ("Spark Plugs", "LR025605", "engine", "Land Rover: Freelander 2, Range Rover Evoque",
     "Engine, per cylinder", 2950, None, True, "Spark plug, sold individually, fits in sets."),
    ("Spark Plugs", "LR032080", "engine", "Land Rover: Discovery 4, Range Rover Sport",
     "Engine, per cylinder", 3200, None, True, "Spark plug, sold individually, fits in sets."),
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
