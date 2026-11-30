"""Every page must render with a real combined score behind it.

The dashboard, history and profile pages were switched from the old
overall/grade figures to the combined score and quality level. Nothing
else in the suite loads all three with a live analysis attached, so a
broken reference in one of those templates would only show up in the
browser. These tests render each one for an ordinary user and for an
administrator, and pin the wording that replaced the old numbers.

Old rows predate combined scoring: they must be labelled as such rather
than given an invented score.
"""
from __future__ import annotations

import io


def _upload(client, name="page.png", colour=(40, 90, 160), size=(900, 600)):
    from PIL import Image
    buf = io.BytesIO()
    Image.new("RGB", size, colour).save(buf, format="PNG")
    buf.seek(0)
    return client.post("/analyze", data={"image": (buf, name)},
                       content_type="multipart/form-data")


def _combined_body(client):
    """Fetch dashboard, history and profile for a logged-in user."""
    return {url: client.get(url) for url in
            ("/dashboard", "/history", "/profile")}


def test_dashboard_history_and_profile_render(logged_client):
    rv = _upload(logged_client)
    assert rv.status_code == 302, rv.data[:500]

    pages = _combined_body(logged_client)
    for url, r in pages.items():
        assert r.status_code == 200, (url, r.data[:800])
        body = r.data.decode()
        # The statistic is now the combined one, not the old overall.
        assert "Average combined score" in body, url
        # ...and no component score leaks onto a page an ordinary user sees.
        for word in ("CLIP zero-shot", "NIMA", "Design Quality Score",
                     "Technical AI Details", "AI Aesthetic Opinion"):
            assert word not in body, (url, word)

    # The history rows carry the stored number and its level.
    history = pages["/history"].data.decode()
    assert str(_upload_score(logged_client)) in history
    assert "Assessed before combined scoring" not in history


def _upload_score(client):
    """Read the combined score just saved for the newest analysis."""
    from app.models import database
    with database.get_connection() as conn:
        row = conn.execute(
            "SELECT combined_score FROM analyses ORDER BY id DESC LIMIT 1"
        ).fetchone()
    assert row is not None and row["combined_score"] is not None
    return row["combined_score"]


def test_dashboard_and_history_render_for_an_administrator(admin_client):
    """The same pages must not break for an account with no analyses."""
    for url, r in _combined_body(admin_client).items():
        assert r.status_code == 200, (url, r.data[:800])
        body = r.data.decode()
        # No analyses yet: the tile says so rather than inventing a 0.
        assert ("Average combined score" in body
                or "No combined score yet" in body), url
        if url == "/dashboard":
            assert "No combined score yet" in body


def test_history_labels_a_row_from_before_combined_scoring(
        client, logged_client, tmp_db):
    """A legacy row is labelled, never given a score it never had."""
    from app.models import database

    # Insert an assessment the way pre-migration code would have left it:
    # every combined column still NULL.
    with tmp_db.get_connection() as conn:
        conn.execute(
            "INSERT INTO analyses (user_id, filename, image_path, overall, "
            "grade, palette, categories, created_at) "
            "VALUES (?,?,?,?,?,?,?,?)",
            (_current_user_id(logged_client), "old.png",
             "static/uploads/old.png", 74, "B", "[]", "[]",
             "2024-01-01 00:00:00"),
        )

    body = logged_client.get("/history").data.decode()
    assert "Assessed before combined scoring" in body
    # It is counted separately rather than averaged in as a zero.
    assert "predate combined scoring" in body


def _current_user_id(client):
    from app.models import database
    with database.get_connection() as conn:
        row = conn.execute(
            "SELECT id FROM users WHERE email = ?", ("tester@test.com",)
        ).fetchone()
    return row["id"]


def test_ordinary_result_and_report_stay_free_of_technical_score_names(
        logged_client):
    """The two pages a designer actually reads, end to end."""
    rv = _upload(logged_client, "clean.png", (120, 60, 160))
    rid = rv.location.rstrip("/").split("/")[-1]

    for url in (f"/result/{rid}", f"/report/{rid}"):
        r = logged_client.get(url)
        assert r.status_code == 200, url
        body = r.data.decode()
        assert "Overall Design Score" in body, url
        # The suitability section, whatever the capitalisation.
        assert "here this design will work best" in body.lower(), url
        assert "recommendation" in body.lower(), url
        for word in ("CLIP zero-shot", "Design Quality Score",
                     "Technical AI Details", "AI Aesthetic Opinion",
                     "Computer-vision analysis"):
            assert word not in body, (url, word)

    # The download is still a genuine PDF for an ordinary reader.
    pdf = logged_client.get(f"/report/{rid}/download")
    assert pdf.status_code == 200
    assert pdf.mimetype == "application/pdf"
    assert pdf.data[:5] == b"%PDF-"
