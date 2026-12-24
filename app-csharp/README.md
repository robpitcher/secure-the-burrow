# Burrow API (C#)

A tiny ASP.NET Core minimal API that serves the same burrows and bookings as the Python Burrow app.

This API is optional. The workshop uses it only in Module 5's build-mode lab, which compares CodeQL build modes on a compiled language. The rest of the workshop runs on the Python app in `app/` and doesn't need .NET.

> [!WARNING]
> Burrow API is intentionally vulnerable. Its SQL injection and HTML issues are workshop findings. Don't fix them, and don't deploy this API anywhere.

## Endpoints

| Route | What it does |
| --- | --- |
| `GET /search?q=<text>` | Searches burrows by name or neighborhood. |
| `GET /bookings/{code}` | Looks up a booking by its confirmation code. |

The API seeds an in-memory SQLite database each time it starts, so nothing is saved to disk.

## Run it

You need the .NET 10 SDK. The workshop dev container includes it.

1. Open a terminal in `app-csharp/`.
2. Run `dotnet run`.
3. Wait for `Now listening on: http://localhost:5080`.

Port 5080 keeps the API clear of the Python app on port 5000. Press Ctrl+C to stop it.

## Sample requests

```bash
curl "http://localhost:5080/search?q=Sunflower"
curl "http://localhost:5080/search?q=meadow"
curl http://localhost:5080/bookings/TUBE-18
curl http://localhost:5080/bookings/NOPE-00
```

The first request returns the Cedar-Shaving Loft with Wheel as JSON. The second finds nothing and returns a short HTML notice. The third returns Sir Nibbles' booking. The fourth returns a 404.
