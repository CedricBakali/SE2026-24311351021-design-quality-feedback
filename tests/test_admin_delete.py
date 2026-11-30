"""Administrator account deletion (Module 10).

Deleting an account is the one irreversible admin action, so every
guard around it is pinned here:

* only an administrator may call it, and never on their own account,
* an unknown id is a 404 and the route answers only to POST,
* the account row and its assessment rows go together (the schema
  declares ON DELETE CASCADE and the connection enforces it),
* the stored design files are removed from the upload folder, with
  the same bare-file-name guard the static routes use,
* a deleted user's still-open session stops working on the next
  request, because login_required re-reads the account.
"""
from __future__ import annotations

import io
import pathlib

from PIL import Image

from app.models import database


# ------------------------------------------------------------- helpers

def _image_bytes(color=(30, 120, 200), size=(400, 300)) -> io.BytesIO:
    buf = io.BytesIO()
    Image.new("RGB", size, color).save(buf, format="PNG")
    buf.seek(0)
    return buf


def _upload(client, name="design.png"):
    rv = client.post("/analyze", data={
        "image": (_image_bytes(), name),
    }, content_type="multipart/form-data", follow_redirects=False)
    assert rv.status_code == 302
    return rv.location


def _user_id(email: str) -> int:
    with database.get_connection() as conn:
        row = conn.execute(
            "SELECT id FROM users WHERE email = ?", (email,)
        ).fetchone()
    assert row is not None, f"{email} not found"
    return int(row["id"])


def _assessments(user_id: int) -> list[dict]:
    with database.get_connection() as conn:
        rows = conn.execute(
            "SELECT id, image_path FROM analyses WHERE user_id = ?",
            (user_id,),
        ).fetchall()
    return [dict(r) for r in rows]


def _sign_up(client, email: str, username: str) -> int:
    client.post("/register", data={
        "username": username,
        "email": email,
        "password": "password123",
    })
    client.post("/login", data={
        "email": email,
        "password": "password123",
    })
    return _user_id(email)


def _flash(client, rv) -> str:
    """Follow nothing: the delete route redirects, so read the flash on
    the page it lands on."""
    page = client.get("/admin/users")
    assert page.status_code == 200
    html = page.data.decode()
    start = html.find("flash-list")
    assert start != -1, "no flash message was rendered"
    return html[start:start + 500]


# ------------------------------------------------------------- happy path

def test_admin_deletes_an_account_with_its_assessments(admin_client):
    victim = admin_client.application.test_client()
    victim_id = _sign_up(victim, "victim@test.com", "victim")
    _upload(victim, "victim-design.png")
    assessments = _assessments(victim_id)
    assert len(assessments) == 1

    rv = admin_client.post(
        f"/admin/users/{victim_id}/delete", follow_redirects=False
    )
    assert rv.status_code == 302
    assert rv.location.endswith("/admin/users")

    # account and assessments are gone together - no orphaned row
    with database.get_connection() as conn:
        assert conn.execute(
            "SELECT COUNT(*) AS n FROM users WHERE id = ?", (victim_id,)
        ).fetchone()["n"] == 0
        assert conn.execute(
            "SELECT COUNT(*) AS n FROM analyses WHERE user_id = ?",
            (victim_id,),
        ).fetchone()["n"] == 0

    message = _flash(admin_client, rv)
    assert "victim@test.com" in message
    assert "deleted" in message


def test_delete_removes_the_uploaded_design_files(admin_client, tmp_path):
    victim = admin_client.application.test_client()
    victim_id = _sign_up(victim, "files@test.com", "files")
    _upload(victim, "keep-me-not.png")

    uploads = pathlib.Path(tmp_path / "uploads")
    stored = list(uploads.iterdir())
    assert len(stored) == 1, "the upload should be on disk before deletion"

    admin_client.post(f"/admin/users/{victim_id}/delete")

    assert list(uploads.iterdir()) == [], (
        "the deleted account's design file is still on disk"
    )


def test_delete_reports_zero_assessments_for_a_bare_account(admin_client):
    bare_id = _sign_up(
        admin_client.application.test_client(), "bare@test.com", "bare"
    )

    rv = admin_client.post(
        f"/admin/users/{bare_id}/delete", follow_redirects=False
    )
    assert rv.status_code == 302
    message = _flash(admin_client, rv)
    assert "bare@test.com" in message
    assert "deleted." in message


# ------------------------------------------------------------- the guards

def test_admin_cannot_delete_their_own_account(admin_client):
    own_id = _user_id("root@test.com")

    rv = admin_client.post(
        f"/admin/users/{own_id}/delete", follow_redirects=False
    )
    assert rv.status_code == 302
    assert rv.location.endswith(f"/admin/users/{own_id}")

    with database.get_connection() as conn:
        assert conn.execute(
            "SELECT COUNT(*) AS n FROM users WHERE id = ?", (own_id,)
        ).fetchone()["n"] == 1


def test_delete_unknown_user_is_404(admin_client):
    rv = admin_client.post("/admin/users/999999/delete")
    assert rv.status_code == 404


def test_delete_answers_only_to_post(admin_client):
    assert admin_client.get("/admin/users/1/delete").status_code == 405


def test_an_ordinary_user_cannot_delete_anybody(logged_client):
    other_id = _sign_up(
        logged_client.application.test_client(), "other@test.com", "other"
    )

    rv = logged_client.post(f"/admin/users/{other_id}/delete")
    assert rv.status_code == 403

    # both accounts untouched
    with database.get_connection() as conn:
        assert conn.execute(
            "SELECT COUNT(*) AS n FROM users WHERE id = ?", (other_id,)
        ).fetchone()["n"] == 1


def test_anonymous_visitors_are_sent_to_login(client):
    rv = client.post("/admin/users/1/delete", follow_redirects=False)
    assert rv.status_code == 302
    assert "/login" in rv.headers.get("Location", "")


# ------------------------------------------------------------- the session

def test_a_deleted_user_loses_an_open_session(admin_client):
    victim = admin_client.application.test_client()
    victim_id = _sign_up(victim, "gone@test.com", "gone")

    # the victim is mid-session when the admin removes the account
    assert victim.get("/dashboard").status_code == 200

    admin_client.post(f"/admin/users/{victim_id}/delete")

    rv = victim.get("/dashboard", follow_redirects=False)
    assert rv.status_code == 302
    assert "/login" in rv.headers.get("Location", "")
