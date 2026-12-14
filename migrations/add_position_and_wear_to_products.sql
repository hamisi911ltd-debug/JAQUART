-- Buyers need to know exactly where a part goes on the vehicle (e.g. "Front
-- Left", "Rear Axle") and whether it is a routine wear/service item so they
-- can plan replacement intervals, not just a one-off repair.
ALTER TABLE products ADD COLUMN position VARCHAR(60);
ALTER TABLE products ADD COLUMN is_wear_item INTEGER NOT NULL DEFAULT 0;
