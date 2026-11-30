"""User-facing results experience: wording, full report, download, nav.

These tests guard the presentation layer for an ORDINARY user. They never
change a score: the rule-based score stays the mean of the category
scores, the AI score stays whatever clip_analyzer returned, and the
combined score is computed from those by app/services/combined.py.

Role-gated technical content - component scores, the eight principle
scores, model identifiers - is covered in tests/test_role_visibility.py.
"""
from __future__ import annotations

import io


def _png_upload(client, name="design.png", colour=(200, 60, 60)):
    from PIL import Image

    buf = io.BytesIO()
    Image.new("RGB", (300, 220), colour).save(buf, format="PNG")
    buf.seek(0)
    return client.post("/analyze", data={"image": (buf, name)},
                       content_type="multipart/form-data",
                       follow_redirects=False)


def _analysis_id(rv) -> int:
    assert rv.status_code == 302
    assert rv.location.startswith("/result/")
    return int(rv.location.rsplit("/", 1)[1])


def pdf_text(data: bytes) -> str:
    """The readable text inside a generated PDF, with runs of whitespace
    collapsed.

    PDF draws each line as a positioned fragment, so the same sentence
    comes back split differently depending on the page width. Folding the
    whitespace lets a test assert on a phrase rather than on a line break.
    """
    import re

    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(data))
    text = " ".join((page.extract_text() or "") for page in reader.pages)
    return re.sub(r"\s+", " ", text)


def _fake_ai(score=44, available=True):
    return {
        "score": score,
        "model": "openai/clip-vit-base-patch32",
        "label": "CLIP (OpenAI CLIP)",
        "available": available,
        "explanation": "stub explanation",
        "impressions": [
            {"label": "Overall design quality", "positive_probability": 0.44},
            {"label": "Attractiveness", "positive_probability": 0.69},
            {"label": "Professionalism", "positive_probability": 0.18},
            {"label": "Attention-grabbing", "positive_probability": 0.37},
        ],
        "confidence": 0.44,
        "positive_probability": (score or 0) / 100.0,
    }


def _with_ai(monkeypatch, score=44, available=True):
    from app.ai import clip_analyzer
    monkeypatch.setattr(clip_analyzer, "analyze_with_ai",
                        lambda _path: _fake_ai(score=score, available=available))


# --------------------------------------------------------------- wording

def test_result_page_never_shows_raw_lean_language(client, logged_client,
                                                    monkeypatch):
    """'positive/negative lean' is technical evidence, not user wording."""
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client))

    html = logged_client.get(f"/result/{analysis_id}").data.decode()
    assert "positive lean" not in html
    assert "negative lean" not in html
    assert "prompt-pair" not in html


def test_result_page_shows_plain_english_to_ordinary_users(client,
                                                           logged_client,
                                                           monkeypatch):
    """An ordinary reader gets one score and wording they can act on.

    The CLIP panel, its score and its explanation are technical material:
    they belong to the role-gated block, not to this view.
    """
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "simple.png",
                                           (60, 120, 200)))

    html = logged_client.get(f"/result/{analysis_id}").data.decode()
    assert "Overall Design Score" in html
    assert "Where this design will work best" in html
    assert "What is working well" in html
    assert "Recommendation" in html
    # The component panel is not part of an ordinary user's page.
    assert "AI Aesthetic Opinion" not in html
    assert "Design Quality Score" not in html
    assert "A separate AI opinion" not in html


def test_result_page_hides_the_technical_detail(client, logged_client,
                                                monkeypatch):
    """The technical block is ROLE-GATED, not switched off globally.

    ``_show_details()`` in app.py re-reads the account's role from the
    database on every request, so an ordinary account never receives the
    model identifier, the method, the status, the component scores or the
    eight principle scores - on the result page, the full report and the
    downloadable PDF alike. The same request as an administrator does
    receive them (see tests/test_role_visibility.py).
    """
    _with_ai(monkeypatch, score=73)
    analysis_id = _analysis_id(_png_upload(logged_client, "hidden.png",
                                           (90, 120, 60)))

    html = logged_client.get(f"/result/{analysis_id}").data.decode()
    assert "Technical AI Details" not in html
    assert "<details class=\"tech\">" not in html
    assert "openai/clip-vit-base-patch32" not in html
    assert "CLIP (OpenAI CLIP)" not in html
    assert "Design Principle Scores" not in html
    assert "AI Aesthetic Opinion" not in html
    # What replaces it: the combined score and the plain feedback.
    assert "Overall Design Score" in html
    assert "What is working well" in html


