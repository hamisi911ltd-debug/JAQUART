-- Jaquart Auto Parts Limited is a single-brand Land Rover spares shop.
-- Every part needs to say which model(s) it fits, so shoppers can filter by
-- model (Defender, Discovery, Range Rover, etc.) instead of only by category.
ALTER TABLE products ADD COLUMN fitment VARCHAR(255) DEFAULT 'All models';
