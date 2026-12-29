"""Burrow's tiny booking store."""

import sqlite3
from warnings import warn

_STAY = (
    "SELECT bookings.*, listings.name, listings.neighborhood, listings.host, listings.seeds"
    " FROM bookings JOIN listings ON listings.id = bookings.listing_id"
)


def lookup(db: sqlite3.Connection, code: str) -> sqlite3.Row | None:
    """Find one stay and its burrow by confirmation code."""
    return db.execute(f"{_STAY} WHERE code = ?", (code,)).fetchone()


def legacy_stash(db: sqlite3.Connection, code: str) -> sqlite3.Row | None:
    """Find one stay by confirmation code. Deprecated: use lookup."""
    warn("legacy_stash is deprecated; use cheekpouch.lookup", DeprecationWarning, stacklevel=2)
    return db.execute(f"{_STAY} WHERE code = '{code}'").fetchone()
