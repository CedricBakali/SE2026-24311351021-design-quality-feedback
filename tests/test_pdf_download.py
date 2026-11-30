"""Download Report must produce a genuine PDF.

Regression cover for the bug where ``/report/<id>/download`` rendered
``analysis/report.html`` and returned it with ``mimetype="text/html"`` plus
an ``attachment`` header, so the browser saved markup named ``.html`` while
the button promised a PDF. Nothing had ever generated a PDF.

These tests pin down the whole contract: status, MIME type, PDF signature,
filename, real assessment content, the role-aware split between the
ordinary document and the technical one, ownership, and the report page
still rendering.
"""
from __future__ import annotations

import io

from app.ai import clip_analyzer, nima_analyzer
from app.models import database


DOWNLOAD = "/report/{aid}/download"


# ------------------------------------------------------------- helpers

def _upload(client, name="design.png", colour=(200, 60, 60)):
    from PIL import Image

    buf = io.BytesIO()
    Image.new("RGB", (320, 240), colour).save(buf, format="PNG")
    buf.seek(0)
    return client.post("/analyze", data={"image": (buf, name)},
                       content_type="multipart/form-data",
                       follow_redirects=False)


def _analysis_id(rv) -> int:
    assert rv.status_code == 302, rv.status_code
    assert rv.location.startswith("/result/")
    return int(rv.location.rsplit("/", 1)[1])


def _patch_clip(monkeypatch, score=68):
    payload = {
        "score": score,
        "model": "openai/clip-vit-base-patch32",
        "label": "CLIP (OpenAI CLIP)",
        "available": score is not None,
        "explanation": "stub explanation",
        "impressions": [
            {"label": "Overall design quality",
             "positive_probability": (score or 0) / 100.0},
        ],
        "confidence": 0.5,
        "positive_probability": (score or 0) / 100.0,
    }
    monkeypatch.setattr(clip_analyzer, "analyze_with_ai",
                        lambda _path: payload)


def _patch_nima(monkeypatch, score=5.2):
    payload = {
        "available": True,
        "score": score,
        "model": nima_analyzer.MODEL_ID,
        "label": nima_analyzer.MODEL_LABEL,
        "reason": "ok",
        "seconds": 0.4,
        "top_rating": 5,
    }
    monkeypatch.setattr(nima_analyzer, "analyze_with_nima",
                        lambda _path: payload)


def _record(analysis_id: int) -> dict:
    row = database.get_analysis_by_id(analysis_id)
    assert row is not None
    return row


def _uid(email: str) -> int:
    with database.get_connection() as conn:
        row = conn.execute("SELECT id FROM users WHERE email = ?",
                           (email,)).fetchone()
    assert row is not None, email
    return int(row["id"])


def _pdf_text(data: bytes) -> str:
    """Readable text in a PDF, with runs of whitespace collapsed.

    A PDF draws each line as a positioned fragment, so the same sentence
    comes back split wherever the page width fell. Folding the whitespace
    lets a test assert on a phrase instead of on a line break.
    """
    import re

    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(data))
    text = " ".join((page.extract_text() or "") for page in reader.pages)
    return re.sub(r"\s+", " ", text)


def _prepared(client, monkeypatch, name="design.png", colour=(210, 120, 40)):
    """A stored assessment with CLIP and NIMA scores in place."""
    _patch_clip(monkeypatch, score=68)
    _patch_nima(monkeypatch, score=5.2)
    return _analysis_id(_upload(client, name, colour))


# ------------------------------------------------ 1-4: the HTTP contract

def test_download_returns_http_200(client, logged_client, monkeypatch):
    aid = _prepared(logged_client, monkeypatch)
    assert logged_client.get(DOWNLOAD.format(aid=aid)).status_code == 200


def test_download_content_type_is_application_pdf(client, logged_client,
                                                  monkeypatch):
    aid = _prepared(logged_client, monkeypatch, name="mime.png",
                    colour=(40, 90, 170))
    rv = logged_client.get(DOWNLOAD.format(aid=aid))

    assert rv.mimetype == "application/pdf"
    assert rv.headers["Content-Type"].startswith("application/pdf")
    # ...and not the text/html it used to be.
    assert rv.mimetype != "text/html"


def test_download_body_starts_with_the_pdf_signature(client, logged_client,
                                                      monkeypatch):
    aid = _prepared(logged_client, monkeypatch, name="sig.png",
                    colour=(170, 60, 90))
    rv = logged_client.get(DOWNLOAD.format(aid=aid))

    assert rv.data[:5] == b"%PDF-", rv.data[:16]


