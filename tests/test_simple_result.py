"""The simplified ordinary-user result page.

The brief: after "Analyse Design" the reader gets FOUR things and nothing
else - the overall score with its quality label, one short sentence about
how the design looks, the single most important improvement, and a compact
list of suggested uses. Everything that used to sit on that page now lives
behind a "View Detailed Assessment" control that the reader has to open.

Guarded here:

* the default view really is only those four items (nothing crowded in);
* the appearance comment is derived from THIS design, not a fixed line;
* the one improvement is the actual top-priority one from the analysis;
* the detailed assessment still holds everything it used to - eight areas
  with their scores, what works, what to fix, all four uses explained, the
  file's properties and the recommendation;
* administrators still get every technical number they had before;
* nothing technical leaks into the default view;
* the page is responsive;
* it still renders when one or more AI components are unavailable.

The analysis engine itself is untouched by that re-layout and is covered
by the scoring, combined, suitability and plain-language suites.
"""
from __future__ import annotations

import io
import re

from app.services.plain_language import PRINCIPLES

EIGHT = ["Contrast", "Color Harmony", "White Space", "Alignment",
         "Typography", "Readability", "Layout", "Visual Hierarchy"]

# The four items the default view is allowed to contain.
DEFAULT_LABELS = (
    "Overall Design Score",
    "One thing to improve",
    "Suggested uses",
)

# Anything that belongs to the detailed view or to the technical view.
NOT_IN_DEFAULT = (
    "What is working well",
    "things to improve",
    "What we checked",
    "Where this design will work best",
    "Recommendation",
    "View Full Report",
    # technical - never for an ordinary reader, in either view
    "Technical AI Details",
    "Design Principle Scores",
    "Design Quality Score",
    "AI Aesthetic Opinion",
    "CLIP aesthetic estimate",
    "openai/clip-vit-base-patch32",
)


# ------------------------------------------------------------- helpers

def _upload(client, name="simple.png", colour=(60, 110, 170),
            size=(800, 600)):
    from PIL import Image
    buf = io.BytesIO()
    Image.new("RGB", size, colour).save(buf, format="PNG")
    buf.seek(0)
    rv = client.post("/analyze", data={"image": (buf, name)},
                     content_type="multipart/form-data",
                     follow_redirects=False)
    assert rv.status_code == 302, rv.status_code
    assert rv.location.startswith("/result/"), rv.location
    return int(rv.location.rsplit("/", 1)[1])


def _page(client, aid) -> str:
    rv = client.get(f"/result/{aid}")
    assert rv.status_code == 200
    return rv.data.decode()


def _split(html: str) -> tuple[str, str]:
    """(everything before the detailed control, the detailed block)."""
    start = html.index('<details class="detailed">')
    end = html.index("</details>", start)
    return html[:start], html[start:end]


def _with_ai(monkeypatch, score=64, available=True):
    from app.ai import clip_analyzer

    def fake(_path):
        return {
            "score": score if available else None,
            "model": "openai/clip-vit-base-patch32",
            "label": "CLIP (OpenAI CLIP)",
            "available": available,
            "explanation": "stub explanation",
            "impressions": [{"label": "Overall design quality",
                             "positive_probability": (score or 50) / 100}],
            "confidence": score,
            "positive_probability": (score or 50) / 100,
        }

    monkeypatch.setattr(clip_analyzer, "analyze_with_ai", fake)


def _with_nima(monkeypatch, score=6.1, available=True):
    from app.ai import nima_analyzer

    def fake(_path):
        return {"score": score if available else None,
                "available": available,
                "model": "NIMA-VGG16" if available else None}

    monkeypatch.setattr(nima_analyzer, "analyze_with_nima", fake)


def _record(aid):
    """One stored row, with the JSON columns decoded."""
    import json

    from app.models import database
    with database.get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM analyses WHERE id = ?", (aid,)
        ).fetchone()
    assert row is not None
    data = dict(row)
    for key in ("combined_meta", "suitability", "categories", "palette",
                "ai_factors"):
        if isinstance(data.get(key), str) and data[key]:
            try:
                data[key] = json.loads(data[key])
            except ValueError:
                pass
    return data


def _weakest(record) -> str:
    """The principle the analysis ranked lowest - the top improvement."""
    cats = record["categories"]
    if isinstance(cats, str):
        import json
        cats = json.loads(cats)
    return min(cats, key=lambda c: c["score"])["name"]


# ------------------------------------------------- 1. the default view