def test_result_page_stores_components_apart_and_shows_one_score(
        client, logged_client, monkeypatch):
    """Each component keeps its own column and its own scale in the
    database; the page shows a single combined number instead of three.

    The rule-based score is still exactly the category mean, CLIP is
    still whatever the model returned, and NIMA is still on its native
    0-10 scale - the combined score is an ADDITIONAL stored value, not a
    replacement for any of them.
    """
    _with_ai(monkeypatch, score=95)
    rv = _png_upload(logged_client, "separate.png", (30, 30, 200))
    analysis_id = _analysis_id(rv)

    from app.models import database
    record = database.get_analysis(analysis_id, _user_id(logged_client))
    cats = record["categories"]
    assert record["overall"] == round(
        sum(c["score"] for c in cats) / len(cats))
    assert record["ai_score"] == 95
    assert record["nima_score"] is None or 0 <= record["nima_score"] <= 10

    # The combined score is stored alongside them, never instead of them.
    assert record["combined_score"] is not None
    assert 0 <= record["combined_score"] <= 100
    assert record["combined_level"]
    assert record["combined_meta"]["used"]

    html = logged_client.get(f"/result/{analysis_id}").data.decode()
    # The score is split across markup, so compare against the text.
    import re as _re
    visible = _re.sub(r"<[^>]+>", "", html)
    assert f"{record['combined_score']}/100" in visible
    # ...but the individual components are not on an ordinary user's page.
    assert "Design Quality Score" not in html
    assert "AI Aesthetic Opinion" not in html
    assert "Design Principle Scores" not in html


def _user_id(client) -> int:
    from app.models import database
    with database.get_connection() as conn:
        row = conn.execute(
            "SELECT id FROM users WHERE email = ?", ("tester@test.com",)
        ).fetchone()
    assert row is not None
    return int(row["id"])


# ----------------------------------------------------------- full report

def test_result_page_links_to_the_full_report(client, logged_client,
                                              monkeypatch):
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "link.png"))

    html = logged_client.get(f"/result/{analysis_id}").data.decode()
    assert "View Full Report" in html
    assert f'href="/report/{analysis_id}"' in html


def test_result_page_offers_the_download_too(client, logged_client,
                                             monkeypatch):
    """An upload lands on the result page, so the download lives there too.

    The report page has its own button; this one makes sure a reader who
    never opens the full report can still save the PDF in one click.
    """
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "dl.png"))

    html = logged_client.get(f"/result/{analysis_id}").data.decode()
    assert "Download Report" in html
    assert f'href="/report/{analysis_id}/download"' in html

    # ...and it really is the PDF endpoint, not the report page.
    rv = logged_client.get(f"/report/{analysis_id}/download")
    assert rv.status_code == 200
    assert rv.mimetype == "application/pdf"
    assert rv.data[:5] == b"%PDF-"


def test_full_report_renders_every_section(client, logged_client,
                                           monkeypatch):
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "full.png",
                                           (120, 80, 200)))

    rv = logged_client.get(f"/report/{analysis_id}")
    assert rv.status_code == 200
    html = rv.data.decode()

    for needle in (
        "Design Assessment Report",
        "Your Design",
        "Assessed on",
        "Overall Design Score",
        "Where This Design Will Work Best",
        "What Is Working Well",
        "Recommendation",
        "Download Report",
    ):
        assert needle in html, needle

    # No technical lean language, no unexplained jargon on the report.
    assert "positive lean" not in html
    assert "negative lean" not in html
    # Role-gated: an ordinary reader gets no component or principle scores.
    assert "Technical AI Details" not in html
    assert "<details class=\"tech\">" not in html
    assert "Design Quality Score" not in html
    assert "AI Aesthetic Opinion" not in html
    assert "Design Principle Scores" not in html
    assert "openai/clip-vit-base-patch32" not in html
    # ...including the technical principle table with its per-category
    # scores and jargon summaries.
    assert "What we found" not in html
    assert "Category scores for each principle" not in html