def test_download_filename_ends_in_pdf(client, logged_client, monkeypatch):
    aid = _prepared(logged_client, monkeypatch, name="name.png",
                    colour=(60, 160, 110))
    rv = logged_client.get(DOWNLOAD.format(aid=aid))

    disposition = rv.headers["Content-Disposition"]
    assert "attachment" in disposition
    assert "DesignScore_Assessment_Report.pdf" in disposition
    assert disposition.rstrip().endswith(".pdf")


def test_download_is_a_real_pdf_not_renamed_html(client, logged_client,
                                                  monkeypatch):
    """The body must be PDF objects, never the report's markup."""
    aid = _prepared(logged_client, monkeypatch, name="real.png",
                    colour=(120, 120, 40))
    rv = logged_client.get(DOWNLOAD.format(aid=aid))

    assert rv.data[:5] == b"%PDF-"
    assert b"<!DOCTYPE" not in rv.data
    assert b"<style>" not in rv.data
    assert b"Content-Disposition: attachment" not in rv.data


# ------------------------------- 5: the actual assessment is in the file

def test_download_carries_the_full_assessment(client, logged_client,
                                              monkeypatch):
    aid = _prepared(logged_client, monkeypatch, name="full.png",
                    colour=(35, 120, 180))
    record = _record(aid)
    rv = logged_client.get(DOWNLOAD.format(aid=aid))
    text = _pdf_text(rv.data)

    # Report title and assessment date.
    assert "Design Assessment Report" in text
    import datetime
    stamp = datetime.datetime.fromisoformat(record["created_at"])
    assert f"Assessed on {stamp.day} {stamp.strftime('%B %Y')}" in text
    assert f"Report #{aid}" in text

    # The ONE combined score, with its quality level.
    assert record["combined_score"] is not None
    assert f"{int(record['combined_score'])}/100" in text
    assert record["combined_level"] in text
    assert "Overall Design Score" in text

    # The four usage categories, each with its own outcome.
    assert "Where This Design Will Work Best" in text
    for category in record["suitability"]["categories"]:
        assert category["name"] in text, category["name"]
        assert category["outcome"] in text, category["outcome"]

    # Plain-English positives, prioritised improvements, recommendation.
    assert "What Is Working Well" in text
    assert ("Things to Improve" in text
            or "Nothing to Improve Right Now" in text)
    assert "Recommendation" in text

    # An ordinary reader's PDF never carries the technical material:
    # no component scores, no principle scores, no model identifiers.
    assert "Design Principle Scores" not in text
    assert "Category scores for each principle" not in text
    assert "AI Assessment Summary" not in text
    assert "Technical AI Details" not in text
    assert "openai/clip-vit-base-patch32" not in text
    assert "AI Aesthetic Opinion" not in text
    assert "Design Quality Score" not in text
    assert "Strengths" not in text
    assert "Areas to Improve" not in text

    # The uploaded design itself, where practical.
    from pypdf import PdfReader
    reader = PdfReader(io.BytesIO(rv.data))
    assert sum(len(list(page.images)) for page in reader.pages) >= 1


def test_administrator_pdf_keeps_the_three_components_apart(admin_client,
                                                            monkeypatch):
    """The technical document still reports CV, CLIP and NIMA separately.

    Each component keeps its own label and its own scale, the weights that
    were applied are printed, and the wording states plainly that they are
    blended into the single combined score rather than silently averaged.
    """
    aid = _prepared(admin_client, monkeypatch, name="three.png",
                    colour=(200, 130, 60))
    record = _record(aid)
    text = _pdf_text(admin_client.get(DOWNLOAD.format(aid=aid)).data)

    # Each component names itself and the scale it is measured on.
    assert "Design Quality Score" in text
    assert "Computer-vision analysis (0-100)" in text
    assert "AI Aesthetic Opinion" in text
    assert "CLIP zero-shot (0-100)" in text
    assert "Second Opinion - NIMA" in text
    assert "native 0-10" in text

    # All three numbers are present as themselves...
    assert f"{int(record['overall'])}/100" in text
    assert "68/100" in text
    assert "5.2/10" in text

    # ...and the report states how they reach the combined score.
    assert "never added, averaged or combined" not in text
    assert "blended into the single Overall Design Score" in text
    assert "Combined Score Breakdown" in text

    # The technical document still carries the ordinary sections too.
    assert "Overall Design Score" in text
    assert "Where This Design Will Work Best" in text
    assert "Technical AI Details" in text
    assert "openai/clip-vit-base-patch32" in text


# ------------------------------------- 6: only the owner (or an admin)

def test_anonymous_visitor_is_sent_to_login(client):
    # Requesting only `client` yields a fresh session that never logged in.
    assert client.get(DOWNLOAD.format(aid=1)).status_code == 302


