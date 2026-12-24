using Microsoft.Data.Sqlite;

static class BurrowSeed
{
    // Same hosts, guests, burrows and booking codes as the Python app's seed data.
    const string Sql = """
        CREATE TABLE listings (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            neighborhood TEXT NOT NULL,
            host TEXT NOT NULL,
            sleeps INTEGER NOT NULL,
            seeds INTEGER NOT NULL,
            blurb TEXT NOT NULL
        );

        CREATE TABLE bookings (
            code TEXT PRIMARY KEY,
            listing_id INTEGER NOT NULL REFERENCES listings(id),
            guest TEXT NOT NULL,
            check_in TEXT NOT NULL,
            check_out TEXT NOT NULL,
            review TEXT
        );

        INSERT INTO listings VALUES
            (1, 'Cedar-Shaving Loft with Wheel', 'Sunflower Heights', 'Biscuit', 2, 12,
             'A sunny loft with a wheel so quiet the neighbors never know you''re training.'),
            (2, 'Tube Maze Penthouse', 'Old Seed Quarter', 'Peanut', 4, 18,
             'Three floors of tubes with a different route to breakfast every morning.'),
            (3, 'Quiet Hay Cottage', 'Clover Hollow', 'Pip', 1, 9,
             'A snug cottage with a deep hay bed and a reading nook. No wheel, no tubes, just quiet.');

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
            ('SNUG-30', 3, 'Mochi', date('now', 'localtime', '+12 days'), date('now', 'localtime', '+15 days'), NULL);
        """;

    public static void Load(SqliteConnection db)
    {
        using var cmd = db.CreateCommand();
        cmd.CommandText = Sql;
        cmd.ExecuteNonQuery();
    }
}
