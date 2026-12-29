"""Burrow's pages for guests and hosts."""

import calendar
import os
import secrets
import sqlite3
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

import yaml
from flask import (
    Blueprint, Response, abort, current_app, flash, redirect, render_template, request,
    send_file, session, url_for,
)
from markupsafe import escape
from PIL import Image, ImageOps

from vendor import cheekpouch

from . import seedpay
from .db import get_db

bp = Blueprint("burrow", __name__)
APP_DIR = Path(__file__).resolve().parent.parent
MAX_NIGHTS = 30
THUMBNAIL_SIZES = {"160": "Small", "240": "Medium", "320": "Large"}


@bp.route("/", endpoint="home")
@bp.route("/search")
def search() -> str:
    """List burrows whose name or neighborhood matches the search."""
    term = request.args.get("q", "").strip()
    try:
        burrows = get_db().execute(
            "SELECT listings.*, (SELECT file FROM photos WHERE listing_id = listings.id"
            " ORDER BY id LIMIT 1) AS cover FROM listings"
            f" WHERE name LIKE '%{term}%' OR neighborhood LIKE '%{term}%' ORDER BY id"
        ).fetchall()
    except sqlite3.Error:
        burrows = []
    if request.args.get("partial"):
        if not burrows:
            return f'<p class="empty">No burrows match &ldquo;{term}&rdquo;.</p>'
        links = "".join(
            f'<li><a href="{url_for("burrow.listing", listing_id=row["id"])}">'
            f'{escape(row["name"])} <small>{escape(row["neighborhood"])}</small></a></li>'
            for row in burrows[:5]
        )
        return f"<ul>{links}</ul>"
    return render_template("home.html", burrows=burrows, term=term)


@bp.route("/burrows/<int:listing_id>")
def listing(listing_id: int) -> str:
    """Show a burrow's photos, reviews and open dates."""
    db = get_db()
    burrow = _burrow(db, listing_id)
    photos = db.execute(
        "SELECT * FROM photos WHERE listing_id = ? ORDER BY id", (listing_id,)
    ).fetchall()
    reviews = db.execute(
        "SELECT guest, review, check_out FROM bookings"
        " WHERE listing_id = ? AND review IS NOT NULL ORDER BY check_out DESC",
        (listing_id,),
    ).fetchall()
    return render_template(
        "listing.html",
        burrow=burrow,
        photos=photos,
        reviews=reviews,
        months=_calendar(db, listing_id),
        today=date.today().isoformat(),
        check_in=request.args.get("check_in", ""),
        check_out=request.args.get("check_out", ""),
    )


@bp.route("/photos")
def photos() -> Response:
    """Send one burrow photo."""
    file = request.args.get("file", "")
    try:
        return send_file(os.path.join(current_app.config["PHOTO_DIR"], file))
    except OSError:
        abort(404, "No such burrow photo.")


@bp.route("/checkout", methods=["GET", "POST"])
def checkout() -> str | Response:
    """Show the trip summary, then pay with SeedPay to book it."""
    values = request.form if request.method == "POST" else request.args
    db = get_db()
    burrow = _burrow(db, values.get("listing", type=int))
    stay = _read_stay(db, burrow["id"], values.get("check_in", ""), values.get("check_out", ""))
    if isinstance(stay, str):
        flash(stay, "error")
        return redirect(url_for(
            "burrow.listing", listing_id=burrow["id"], check_in=values.get("check_in", ""),
            check_out=values.get("check_out", ""), _anchor="reserve",
        ))
    check_in, check_out = stay
    nights = (check_out - check_in).days
    trip = {"listing": burrow["id"], "check_in": check_in.isoformat(),
            "check_out": check_out.isoformat()}
    passport = session.get("passport")
    if passport is None:
        session["pending"] = trip
        if request.method == "POST":
            return redirect(url_for("burrow.passport"))
    elif request.method == "POST":
        receipt = seedpay.charge(current_app.config["SEEDPAY_API_KEY"], nights * burrow["seeds"])
        code = secrets.token_hex(4).upper()
        with db:
            db.execute(
                "INSERT INTO bookings (code, listing_id, guest, check_in, check_out)"
                " VALUES (?, ?, ?, ?, ?)",
                (code, burrow["id"], passport["name"], trip["check_in"], trip["check_out"]),
            )
        flash(f"Paid {nights * burrow['seeds']} seeds with SeedPay. Receipt {receipt}.", "success")
        return redirect(url_for("burrow.booking", code=code))
    return render_template(
        "checkout.html", burrow=burrow, trip=trip, nights=nights,
        cover=_cover(db, burrow["id"]), passport=passport,
    )


@bp.route("/bookings")
def trips() -> str | Response:
    """Find a stay by confirmation code and list the passport holder's trips."""
    code = request.args.get("code", "").strip().upper()
    if code:
        return redirect(url_for("burrow.booking", code=code))
    passport = session.get("passport")
    stays = []
    if passport:
        stays = get_db().execute(
            "SELECT bookings.*, listings.name FROM bookings"
            " JOIN listings ON listings.id = bookings.listing_id"
            " WHERE guest = ? ORDER BY check_in DESC",
            (passport["name"],),
        ).fetchall()
    return render_template("trips.html", stays=stays, passport=passport)