def test_default_view_holds_exactly_the_four_items(client, logged_client,
                                                   monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client)
    default, _ = _split(_page(logged_client, aid))

    # (1) overall score + quality label
    assert "Overall Design Score" in default
    assert 'class="score-num"' in default
    assert "level-badge" in default
    # (2) one short appearance comment
    assert 'class="appearance"' in default
    # (3) one main improvement
    assert "One thing to improve" in default
    # (4) the four suggested uses
    assert "Suggested uses" in default
    record = _record(aid)
    for _key, name in (("social_media", "Social media"),
                       ("printing", "Printing"),
                       ("professional", "Professional use"),
                       ("general", "General digital sharing")):
        assert name in default, name

    # ...and nothing else from the old page.
    for needle in NOT_IN_DEFAULT:
        assert needle not in default, needle
    # No principle scores, no cards, no outcome badges in the default view.
    assert "principle-score" not in default
    assert "suit-card" not in default
    assert "outcome-badge" not in default
    assert 'class="panel' not in default
    assert record["combined_score"] is not None


def test_default_view_stays_compact(client, logged_client, monkeypatch):
    """One score, one comment, one suggestion, four short use rows."""
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "compact.png", (140, 90, 40))
    default, _ = _split(_page(logged_client, aid))

    # exactly one of each headline item
    assert default.count("Overall Design Score") == 1
    assert default.count("One thing to improve") == 1
    assert default.count("Suggested uses") == 1
    assert default.count('class="appearance"') == 1

    # the appearance comment is a single sentence, not a paragraph
    comment = re.search(r'class="appearance">([^<]+)<', default)
    assert comment, "no appearance comment rendered"
    text = " ".join(comment.group(1).split())
    assert text.endswith(".")
    assert ". " not in text
    assert len(text) <= 160, text

    # the four use rows are one-liners, not paragraphs
    assert default.count('class="use-hint"') == 4
    for hint in re.findall(r'class="use-hint">([^<]+)<', default):
        assert len(hint) <= 40, hint


# ------------------------------------------- 2. the appearance comment

def test_appearance_comment_is_built_from_this_analysis(
        client, logged_client, monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "comment.png", (30, 150, 90))
    default, _ = _split(_page(logged_client, aid))

    comment = " ".join(
        re.search(r'class="appearance">([^<]+)<', default).group(1).split())

    # It names a real area of THIS design, using the plain wording.
    bits = [entry[key] for entry in PRINCIPLES.values()
            for key in ("strong_bit", "weak_bit")]
    assert any(bit in comment for bit in bits), comment
    assert comment.startswith("Your design") or comment.startswith(
        "The strongest part") or comment.startswith("There is still room")
    # ...and it carries no technical vocabulary.
    for word in ("CLIP", "NIMA", "model", "weight", "lean", "zero-shot"):
        assert word.lower() not in comment.lower(), word


def test_appearance_comment_changes_with_the_analysis():
    """Not one fixed line for every upload: level, best area and worst
    area all feed it, so different inputs give different sentences."""
    from app.services.plain_language import appearance_comment

    positives = [{"name": "Readability"}]
    improvements = [{"name": "Alignment"}]

    good = appearance_comment(level="Very good", positives=positives,
                              improvements=improvements)
    poor = appearance_comment(level="Needs improvement",
                              positives=[], improvements=improvements)
    strong_only = appearance_comment(level="Excellent", positives=positives,
                                     improvements=[])
    weak_only = appearance_comment(level="", positives=[],
                                   improvements=improvements)
    empty = appearance_comment()

    assert good != poor != strong_only
    assert len({good, poor, strong_only, weak_only, empty}) == 5
    # each one is a single finished sentence
    for sentence in (good, poor, strong_only, weak_only, empty):
        assert sentence.endswith("."), sentence
        assert ". " not in sentence, sentence

    # it really does use the stored wording
    assert "the text is easy to read" in good
    assert "some elements could be arranged more neatly" in weak_only
    assert PRINCIPLES["Readability"]["strong_bit"] in good


# ------------------------------------------ 3. the one improvement