def test_full_report_download_is_a_genuine_pdf(client, logged_client,
                                               monkeypatch):
    """The saved file is a real PDF carrying the real assessment numbers."""
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "saved.png",
                                           (10, 140, 90)))

    rv = logged_client.get(f"/report/{analysis_id}/download")
    assert rv.status_code == 200

    # 1-4: correct status, MIME type, PDF signature and filename.
    assert rv.mimetype == "application/pdf"
    assert rv.headers.get("Content-Type", "").startswith("application/pdf")
    assert rv.data[:5] == b"%PDF-"
    disposition = rv.headers.get("Content-Disposition", "")
    assert "attachment" in disposition
    assert "DesignScore_Assessment_Report.pdf" in disposition
    # A renamed HTML file would still begin with markup, not a PDF header.
    assert b"<!DOCTYPE" not in rv.data[:64]

    # 5: the report's actual contents, read back out of the PDF.
    text = pdf_text(rv.data)
    assert "Design Assessment Report" in text        # report title
    record = _record(logged_client, analysis_id)
    assert record["combined_score"] is not None
    assert f"{int(record['combined_score'])}/100" in text
    assert "Overall Design Score" in text
    assert "Where This Design Will Work Best" in text
    assert "What Is Working Well" in text
    assert "Recommendation" in text
    # An ordinary user's PDF carries no component or principle scores.
    assert "Design Principle Scores" not in text
    assert "AI Assessment Summary" not in text
    assert "Technical AI Details" not in text
    assert "openai/clip-vit-base-patch32" not in text
    assert "AI Aesthetic Opinion" not in text
    assert "Design Quality Score" not in text
    # The uploaded design itself is embedded in the file.
    from pypdf import PdfReader
    reader = PdfReader(io.BytesIO(rv.data))
    assert sum(len(list(page.images)) for page in reader.pages) >= 1

    # The assessment date is printed on the report.
    import datetime
    stamp = datetime.datetime.fromisoformat(record["created_at"])
    assert f"Assessed on {stamp.day} {stamp.strftime('%B %Y')}" in text

    # 7: the page people read in the browser is untouched by all this.
    page = logged_client.get(f"/report/{analysis_id}")
    assert page.status_code == 200
    assert "<!DOCTYPE html>" in page.data.decode()
    assert "Overall Design Score" in page.data.decode()


def _record(client, analysis_id: int) -> dict:
    from app.models import database
    return database.get_analysis(analysis_id, _user_id(client))


def test_report_is_private_to_its_owner(test_app, logged_client,
                                        monkeypatch):
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "private.png",
                                           (70, 70, 70)))

    # Anonymous visitors are sent to login (a brand new client has no
    # session, unlike `client`, which logged_client shares).
    anon = test_app.test_client()
    assert anon.get(f"/report/{analysis_id}").status_code == 302
    assert anon.get(f"/report/{analysis_id}/download").status_code == 302

    # Another registered user gets a 404, not someone else's report.
    other = test_app.test_client()
    other.post("/register", data={
        "username": "nosy", "email": "nosy@test.com",
        "password": "password123",
    })
    other.post("/login", data={"email": "nosy@test.com",
                               "password": "password123"})
    assert other.get(f"/report/{analysis_id}").status_code == 404
    assert other.get(f"/report/{analysis_id}/download").status_code == 404


def test_report_of_a_missing_analysis_is_404(logged_client):
    assert logged_client.get("/report/999999").status_code == 404
    assert logged_client.get("/report/999999/download").status_code == 404


def test_report_still_works_when_the_ai_is_unavailable(client, logged_client,
                                                       monkeypatch):
    _with_ai(monkeypatch, score=None, available=False)
    analysis_id = _analysis_id(_png_upload(logged_client, "noai.png",
                                           (200, 200, 40)))

    rv = logged_client.get(f"/report/{analysis_id}")
    assert rv.status_code == 200
    html = rv.data.decode()
    assert "Overall Design Score" in html
    assert "Where This Design Will Work Best" in html
    assert "What Is Working Well" in html
    # The raw status row only ever appears in the role-gated block.
    assert "Unavailable" not in html
    assert "Technical AI Details" not in html

    # A missing component is dropped and the rest renormalise - the
    # combined score still exists, and CLIP is recorded as missing.
    record = _record(logged_client, analysis_id)
    assert record["ai_score"] is None
    assert record["combined_score"] is not None
    assert record["combined_meta"]["partial"] is True
    assert "clip" in record["combined_meta"]["missing"]
    assert "clip" not in record["combined_meta"]["used"]


