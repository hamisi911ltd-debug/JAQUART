-- Land Rover parts are identified by an OEM/aftermarket part number, which
-- buyers rely on to match a listing to their exact vehicle.
ALTER TABLE products ADD COLUMN part_number VARCHAR(100);
