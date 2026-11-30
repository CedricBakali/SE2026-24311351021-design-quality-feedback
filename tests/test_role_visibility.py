"""Role-aware presentation: what each account type is allowed to read.

The requirement is that an ordinary user sees ONE combined score, the
quality level, the usage suitability, the plain-English positives and
improvements and the final recommendation - and never the CV / CLIP /
NIMA component scores, the eight principle scores or the model
explanations. Administrators keep all of it.

The switch is ``_show_details()`` in app.py, which re-reads the account
role from the DATABASE on every request. These tests prove:

* the two views differ for the SAME stored assessment;
* the role is not taken from the session cookie, so a demotion applies
  immediately;
* the HTML report and the downloaded PDF agree with each other;
* nobody can read somebody else's assessment, admin or not.
"""
from __future__ import annotations

import io
import re

# Section headings shared by the HTML pages and the PDF.
ORDINARY_NEEDLES = (
    "Overall Design Score",
    "Where This Design Will Work Best",
    "What Is Working Well",
    "Recommendation",
)

# Technical material the role-gated HTML sections must contain for an
# administrator - and must never contain for anybody else.
PAGE_TECHNICAL_NEEDLES = (
    "Technical AI Details",
    "Design Principle Scores",
    "Combined score breakdown",
    "CLIP aesthetic estimate",
    "openai/clip-vit-base-patch32",
)

# Everything an ordinary reader must never receive, including the
# technical headings that only the PDF's component table adds.
FORBIDDEN_FOR_ORDINARY = PAGE_TECHNICAL_NEEDLES + (
    "Category scores for each principle",
    "Design Quality Score",
    "AI Aesthetic Opinion",
    "AI Assessment Summary",
)

# The PDF's technical sections add a few headings the HTML pages do not.
PDF_TECHNICAL_NEEDLES = PAGE_TECHNICAL_NEEDLES + (
    "Design Quality Score",
    "AI Aesthetic Opinion",
    "AI Assessment Summary",
)

# Alias kept for the "not on an ordinary page" checks.
TECHNICAL_NEEDLES = FORBIDDEN_FOR_ORDINARY


def _has(haystack: str, needle: str) -> bool:
    """Case-insensitive: the HTML uses sentence case, the PDF title case."""
    return needle.lower() in haystack.lower()


def _with_ai(monkeypatch, score=61, available=True):
    from app.ai import clip_analyzer

    def fake(_path):
        return {
            "score": score,
            "model": "openai/clip-vit-base-patch32",
            "label": "CLIP (OpenAI CLIP)",
            "available": available,
            "explanation": "stub explanation",
            "impressions": [
                {"label": "Overall design quality",
                 "positive_probability": 0.61},
            ],
            "confidence": 0.61,
            "positive_probability": (score or 0) / 100.0,
        }

    monkeypatch.setattr(clip_analyzer, "analyze_with_ai", fake)


def _upload(client, name="role.png", colour=(70, 110, 170)):
    from PIL import Image

    buf = io.BytesIO()
    Image.new("RGB", (640, 480), colour).save(buf, format="PNG")
    buf.seek(0)
    rv = client.post("/analyze", data={"image": (buf, name)},
                     content_type="multipart/form-data",
                     follow_redirects=False)
    assert rv.status_code == 302, rv.status_code
    assert rv.location.startswith("/result/")
    return int(rv.location.rsplit("/", 1)[1])


def _pdf_text(data: bytes) -> str:
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(data))
    text = " ".join((page.extract_text() or "") for page in reader.pages)
    return re.sub(r"\s+", " ", text)


def _db_user_id(email: str) -> int:
    from app.models import database
    with database.get_connection() as conn:
        row = conn.execute(
            "SELECT id FROM users WHERE email = ?", (email,)
        ).fetchone()
    assert row is not None
    return int(row["id"])


# ------------------------------------------------------- ordinary user

def test_ordinary_result_page_has_no_technical_content(client, logged_client,
                                                       monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client)

    html = logged_client.get(f"/result/{aid}").data.decode()
    for needle in ORDINARY_NEEDLES:
        assert _has(html, needle), needle
    for needle in FORBIDDEN_FOR_ORDINARY:
        assert not _has(html, needle), needle


def test_ordinary_report_page_has_no_technical_content(client, logged_client,
                                                       monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client)

    html = logged_client.get(f"/report/{aid}").data.decode()
    for needle in ORDINARY_NEEDLES:
        assert _has(html, needle), needle
    for needle in FORBIDDEN_FOR_ORDINARY:
        assert not _has(html, needle), needle


def test_ordinary_pdf_has_no_technical_content(client, logged_client,
                                               monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client)

    rv = logged_client.get(f"/report/{aid}/download")
    assert rv.mimetype == "application/pdf"
    text = _pdf_text(rv.data)
    for needle in ORDINARY_NEEDLES:
        assert _has(text, needle), needle
    for needle in TECHNICAL_NEEDLES:
        assert not _has(text, needle), needle


def test_ordinary_pages_never_show_component_scores(logged_client,
                                                    monkeypatch):
    """Dashboard, history and profile speak in combined scores only."""
    _with_ai(monkeypatch)
    _upload(logged_client)

    for url in ("/dashboard", "/history", "/profile"):
        html = logged_client.get(url).data.decode()
        for needle in ("AI Aesthetic Opinion", "Design Quality Score",
                       "Technical AI Details", "Category scores"):
            assert needle not in html, f"{needle} in {url}"
        assert "Combined score" in html or "combined" in html.lower(), url


# ----------------------------------------------------------- administrator

