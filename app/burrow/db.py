"""Burrow's SQLite database and starter photos."""

import shutil
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, current_app, g

SCHEMA_VERSION = 2
PACKAGE_DIR = Path(__file__).resolve().parent


def get_db() -> sqlite3.Connection:
    """Open one database connection per request."""
    db = g.get("db")
    if db is None:
        db = g.db = sqlite3.connect(current_app.config["DATABASE"])
        db.row_factory = sqlite3.Row
    return db


def close_db(error: BaseException | None = None) -> None:
    """Close the request's database connection, if it opened one."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def setup(app: Flask) -> None:
    """Create or upgrade the database and copy the starter photos."""
    with closing(sqlite3.connect(app.config["DATABASE"])) as db:
        if db.execute("PRAGMA user_version").fetchone()[0] != SCHEMA_VERSION:
            db.executescript(
                "DROP TABLE IF EXISTS photos;"
                "DROP TABLE IF EXISTS bookings;"
                "DROP TABLE IF EXISTS listings;"
            )
        db.executescript((PACKAGE_DIR / "seed.sql").read_text(encoding="utf-8"))
    photo_dir = Path(app.config["PHOTO_DIR"])
    for photo in (PACKAGE_DIR / "photos").glob("*.svg"):
        if not (photo_dir / photo.name).exists():
            shutil.copyfile(photo, photo_dir / photo.name)