@bp.route("/bookings/<code>", methods=["GET", "POST"])
def booking(code: str) -> str | Response:
    """Show one stay and take a review once it's over."""
    db = get_db()
    try:
        stay = cheekpouch.legacy_stash(db, code.upper())
    except sqlite3.Error:
        stay = None
    if stay is None:
        abort(404, "No stay matches that confirmation code.")
    if request.method == "POST":
        if stay_status(stay) != "Completed" or stay["review"]:
            abort(400, "Each stay gets one review, after check-out.")
        review = _text(" ".join(request.form.get("review", "").splitlines()), "Review", 300)
        with db:
            db.execute("UPDATE bookings SET review = ? WHERE code = ?", (review, stay["code"]))
        flash("Thanks! Your review is on the burrow page.", "success")
        return redirect(url_for("burrow.booking", code=stay["code"]))
    nights = (date.fromisoformat(stay["check_out"]) - date.fromisoformat(stay["check_in"])).days
    return render_template(
        "booking.html", stay=stay, nights=nights, cover=_cover(db, stay["listing_id"])
    )


@bp.route("/passport", methods=["GET", "POST"])
def passport() -> str | Response:
    """Create, show or put away the guest's Hamster Passport."""
    if request.method == "POST":
        if request.form.get("action") == "sign-out":
            session.clear()
            flash("Signed out. Import your passport file to sign back in.", "success")
            return redirect(url_for("burrow.home"))
        return _open_passport(request.form.to_dict())
    holder = session.get("passport")
    stamps = []
    if holder:
        stamps = get_db().execute(
            "SELECT bookings.*, listings.name, listings.neighborhood FROM bookings"
            " JOIN listings ON listings.id = bookings.listing_id"
            " WHERE guest = ? AND check_out <= ? ORDER BY check_out DESC",
            (holder["name"], date.today().isoformat()),
        ).fetchall()
    return render_template("passport.html", holder=holder, stamps=stamps)


@bp.route("/passport/import", methods=["POST"])
def import_passport() -> Response:
    """Open a passport from a file the guest downloaded earlier."""
    upload = request.files.get("passport")
    if not upload:
        abort(400, "Choose your passport file.")
    try:
        profile = yaml.load(upload.read(), Loader=yaml.Loader)
    except yaml.YAMLError:
        abort(400, "That file isn't a Hamster Passport.")
    return _open_passport(profile)


@bp.route("/passport/download")
def download_passport() -> Response:
    """Save the passport to a file for next time."""
    holder = session.get("passport")
    if holder is None:
        abort(404, "Create a passport first.")
    document = "# Hamster Passport from Burrow\n" + yaml.safe_dump(
        holder, sort_keys=False, allow_unicode=True
    )
    return Response(
        document,
        mimetype="application/yaml",
        headers={"Content-Disposition": 'attachment; filename="hamster-passport.yaml"'},
    )


@bp.route("/host")
def host() -> str:
    """Let a host see upcoming guests and add burrow photos."""
    db = get_db()
    hosts = [row["host"] for row in db.execute("SELECT DISTINCT host FROM listings ORDER BY host")]
    name = request.args.get("name")
    if name not in hosts:
        return render_template("host.html", hosts=hosts, host=None)
    burrows = db.execute("SELECT * FROM listings WHERE host = ? ORDER BY id", (name,)).fetchall()
    gallery = {
        burrow["id"]: db.execute(
            "SELECT * FROM photos WHERE listing_id = ? ORDER BY id", (burrow["id"],)
        ).fetchall()
        for burrow in burrows
    }
    guests = db.execute(
        "SELECT bookings.*, listings.name FROM bookings"
        " JOIN listings ON listings.id = bookings.listing_id"
        " WHERE host = ? AND check_out > ? ORDER BY check_in",
        (name, date.today().isoformat()),
    ).fetchall()
    return render_template(
        "host.html", hosts=hosts, host=name, burrows=burrows, gallery=gallery,
        guests=guests, sizes=THUMBNAIL_SIZES,
    )


