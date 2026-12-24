BEGIN;

CREATE TABLE IF NOT EXISTS listings (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    neighborhood TEXT NOT NULL,
    host TEXT NOT NULL,
    blurb TEXT NOT NULL,
    sleeps INTEGER NOT NULL,
    amenities TEXT NOT NULL,
    seeds INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS photos (
    id INTEGER PRIMARY KEY,
    listing_id INTEGER NOT NULL REFERENCES listings(id),
    file TEXT NOT NULL,
    thumb TEXT,
    caption TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS bookings (
    code TEXT PRIMARY KEY,
    listing_id INTEGER NOT NULL REFERENCES listings(id),
    guest TEXT NOT NULL,
    check_in TEXT NOT NULL,
    check_out TEXT NOT NULL,
    review TEXT
);

INSERT INTO listings VALUES
    (1, 'Cedar-Shaving Loft with Wheel', 'Sunflower Heights', 'Biscuit',
     'A sunny loft with fresh cedar shavings and a wheel so quiet the neighbors never know you''re training. Biscuit leaves a seed basket by the door.',
     2, 'Whisper-quiet wheel|Fresh cedar shavings|Water bottle refilled daily|Sunflower seed welcome basket', 12),
    (2, 'Tube Maze Penthouse', 'Old Seed Quarter', 'Peanut',
     'Three floors of tubes with a different route to breakfast every morning. Great for groups who like to get a little lost.',
     4, 'Three-level tube maze|Rooftop sand bath|Chew-toy library|Late check-out', 18),
    (3, 'Quiet Hay Cottage', 'Clover Hollow', 'Pip',
     'A snug cottage with a deep hay bed and a reading nook. No wheel, no tubes, just quiet.',
     1, 'Deep hay bed|Clover garden|Reading nook|Silent nights', 9)
ON CONFLICT(id) DO NOTHING;

INSERT INTO photos (id, listing_id, file, caption) VALUES
    (1, 1, 'cedar-outside.svg', 'The loft from the sunflower meadow'),
    (2, 1, 'cedar-nest.svg', 'The famous silent wheel'),
    (3, 2, 'maze-outside.svg', 'The penthouse tubes at dusk'),
    (4, 2, 'maze-nest.svg', 'The lounge, where three tubes meet'),
    (5, 3, 'hay-outside.svg', 'The cottage and its clover garden'),
    (6, 3, 'hay-nest.svg', 'The hay bed and reading nook')
ON CONFLICT(id) DO NOTHING;

INSERT INTO bookings VALUES
    ('WHEEL-12', 1, 'Poppy', date('now', 'localtime', '-20 days'), date('now', 'localtime', '-18 days'),
     'The wheel is silent. I checked all night.'),
    ('NEST-07', 1, 'Hazel', date('now', 'localtime', '-6 days'), date('now', 'localtime', '-3 days'), NULL),
    ('LOFT-04', 1, 'Sunny', date('now', 'localtime', '+3 days'), date('now', 'localtime', '+5 days'), NULL),
    ('TUBE-03', 2, 'Waffles', date('now', 'localtime', '-30 days'), date('now', 'localtime', '-27 days'),
     'Took the scenic tube to breakfast. Twice.'),
    ('TUBE-18', 2, 'Sir Nibbles', date('now', 'localtime', '+6 days'), date('now', 'localtime', '+9 days'), NULL),
    ('HAY-09', 3, 'Crumb', date('now', 'localtime', '-40 days'), date('now', 'localtime', '-39 days'),
     'So quiet I could hear my whiskers.'),
    ('SNUG-30', 3, 'Mochi', date('now', 'localtime', '+12 days'), date('now', 'localtime', '+15 days'), NULL)
ON CONFLICT(code) DO UPDATE SET check_in = excluded.check_in, check_out = excluded.check_out;

PRAGMA user_version = 2;

COMMIT;
