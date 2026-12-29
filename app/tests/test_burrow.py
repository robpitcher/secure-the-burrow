"""Functional checks for Burrow's guest and host flows."""

import sqlite3
import unittest
from contextlib import closing
from datetime import date, timedelta
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from burrow import create_app


def _day(offset: int) -> str:
    return (date.today() + timedelta(days=offset)).isoformat()


class BurrowTests(unittest.TestCase):
    """Exercise the pages against a fresh, isolated instance folder."""

    def setUp(self) -> None:
        """Keep test bookings and photos out of the workshop instance."""
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = directory.name
        self.client = create_app(self.path).test_client()

    def _bookings(self) -> int:
        with closing(sqlite3.connect(Path(self.path, "burrow.sqlite"))) as db:
            return db.execute("SELECT COUNT(*) FROM bookings").fetchone()[0]

    def test_refuses_to_start_as_an_app(self) -> None:
        """Burrow is for scanning only, so a server can't create it without arguments."""
        with self.assertRaisesRegex(RuntimeError, "doesn't run as an app"):
            create_app()

    def test_search_and_suggestions(self) -> None:
        """Search matches names or neighborhoods, and suggestions link to burrows."""
        for term in ("cOtTaGe", "Clover Hollow"):
            page = self.client.get("/search", query_string={"q": term})
            self.assertIn(b"Quiet Hay Cottage", page.data)
            self.assertNotIn(b"Tube Maze Penthouse", page.data)
        suggestions = self.client.get("/search", query_string={"q": "tube", "partial": 1})
        self.assertIn(b'href="/burrows/2"', suggestions.data)
        self.assertIn(b"No burrows match", self.client.get("/search?q=absent&partial=1").data)

    def test_booking_with_passport_survives_restart(self) -> None:
        """A new guest gets a passport mid-checkout, pays and finds the trip later."""
        listing = self.client.get("/burrows/2")
        self.assertIn(b'type="date"', listing.data)
        self.assertIn(b'title="Booked"', listing.data)
        trip = {"listing": 2, "check_in": _day(40), "check_out": _day(43)}
        self.assertIn(b"Get a passport", self.client.get("/checkout", query_string=trip).data)
        back = self.client.post("/passport", data={"action": "create", "name": "Pecan"})
        self.assertIn(b"54 seeds", self.client.get(back.location).data)
        paid = self.client.post("/checkout", data=trip)
        code = paid.location.rsplit("/", 1)[-1]
        self.assertIn(b"Paid 54 seeds with SeedPay", self.client.get(paid.location).data)

        client = create_app(self.path).test_client()
        stay = client.get("/bookings", query_string={"code": code.lower()}, follow_redirects=True)
        self.assertIn(b"Pecan stays with Peanut", stay.data)
        client.post("/passport", data={"action": "create", "name": "Pecan"})
        self.assertIn(code.encode(), client.get("/bookings").data)

    def test_rejects_unavailable_dates(self) -> None:
        """Past, backwards, overlong and overlapping stays go back to the calendar."""
        self.client.post("/passport", data={"action": "create", "name": "Pecan"})
        for check_in, check_out in (
            (_day(-1), _day(2)), (_day(5), _day(4)), (_day(40), _day(71)), (_day(7), _day(8)),
        ):
            data = {"listing": 2, "check_in": check_in, "check_out": check_out}
            response = self.client.post("/checkout", data=data)
            self.assertIn("/burrows/2", response.location)
        self.assertEqual(self._bookings(), 7)
        self.assertEqual(self.client.get("/checkout?listing=99").status_code, 404)

    def test_review_opens_after_check_out(self) -> None:
        """Finished stays take one review; upcoming stays and unknown codes don't."""
        self.assertIn(b"How was your stay?", self.client.get("/bookings/NEST-07").data)
        self.client.post("/bookings/nest-07", data={"review": "Cozy and calm."})
        self.assertIn(b"Cozy and calm.", self.client.get("/burrows/1").data)
        early = self.client.post("/bookings/TUBE-18", data={"review": "Too soon"})
        self.assertEqual(early.status_code, 400)
        self.assertEqual(self.client.get("/bookings/unknown").status_code, 404)

    def test_passport_import_download_and_sign_out(self) -> None:
        """A downloaded passport opens again in a new session."""
        upload = BytesIO(b"name: Pecan\nsnack: Pumpkin seeds\n")
        self.client.post("/passport/import", data={"passport": (upload, "pecan.yaml")})
        self.assertIn(b"Pumpkin seeds", self.client.get("/passport").data)
        download = self.client.get("/passport/download")
        self.assertIn("attachment", download.headers["Content-Disposition"])

        client = create_app(self.path).test_client()
        client.post("/passport/import", data={"passport": (BytesIO(download.data), "p.yaml")})
        self.assertIn(b"Pumpkin seeds", client.get("/passport").data)
        for content in (b"- just a list\n", b"name: ' '\n", b"name: [unclosed\n"):
            result = client.post(
                "/passport/import", data={"passport": (BytesIO(content), "bad.yaml")}
            )
            self.assertEqual(result.status_code, 400)
        client.post("/passport", data={"action": "sign-out"})
        self.assertEqual(client.get("/passport/download").status_code, 404)

    def test_host_adds_photo_with_thumbnail(self) -> None:
        """Hosts see upcoming guests, and new photos get a gallery thumbnail."""
        self.assertIn(b"Mochi", self.client.get("/host?name=Pip").data)
        image = BytesIO()
        Image.new("RGB", (600, 300), "orange").save(image, "PNG")
        image.seek(0)
        data = {"listing": 3, "caption": "Clover at dawn", "size": "160", "photo": (image, "a.png")}
        response = self.client.post("/host/thumbnail", data=data)
        self.assertIn("/host?name=Pip", response.location)
        self.assertIn(b"Clover at dawn", self.client.get("/burrows/3").data)
        [thumb] = Path(self.path, "photos").glob("thumb-*.jpg")
        with Image.open(thumb) as picture:
            self.assertEqual(picture.size, (160, 106))

        data = {"listing": 3, "caption": "Oops", "size": "160", "photo": (BytesIO(b"no"), "b.png")}
        failed = self.client.post("/host/thumbnail", data=data, follow_redirects=True)
        self.assertIn(b"can&#39;t read that file", failed.data)

    def test_photos_and_older_database(self) -> None:
        """Photos are served by name, and an older database is rebuilt."""
        with self.client.get("/photos?file=cedar-outside.svg") as photo:
            self.assertEqual(photo.mimetype, "image/svg+xml")
        self.assertEqual(self.client.get("/photos?file=missing.svg").status_code, 404)
        with TemporaryDirectory() as old:
            with closing(sqlite3.connect(Path(old, "burrow.sqlite"))) as db:
                db.execute("CREATE TABLE bookings (code TEXT PRIMARY KEY, nights INTEGER)")
            client = create_app(old).test_client()
            self.assertEqual(client.get("/bookings/TUBE-18").status_code, 200)