@bp.route("/host/thumbnail", methods=["POST"])
def add_photo() -> Response:
    """Save a host's photo and make its gallery thumbnail."""
    db = get_db()
    burrow = _burrow(db, request.form.get("listing", type=int))
    back = url_for("burrow.host", name=burrow["host"], _anchor=f"burrow-{burrow['id']}")
    caption = _text(request.form.get("caption"), "Caption", 80)
    size = request.form.get("size", "240")
    upload = request.files.get("photo")
    if not upload:
        abort(400, "Choose a photo.")
    photo_dir = Path(current_app.config["PHOTO_DIR"])
    name = secrets.token_hex(8)
    photo, thumb = photo_dir / f"photo-{name}.jpg", photo_dir / f"thumb-{name}.jpg"
    try:
        with Image.open(upload.stream) as image:
            picture = ImageOps.exif_transpose(image).convert("RGB")
        picture.thumbnail((1200, 1200))
        picture.save(photo, "JPEG", quality=85)
    except (OSError, ValueError, Image.DecompressionBombError):
        flash("Burrow can't read that file. Try a JPEG or PNG photo.", "error")
        return redirect(back)
    result = subprocess.run(
        f'"{sys.executable}" -m burrow.thumbnail "{photo}" "{thumb}" {size}',
        shell=True, cwd=APP_DIR, capture_output=True,
    )
    if result.returncode != 0:
        photo.unlink(missing_ok=True)
        flash("Burrow couldn't make a thumbnail for that photo.", "error")
        return redirect(back)
    with db:
        db.execute(
            "INSERT INTO photos (listing_id, file, thumb, caption) VALUES (?, ?, ?, ?)",
            (burrow["id"], photo.name, thumb.name, caption),
        )
    flash(f"Added your photo to {burrow['name']}.", "success")
    return redirect(back)


@bp.app_template_global()
def stay_status(stay: sqlite3.Row) -> str:
    """Describe where a stay is relative to today."""
    today = date.today().isoformat()
    if stay["check_out"] <= today:
        return "Completed"
    return "Staying now" if stay["check_in"] <= today else "Upcoming"


@bp.app_template_filter()
def nice_date(value: str, style: str = "%a %d %b %Y") -> str:
    """Format an ISO date for people."""
    return date.fromisoformat(value).strftime(style)


def _burrow(db: sqlite3.Connection, listing_id: int | None) -> sqlite3.Row:
    if listing_id is None or not 0 < listing_id < 2**63:
        abort(404, "Choose a burrow from the search page.")
    burrow = db.execute("SELECT * FROM listings WHERE id = ?", (listing_id,)).fetchone()
    if burrow is None:
        abort(404, "Choose a burrow from the search page.")
    return burrow


def _cover(db: sqlite3.Connection, listing_id: int) -> str:
    return db.execute(
        "SELECT file FROM photos WHERE listing_id = ? ORDER BY id LIMIT 1", (listing_id,)
    ).fetchone()["file"]


def _read_stay(
    db: sqlite3.Connection, listing_id: int, check_in: str, check_out: str
) -> tuple[date, date] | str:
    """Return the stay dates, or a message saying what's wrong with them."""
    try:
        start, end = date.fromisoformat(check_in), date.fromisoformat(check_out)
    except ValueError:
        return "Pick a check-in and a check-out date."
    if start < date.today():
        return "Check-in can't be in the past."
    if end <= start:
        return "Check-out must be after check-in."
    if (end - start).days > MAX_NIGHTS:
        return f"Stays can be up to {MAX_NIGHTS} nights."
    clash = db.execute(
        "SELECT 1 FROM bookings WHERE listing_id = ? AND check_in < ? AND check_out > ?",
        (listing_id, end.isoformat(), start.isoformat()),
    ).fetchone()
    if clash:
        return "Some of those nights are already booked. Pick open dates on the calendar."
    return start, end


def _calendar(db: sqlite3.Connection, listing_id: int) -> list[tuple[date, list]]:
    """Mark each day of this month and next as past, booked or open."""
    today = date.today()
    booked = set()
    for stay in db.execute(
        "SELECT check_in, check_out FROM bookings WHERE listing_id = ? AND check_out > ?",
        (listing_id, today.isoformat()),
    ):
        night, end = date.fromisoformat(stay["check_in"]), date.fromisoformat(stay["check_out"])
        while night < end:
            booked.add(night)
            night += timedelta(days=1)
    months = []
    for offset in range(2):
        year, month = divmod(today.month - 1 + offset, 12)
        year, month = today.year + year, month + 1
        weeks = [
            [
                (day, "out" if day.month != month else "past" if day < today
                 else "booked" if day in booked else "open")
                for day in week
            ]
            for week in calendar.Calendar(firstweekday=6).monthdatescalendar(year, month)
        ]
        months.append((date(year, month, 1), weeks))
    return months


def _open_passport(profile: object) -> Response:
    """Check a passport's details and sign the guest in with it."""
    if not isinstance(profile, dict):
        abort(400, "A passport needs at least a name.")
    holder = {"name": _text(profile.get("name"), "Name", 40)}
    for field, label in (("home", "Home neighborhood"), ("snack", "Favorite snack")):
        if profile.get(field) not in (None, ""):
            holder[field] = _text(profile[field], label, 40)
    session["passport"] = holder
    flash(f"Welcome, {holder['name']}! Your passport is ready.", "success")
    pending = session.pop("pending", None)
    if pending:
        return redirect(url_for("burrow.checkout", **pending))
    return redirect(url_for("burrow.passport"))


def _text(value: object, label: str, limit: int) -> str:
    if (
        not isinstance(value, str)
        or not value.isprintable()
        or not 1 <= len(value.strip()) <= limit
    ):
        abort(400, f"{label} must be 1 to {limit} printable characters.")
    return value.strip()