def test_the_single_suggestion_is_the_top_priority_fix(
        client, logged_client, monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "fix.png", (200, 60, 60))
    default, detailed = _split(_page(logged_client, aid))

    record = _record(aid)
    weakest = _weakest(record)
    expected = PRINCIPLES[weakest]["action"]

    fix = re.search(r'class="fix-text">\s*([^<]+)', default)
    assert fix, "no main suggestion rendered"
    rendered = " ".join(fix.group(1).split())
    assert rendered == expected, (rendered, expected)

    # The detailed list is ordered weakest-first, so it opens with the
    # same principle the one-line suggestion is taken from.
    first = re.search(
        r'<ol class="plain-list fix-list">\s*<li><strong>([^<]+)</strong>',
        detailed)
    assert first, "no ordered improvement list in the detailed view"
    assert first.group(1) == PRINCIPLES[weakest]["label"], first.group(1)


def test_no_major_fix_is_said_plainly_when_nothing_is_weak():
    """No weak area -> no invented problem: the line is simply empty and
    the template says so in plain words instead."""
    from app.services.plain_language import main_suggestion
    assert main_suggestion([]) == ""
    assert main_suggestion(None) == ""
    assert main_suggestion([{"name": "Layout"}]) == ""   # no action, no text
    assert main_suggestion([{"action": "Do this."}]) == "Do this."
    assert main_suggestion([{"text": "Fallback sentence."}]) == \
        "Fallback sentence."


# ---------------------------------------- 4. the detailed assessment

def test_detailed_assessment_is_present_and_closed(client, logged_client,
                                                   monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "detail.png", (90, 60, 160))
    html = _page(logged_client, aid)

    # the exact opening tag - so no `open` attribute, i.e. collapsed
    assert '<details class="detailed">' in html
    assert '<details class="detailed" open' not in html
    assert ">View Detailed Assessment</summary>" in html
    # and the reader's control sits directly after the default result
    assert html.index('<details class="detailed">') > \
        html.index('class="appearance"')


def test_detailed_assessment_keeps_everything_it_used_to_show(
        client, logged_client, monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "keep.png", (70, 130, 50))
    _default, detailed = _split(_page(logged_client, aid))

    # the eight areas, each with its individual score
    assert "What we checked in your design" in detailed
    assert detailed.count('class="principle"') == 8
    for entry in PRINCIPLES.values():
        assert entry["label"] in detailed, entry["label"]
    assert 'class="principle-score"' in detailed

    # strengths, weaknesses and the further recommendations
    assert "What is working well" in detailed
    flat = " ".join(detailed.split())
    assert "things to improve" in flat
    assert re.search(r"Top \d things to improve", flat), flat[:400]

    # all four usage categories with their full explanations
    assert "Where this design will work best" in detailed
    for name in ("Social media", "Printing", "Professional use",
                 "General digital sharing"):
        assert name in detailed, name
    assert "outcome-badge" in detailed
    assert "suit-note" in detailed

    # image properties and the technical limitations of the file
    assert "File:" in detailed
    assert "not a guarantee" in detailed.lower()

    # and the recommendation
    assert "Recommendation" in detailed


def test_detailed_assessment_is_hidden_until_opened(client, logged_client,
                                                    monkeypatch):
    """None of it may appear in the default part of the page."""
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "hidden-detail.png", (110, 40, 130))
    default, _ = _split(_page(logged_client, aid))

    for needle in ("What is working well", "things to improve",
                   "What we checked", "Where this design will work best",
                   "Recommendation", "principle-score", "suit-note",
                   "outcome-badge", "File:"):
        assert needle not in default, needle


def test_detailed_assessment_is_not_role_gated(client, logged_client,
                                               admin_client, monkeypatch):
    """It is a reader's choice, not an account permission."""
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "everyone.png", (35, 95, 145))

    for client_ in (logged_client, admin_client):
        html = _page(client_, aid)
        assert '<details class="detailed">' in html
        assert ">View Detailed Assessment</summary>" in html


# --------------------------------------- 5. administrator information

def test_administrator_keeps_every_technical_number(admin_client,
                                                    monkeypatch):
    _with_ai(monkeypatch, score=71)
    _with_nima(monkeypatch, score=6.4)
    aid = _upload(admin_client, "tech.png", (150, 120, 30))

    html = _page(admin_client, aid)
    record = _record(aid)

    # separate component scores
    assert f"{record['overall']}/100" in html
    assert "71/100" in html
    assert "6.4/10" in html
    # combined breakdown with the weights
    assert "Combined score breakdown" in html
    assert "Weight" in html
    # the eight principle scores with their technical names
    assert "Design Principle Scores" in html
    for name in EIGHT:
        assert name in html, name
    # technical analysis information
    assert "Technical AI Details" in html
    assert "openai/clip-vit-base-patch32" in html
    assert "AI Aesthetic Opinion" in html
    assert "Second AI Opinion" in html
    assert "Model detail" in html

    # ...and the administrator still reads the simplified view first
    assert "Overall Design Score" in html
    assert 'class="appearance"' in html
    assert ">View Detailed Assessment</summary>" in html


