"""Burrow: cozy stays for small, fluffy travelers."""

import os
from pathlib import Path

from flask import Flask, Response, render_template
from werkzeug.exceptions import HTTPException

from . import db
from .views import bp


def create_app(instance_path: str | None = None) -> Flask:
    """Prepare the database, starter photos and pages for the tests."""
    if instance_path is None:
        # Intentional: `flask run` calls this without arguments. Only the tests pass a folder.
        raise RuntimeError(
            "Burrow is intentionally vulnerable sample code for scanning. It doesn't run as an app."
        )
    app = Flask(__name__, instance_path=instance_path)
    app.config.from_object("config")
    instance = Path(app.instance_path)
    (instance / "photos").mkdir(parents=True, exist_ok=True)
    app.config["DATABASE"] = str(instance / "burrow.sqlite")
    app.config["PHOTO_DIR"] = str(instance / "photos")
    key_file = instance / "session.key"
    if not key_file.exists():
        key_file.write_bytes(os.urandom(32))
    app.secret_key = key_file.read_bytes()
    db.setup(app)
    app.teardown_appcontext(db.close_db)
    app.register_blueprint(bp)
    app.register_error_handler(HTTPException, _show_error)
    return app


def _show_error(error: HTTPException) -> Response:
    response = error.get_response()
    response.set_data(render_template("error.html", error=error))
    return response
