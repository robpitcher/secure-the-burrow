---
applyTo: "app/**,codeql/**"
---

# Burrow sample app

*Burrow: cozy stays for small, fluffy travelers.* Hamster hosts list their burrows; hamster guests search, book a stay and leave reviews. Server-rendered Flask templates and SQLite with seed data. No real payments, email or auth provider.

Burrow doesn't run as an app. `create_app()` raises an error unless it gets an instance folder, which only the tests pass. This is intentional, so don't remove it or add a way to start a server.

## Seeded issues (source of truth for the answer keys)

Don't fix these. Every row must appear in the M1, M2, M3 or M5 facilitator answer key. If you add, move or remove one, update the matching answer key in the same change.

| Feature | Route or file | Seeded issue | Used in |
|---|---|---|---|
| Search burrows by name or neighborhood | `/search?q=` | SQL injection (string-built query) | M2 |
| Search results echo the search term | `/search?q=` | Reflected XSS | M2 |
| Burrow photo gallery | `/photos?file=` | Path traversal | M2 |
| Import a Hamster Passport (guest profile file) | `/passport/import` | Unsafe deserialization (`yaml.load`) | M2 |
| Host tool: make a thumbnail of a burrow photo | `/host/thumbnail` | Command injection (`shell=True`) | M2 |
| Booking lookup by confirmation code | `/bookings/<code>` | SQL injection reachable only through `vendor/cheekpouch` | M5 model pack lab |
| SeedPay checkout (fake payment provider) | `/checkout`, `app/config/__init__.py` | Hard-coded credential (`SEEDPAY_API_KEY`) | M1, M2 |
| Internal service tokens | `app/config/`, tests | `BURROW_` custom-pattern tokens (fake) | M1 custom pattern lab |
| Dependencies | `app/requirements.txt` | Old pinned versions with known advisories | M3 |

## `vendor/cheekpouch/`
- Burrow's "in-house" data-access library. Its deprecated `legacy_stash()` skips parameterization; it's the target for the M5 custom query.
- M5 Lab 3 excludes `vendor/` with `paths-ignore`, so CodeQL treats cheekpouch as an external library and the booking-lookup injection is invisible until learners write a model pack.
- M2 default setup still analyzes `vendor/`, so M2 shows the injection inside `legacy_stash()` itself.
- `vendor/__init__.py` must stay (empty). Without it, CodeQL can't resolve `from vendor import cheekpouch` and reports no alert there.

## Secrets
- `SEEDPAY_API_KEY` holds the dummy token that GitHub publishes in its "Storing your secrets safely" tutorial. It never gave access to anything. SeedPay is fictional, so no SeedPay token format exists. Never replace or "fix" it.
- `BURROW_` tokens (`BURROW_` + 32 characters) are made up and safe to commit.

## Seed data
Hamster hosts and guests (for example Sir Nibbles, Peanut, Biscuit), listings like "Cedar-Shaving Loft with Wheel" and "Tube Maze Penthouse", neighborhoods like Sunflower Heights and Old Seed Quarter. Keep it light and friendly; no real people, places or brands.

## `codeql/`
Empty starting point for the M5 custom query and model pack. Learners fill it in during the lab; don't ship solutions here.