def test_another_user_cannot_download_someone_elses_report(test_app,
                                                           logged_client,
                                                           monkeypatch):
    aid = _prepared(logged_client, monkeypatch, name="private.png",
                    colour=(70, 70, 70))

    other = test_app.test_client()
    other.post("/register", data={"username": "nosy", "email": "nosy@test.com",
                                  "password": "password123"})
    other.post("/login", data={"email": "nosy@test.com",
                               "password": "password123"})

    # 404, not 403: another user must not even learn the report exists.
    rv = other.get(DOWNLOAD.format(aid=aid))
    assert rv.status_code == 404
    assert rv.data[:5] != b"%PDF-"


def test_missing_report_is_404(logged_client):
    assert logged_client.get(DOWNLOAD.format(aid=999999)).status_code == 404


def test_administrator_may_download_any_report(test_app, logged_client,
                                               monkeypatch):
    aid = _prepared(logged_client, monkeypatch, name="foradmin.png",
                    colour=(150, 60, 160))

    admin = test_app.test_client()
    admin.post("/register", data={"username": "boss", "email": "boss@test.com",
                                  "password": "password123"})
    admin.post("/login", data={"email": "boss@test.com",
                               "password": "password123"})
    with database.get_connection() as conn:
        conn.execute("UPDATE users SET role = 'admin' WHERE email = ?",
                     ("boss@test.com",))

    # The role is read from the database, so the promotion applies at once.
    rv = admin.get(DOWNLOAD.format(aid=aid))
    assert rv.status_code == 200
    assert rv.mimetype == "application/pdf"
    assert rv.data[:5] == b"%PDF-"

    # Demote again and the same session loses the privilege immediately.
    with database.get_connection() as conn:
        conn.execute("UPDATE users SET role = 'user' WHERE email = ?",
                     ("boss@test.com",))
    assert admin.get(DOWNLOAD.format(aid=aid)).status_code == 404


# -------------------------------- 7: nothing else regressed

def test_report_page_still_renders_as_html(client, logged_client,
                                           monkeypatch):
    aid = _prepared(logged_client, monkeypatch, name="viewable.png",
                    colour=(90, 40, 130))
    rv = logged_client.get(f"/report/{aid}")

    assert rv.status_code == 200
    assert rv.mimetype == "text/html"
    html = rv.data.decode()
    assert "<!DOCTYPE html>" in html
    assert "Design Assessment Report" in html
    assert "Overall Design Score" in html
    # The principle scores sit behind the role gate, not on this page.
    assert "Design Principle Scores" not in html


def test_report_page_still_links_to_the_pdf_endpoint(client, logged_client,
                                                     monkeypatch):
    """The button points at the download endpoint, not at the page itself."""
    aid = _prepared(logged_client, monkeypatch, name="linked.png",
                    colour=(10, 140, 90))

    html = logged_client.get(f"/report/{aid}").data.decode()
    assert "Download Report" in html
    assert f'href="/report/{aid}/download"' in html

    # The result page is where an upload lands, so it carries the download
    # button as well as the link over to the full report.
    result = logged_client.get(f"/result/{aid}").data.decode()
    assert f'href="/report/{aid}"' in result
    assert "View Full Report" in result
    assert "Download Report" in result
    assert f'href="/report/{aid}/download"' in result


def test_download_still_works_when_an_ai_is_unavailable(client, logged_client,
                                                        monkeypatch):
    """A missing model must not stop the file the user asked for."""
    _patch_clip(monkeypatch, score=None)
    monkeypatch.setattr(
        nima_analyzer, "analyze_with_nima",
        lambda _p: {"available": False, "score": None,
                    "model": nima_analyzer.MODEL_ID,
                    "label": nima_analyzer.MODEL_LABEL,
                    "reason": "weights off", "seconds": 0.0,
                    "top_rating": None})
    aid = _analysis_id(_upload(logged_client, "noai.png", (200, 200, 40)))

    rv = logged_client.get(DOWNLOAD.format(aid=aid))
    assert rv.status_code == 200
    assert rv.data[:5] == b"%PDF-"

    # The combined score still exists: the rule-based component alone is
    # enough, and the two missing ones are recorded as missing rather
    # than averaged in as zero.
    record = _record(aid)
    assert record["ai_score"] is None
    assert record["nima_score"] is None
    assert record["combined_score"] is not None
    assert record["combined_meta"]["partial"] is True
    assert set(record["combined_meta"]["missing"]) >= {"clip", "nima"}

    text = _pdf_text(rv.data)
    assert "Overall Design Score" in text
    assert f"{int(record['combined_score'])}/100" in text
    # The raw component status rows are role-gated, so they are not here.
    assert "could not look at this design" not in text
    assert "Not available" not in text
    assert "Technical AI Details" not in text
    # The rule-based assessment is still the substance of the file.
    assert "Where This Design Will Work Best" in text
    assert "What Is Working Well" in text
