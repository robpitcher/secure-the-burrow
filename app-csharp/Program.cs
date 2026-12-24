// Burrow API: a tiny C# companion to the Python app for M5's build-mode lab. Its SQL injection and HTML
// issues are intentional; don't fix them. Keep handlers as lambdas: as method groups, none mode found no alerts.
using Microsoft.AspNetCore.Html;
using Microsoft.Data.Sqlite;

const string ConnectionString = "Data Source=burrow;Mode=Memory;Cache=Shared";

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

// The shared in-memory database lives as long as this connection stays open.
using var keepAlive = new SqliteConnection(ConnectionString);
keepAlive.Open();
BurrowSeed.Load(keepAlive);

app.MapGet("/search", (string? q) => SearchBurrows(q));
app.MapGet("/bookings/{code}", (string code) => FindBooking(code));

app.Run();

static IResult SearchBurrows(string? q)
{
    var term = q ?? "";
    using var db = Open();
    using var cmd = db.CreateCommand();
    cmd.CommandText = "SELECT id, name, neighborhood, host, sleeps, seeds, blurb FROM listings " +
        "WHERE name LIKE '%" + term + "%' OR neighborhood LIKE '%" + term + "%' ORDER BY name";

    var burrows = new List<Burrow>();
    using var reader = cmd.ExecuteReader();
    while (reader.Read())
    {
        burrows.Add(new Burrow(reader.GetInt32(0), reader.GetString(1), reader.GetString(2),
            reader.GetString(3), reader.GetInt32(4), reader.GetInt32(5), reader.GetString(6)));
    }

    if (burrows.Count == 0)
    {
        var notice = new HtmlString("<p>No burrows match <b>" + term + "</b>. " +
            "Try Sunflower Heights, Old Seed Quarter or Clover Hollow.</p>");
        return Results.Content(notice.ToString(), "text/html");
    }

    return Results.Ok(burrows);
}

static IResult FindBooking(string code)
{
    using var db = Open();
    using var cmd = db.CreateCommand();
    cmd.CommandText = "SELECT b.code, l.name, b.guest, b.check_in, b.check_out, b.review " +
        "FROM bookings b JOIN listings l ON l.id = b.listing_id " +
        "WHERE b.code = '" + code.ToUpperInvariant() + "'";

    using var reader = cmd.ExecuteReader();
    if (!reader.Read())
    {
        return Results.NotFound(new { message = "No booking with that code. Check your cheek pouches." });
    }

    return Results.Ok(new Booking(reader.GetString(0), reader.GetString(1), reader.GetString(2),
        reader.GetString(3), reader.GetString(4), reader.IsDBNull(5) ? null : reader.GetString(5)));
}

static SqliteConnection Open()
{
    var db = new SqliteConnection(ConnectionString);
    db.Open();
    return db;
}

record Burrow(int Id, string Name, string Neighborhood, string Host, int Sleeps, int SeedsPerNight, string Blurb);

record Booking(string Code, string Burrow, string Guest, string CheckIn, string CheckOut, string? Review);