def test_admin_result_page_shows_the_technical_detail(admin_client,
                                                      monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(admin_client, "admin.png")

    html = admin_client.get(f"/result/{aid}").data.decode()
    for needle in ORDINARY_NEEDLES:
        assert _has(html, needle), needle
    for needle in PAGE_TECHNICAL_NEEDLES:
        assert _has(html, needle), needle
    # The component breakdown carries the weights actually applied.
    assert _has(html, "Combined score breakdown")
    assert "Weight" in html


def test_admin_report_page_shows_the_technical_detail(admin_client,
                                                      monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(admin_client, "admin2.png")

    html = admin_client.get(f"/report/{aid}").data.decode()
    for needle in PAGE_TECHNICAL_NEEDLES:
        assert _has(html, needle), needle
    assert _has(html, "Feedback by category")


def test_admin_pdf_carries_the_technical_detail(admin_client, monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(admin_client, "admin3.png")

    rv = admin_client.get(f"/report/{aid}/download")
    assert rv.mimetype == "application/pdf"
    text = _pdf_text(rv.data)
    for needle in PDF_TECHNICAL_NEEDLES:
        assert _has(text, needle), needle
    assert _has(text, "Combined Score Breakdown")
    # ...and it still carries the ordinary sections too.
    for needle in ORDINARY_NEEDLES:
        assert _has(text, needle), needle


def test_admin_sees_the_combined_score_too(admin_client, monkeypatch):
    """The technical view is an addition to the ordinary sections, not a
    replacement for them - an administrator still reads the same report."""
    _with_ai(monkeypatch)
    aid = _upload(admin_client, "shared.png")

    html = admin_client.get(f"/result/{aid}").data.decode()
    assert "Overall Design Score" in html
    assert "Technical AI Details" in html
    assert "What is working well" in html


# --------------------------------------------------- role from the DB

def test_role_is_read_from_the_database_not_the_session(admin_client,
                                                        monkeypatch):
    """Demoting an account hides the technical block on the very next
    request - the role is never trusted from the session cookie."""
    _with_ai(monkeypatch)
    aid = _upload(admin_client, "demote.png")

    before = admin_client.get(f"/result/{aid}").data.decode()
    assert "Technical AI Details" in before

    from app.models import database
    with database.get_connection() as conn:
        conn.execute(
            "UPDATE users SET role = 'user' WHERE email = ?",
            ("root@test.com",),
        )

    after = admin_client.get(f"/result/{aid}").data.decode()
    assert "Technical AI Details" not in after
    assert "Overall Design Score" in after


def test_promoting_an_account_grants_the_detail(logged_client, monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "promote.png")

    before = logged_client.get(f"/result/{aid}").data.decode()
    assert "Technical AI Details" not in before

    from app.models import database
    with database.get_connection() as conn:
        conn.execute(
            "UPDATE users SET role = 'admin' WHERE email = ?",
            ("tester@test.com",),
        )

    after = logged_client.get(f"/result/{aid}").data.decode()
    assert "Technical AI Details" in after


# ----------------------------------------------------------- permissions

def test_admin_can_open_anybody_result_report_and_pdf(admin_client,
                                                      logged_client,
                                                      monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "theirs.png")

    assert admin_client.get(f"/result/{aid}").status_code == 200
    assert admin_client.get(f"/report/{aid}").status_code == 200
    rv = admin_client.get(f"/report/{aid}/download")
    assert rv.status_code == 200
    assert rv.mimetype == "application/pdf"


def test_ordinary_user_cannot_open_another_users_anything(
        test_app, logged_client, monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "mine.png")

    other = test_app.test_client()
    other.post("/register", data={
        "username": "intruder", "email": "intruder@test.com",
        "password": "password123",
    })
    other.post("/login", data={"email": "intruder@test.com",
                               "password": "password123"})

    assert other.get(f"/result/{aid}").status_code == 404
    assert other.get(f"/report/{aid}").status_code == 404
    assert other.get(f"/report/{aid}/download").status_code == 404


def test_missing_analysis_is_404_for_admin_too(admin_client):
    assert admin_client.get("/result/999999").status_code == 404
    assert admin_client.get("/report/999999").status_code == 404


# -------------------------------------------------------- old records

def test_old_record_without_combined_score_is_handled_safely(
        logged_client, monkeypatch):
    """A record saved before combined scoring shows an explanation, not a
    number invented afterwards, and it is never back-filled."""
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "legacy.png")

    from app.models import database
    with database.get_connection() as conn:
        conn.execute(
            "UPDATE analyses SET combined_score = NULL,"
            " combined_level = NULL, combined_meta = NULL,"
            " suitability = NULL WHERE id = ?",
            (aid,),
        )

    html = logged_client.get(f"/result/{aid}").data.decode()
    assert "before combined scoring" in html
    assert "Overall Design Score" in html
    assert "not available for assessments" in html.lower() or \
        "not available" in html.lower()

    record = database.get_analysis(aid, _db_user_id("tester@test.com"))
    assert record["combined_score"] is None
    assert record["suitability"] is None

    # The plain-English feedback is still derivable from the stored
    # categories, so the report is not empty.
    assert "What is working well" in html
    assert "Recommendation" in html


def test_history_renders_old_and_new_records_together(logged_client,
                                                      monkeypatch):
    _with_ai(monkeypatch)
    new_id = _upload(logged_client, "new-one.png")
    old_id = _upload(logged_client, "old-one.png")

    from app.models import database
    with database.get_connection() as conn:
        conn.execute(
            "UPDATE analyses SET combined_score = NULL,"
            " combined_level = NULL, combined_meta = NULL,"
            " suitability = NULL WHERE id = ?",
            (old_id,),
        )

    html = logged_client.get("/history").data.decode()
    assert "new-one.png" in html
    assert "old-one.png" in html
    assert "Assessed before combined scoring" in html
