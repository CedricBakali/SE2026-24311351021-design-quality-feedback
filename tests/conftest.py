"""Shared pytest fixtures: isolated DB + Flask test client.

Each test gets a FRESH temporary database so the real
app/models/designscore.db is never touched.
"""
from __future__ import annotations

import importlib.util
import os
import pathlib

import pytest

from app.models import database

# The web app starts a background warm-up of the pre-trained CLIP model.
# Tests must NOT do that: it costs ~30 s and ~1 GB per run, and several
# tests deliberately simulate the AI being unavailable. Set before app.py
# is ever imported (see _load_app below).
os.environ["DESIGNSCORE_CLIP_WARMUP"] = "0"

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load_app():
    spec = importlib.util.spec_from_file_location(
        "main_app_under_test", str(ROOT / "app.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.app.config.update(TESTING=True)
    return module


@pytest.fixture()
def tmp_db(tmp_path, monkeypatch):
    """Point the database module at a temp file and init schema."""
    monkeypatch.setattr(database, "DB_PATH", str(tmp_path / "test.db"))
    database.init_db()
    return database


@pytest.fixture()
def test_app(tmp_db, tmp_path, monkeypatch):
    module = _load_app()
    # Isolate uploads too: without this every pytest run writes real images
    # into the project's static/uploads folder, where they later appear as
    # bogus examples on the Train AI labelling page.
    uploads = tmp_path / "uploads"
    uploads.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(module, "UPLOAD_DIR", str(uploads))
    # The admin delete route resolves uploads from its own module (it
    # cannot import app.py without a cycle), so point that copy at the
    # same temp folder.
    from app.routes import admin as admin_routes
    from app.routes import training as training_routes

    monkeypatch.setattr(admin_routes, "UPLOAD_DIR", str(uploads))
    monkeypatch.setattr(training_routes, "UPLOADS", str(uploads))
    return module.app


@pytest.fixture()
def client(test_app):
    return test_app.test_client()


@pytest.fixture()
def logged_client(client):
    client.post("/register", data={
        "username": "tester",
        "email": "tester@test.com",
        "password": "password123",
    })
    client.post("/login", data={
        "email": "tester@test.com",
        "password": "password123",
    })
    return client


@pytest.fixture()
def admin_client(test_app, tmp_db):
    """A logged-in administrator.

    The account is promoted straight in the database - the same place the
    role is read from at request time - then logged in again so the
    session cookie carries the role too. Used to prove the technical
    sections appear for admins and for nobody else.
    """
    client = test_app.test_client()
    client.post("/register", data={
        "username": "root",
        "email": "root@test.com",
        "password": "password123",
    })
    with tmp_db.get_connection() as conn:
        conn.execute(
            "UPDATE users SET role = 'admin' WHERE email = ?",
            ("root@test.com",),
        )
    client.post("/logout")
    client.post("/login", data={
        "email": "root@test.com",
        "password": "password123",
    })
    return client