def test_ordinary_reader_never_reaches_the_technical_numbers(
        client, logged_client, monkeypatch):
    _with_ai(monkeypatch, score=71)
    _with_nima(monkeypatch, score=6.4)
    aid = _upload(logged_client, "ordinary.png", (150, 120, 30))

    html = _page(logged_client, aid)
    default, detailed = _split(html)

    for part_name, part in (("default", default), ("detailed", detailed)):
        for needle in ("Technical AI Details", "Design Quality Score",
                       "AI Aesthetic Opinion", "CLIP aesthetic estimate",
                       "NIMA second opinion", "Combined score breakdown",
                       "openai/clip-vit-base-patch32",
                       "Design Principle Scores"):
            assert needle not in part, f"{needle} in {part_name} view"

    # the whole page, for belt and braces
    for needle in ("71/100", "6.4/10"):
        assert needle not in html, needle


# ---------------------------------- 6. an unavailable AI component

def test_page_still_works_when_an_ai_component_is_missing(
        client, logged_client, monkeypatch):
    _with_ai(monkeypatch, available=False)
    _with_nima(monkeypatch, available=False)
    aid = _upload(logged_client, "noai.png", (120, 120, 120))

    default, detailed = _split(_page(logged_client, aid))
    record = _record(aid)

    assert record["combined_score"] is not None
    assert record["combined_meta"]["partial"] is True

    # the score is still there, honestly marked as partial
    assert "Overall Design Score" in default
    assert "Based on 1 of 3 measurements" in default
    # the comment and the suggestion are still derived from the analysis
    assert 'class="appearance"' in default
    assert "One thing to improve" in default
    # and the detail still opens
    assert "What we checked in your design" in detailed
    assert "Where this design will work best" in detailed


def test_page_still_works_when_no_component_is_usable(
        client, logged_client, monkeypatch):
    """No score at all -> an explanation, never a number we invented."""
    _with_ai(monkeypatch, available=False)
    _with_nima(monkeypatch, available=False)
    aid = _upload(logged_client, "nothing.png", (120, 120, 120))

    from app.models import database
    with database.get_connection() as conn:
        conn.execute(
            "UPDATE analyses SET combined_score = NULL,"
            " combined_level = NULL WHERE id = ?", (aid,))

    default, _ = _split(_page(logged_client, aid))
    assert "Overall Design Score" in default
    assert "no combined score could be calculated" in default
    assert 'class="appearance"' in default          # still says something
    assert "One thing to improve" in default


# --------------------------------------------- 7. responsiveness

def test_result_page_is_mobile_responsive():
    import pathlib
    root = pathlib.Path(__file__).resolve().parent.parent
    html = (root / "app/templates/analysis/result.html").read_text(
        encoding="utf-8")
    css = (root / "static/css/result.css").read_text(encoding="utf-8")

    assert 'name="viewport"' in html
    assert "width=device-width" in html
    # the score and the four use rows must reflow on a phone
    assert "@media (max-width: 720px)" in css
    assert ".summary .uses-list { grid-template-columns: 1fr; }" in css
    assert ".summary .score-num { font-size: 48px; }" in css


# --------------------------------------- 8. no inflated claims

def test_no_scientific_validation_claim_anywhere_on_the_page(
        client, logged_client, monkeypatch):
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "claims.png", (20, 40, 60))
    html = _page(logged_client, aid)

    for word in ("scientifically validated", "scientific validation",
                 "proven", "guaranteed", "certified"):
        assert word not in html.lower(), word


def test_report_and_pdf_are_untouched_by_the_simplification(
        client, logged_client, monkeypatch):
    """The full report and the download still carry the whole document."""
    _with_ai(monkeypatch)
    aid = _upload(logged_client, "doc.png", (60, 60, 150))

    report = logged_client.get(f"/report/{aid}")
    assert report.status_code == 200
    body = report.data.decode()
    assert "Overall Design Score" in body
    assert "What Is Working Well" in body
    assert "Where This Design Will Work Best" in body

    pdf = logged_client.get(f"/report/{aid}/download")
    assert pdf.status_code == 200
    assert pdf.mimetype == "application/pdf"
    assert pdf.data[:5] == b"%PDF-"