# ------------------------------------------------------------- navigation

def test_notification_icon_is_removed(logged_client):
    for url in ("/dashboard", "/history", "/profile"):
        html = logged_client.get(url).data.decode()
        assert "notification" not in html, url
        assert "M18 8a6 6 0" not in html, url  # the bell path data


def test_result_page_has_no_notification_icon(client, logged_client,
                                              monkeypatch):
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "nav.png"))
    html = logged_client.get(f"/result/{analysis_id}").data.decode()
    assert "notification" not in html


# ---------------------------------------------------------- print / save

def _css(name: str) -> str:
    import os

    path = os.path.join(os.path.dirname(os.path.dirname(__file__)),
                        "static", "css", name)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def _print_rules(css: str) -> str:
    """The contents of the @media print block, matched by brace counting."""
    start = css.find("@media print")
    assert start != -1, "stylesheet has no @media print block"
    open_brace = css.find("{", start)
    depth = 0
    for pos in range(open_brace, len(css)):
        if css[pos] == "{":
            depth += 1
        elif css[pos] == "}":
            depth -= 1
            if depth == 0:
                return css[open_brace:pos + 1]
    raise AssertionError("@media print block is never closed")


def test_full_report_prints_a_clean_document():
    """Print/Save as PDF on the report hides controls, keeps the evidence."""
    css = _css("report.css")
    assert "@page" in css, "no paper margins defined"

    rules = _print_rules(css)
    assert "display: none !important" in rules
    # navigation and buttons never go on paper...
    assert ".no-print" in rules
    assert ".doc-actions" in rules
    # ...but the technical block is NOT blanket-hidden any more: it only
    # exists on the page when the viewer is an administrator, so their
    # printout has to keep it (and an ordinary reader has none to hide).
    assert ".tech" not in rules
    # colour that carries meaning (grade pills, score bars) must survive
    assert "print-color-adjust" in rules


def test_results_page_now_has_print_rules():
    """Ctrl+P on the results page must not dump the whole app shell."""
    css = _css("result.css")
    rules = _print_rules(css)
    assert "@page" in css, "no paper margins defined"
    assert ".report-top nav" in rules      # Dashboard/History/Logout links
    assert ".cta" in rules                 # action buttons
    assert ".tech" not in rules            # role-gated, so keep it
    assert "break-inside" in rules         # cards must not split pages


def test_results_page_offers_print_and_save(client, logged_client,
                                            monkeypatch):
    """Save/Print is reachable straight from the assessment results page."""
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "printable.png",
                                           (110, 190, 130)))

    html = logged_client.get(f"/result/{analysis_id}").data.decode()
    assert "Print / Save as PDF" in html
    assert 'onclick="window.print()"' in html
    # it reuses the report's one print path - no second generator
    assert html.count("window.print()") == 1


def test_full_report_offers_print_and_download(client, logged_client,
                                               monkeypatch):
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "printdoc.png",
                                           (60, 90, 170)))

    html = logged_client.get(f"/report/{analysis_id}").data.decode()
    assert "Print / Save as PDF" in html
    assert 'onclick="window.print()"' in html
    assert f'href="/report/{analysis_id}/download"' in html


def test_downloaded_report_never_shows_lean_language(client, logged_client,
                                                     monkeypatch):
    """The saved/printable file is user-facing wording too."""
    _with_ai(monkeypatch, score=44)
    analysis_id = _analysis_id(_png_upload(logged_client, "leanfree.png",
                                           (80, 160, 90)))

    rv = logged_client.get(f"/report/{analysis_id}/download")
    assert rv.mimetype == "application/pdf"
    body = pdf_text(rv.data)
    for banned in ("positive lean", "negative lean", "prompt-pair"):
        assert banned not in body, banned
    # The technical block is hidden for now, in the saved file too.
    assert "openai/clip-vit-base-patch32" not in body
    assert "Technical AI Details" not in body
