"""Genuine PDF rendering of the full assessment report.

Why this exists
---------------
The download route used to render ``analysis/report.html`` and hand it
back with ``mimetype="text/html"`` plus an ``attachment`` header, so the
browser saved an ``.html`` file. Nothing ever produced a PDF: the button
label promised one, the endpoint delivered markup.

This module builds a real PDF with ReportLab from the *same stored
assessment data* the HTML report reads, so the file a user keeps is a
genuine ``application/pdf`` document with the real numbers in it.

Two variants, one code path
---------------------------
``build_pdf(ctx)`` renders whatever ``ctx["show_details"]`` says the
viewer is allowed to see, exactly like the HTML report:

* **Ordinary** (``show_details`` False) - the combined 0-100 score, the
  quality level, the four usage categories, the plain-English positives
  and improvements, and the final recommendation. No component scores,
  no principle scores, no model identifiers.
* **Technical / administrator** (``show_details`` True) - everything
  above plus the CV / CLIP / NIMA breakdown with the weights applied,
  the eight principle scores, the AI and NIMA sections and the model
  identifiers.

The role is decided in ``app.py`` from the account's role in the
database, so the PDF a user downloads can never reveal more than the
page they just read.
"""
from __future__ import annotations

import io
from xml.sax.saxutils import escape

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (HRFlowable, Image, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

# ---------------------------------------------------------------------------
# Palette - lifted from static/css/report.css so the PDF and the HTML
# report read as the same document.
# ---------------------------------------------------------------------------
INK = colors.HexColor("#111827")
MUTED = colors.HexColor("#6b7280")
FAINT = colors.HexColor("#9ca3af")
RULE = colors.HexColor("#eef1f6")
LINE = colors.HexColor("#e5e7eb")

CV_TINT = colors.HexColor("#f8fafc")
CLIP_TINT = colors.HexColor("#faf8ff")
CLIP_EDGE = colors.HexColor("#ddd6fe")
CLIP_INK = colors.HexColor("#6d28d9")
NIMA_TINT = colors.HexColor("#ecfeff")
NIMA_EDGE = colors.HexColor("#06b6d4")
NIMA_INK = colors.HexColor("#0e7490")

GOOD = colors.HexColor("#16a34a")
MID = colors.HexColor("#d97706")
BAD = colors.HexColor("#dc2626")
CALM = colors.HexColor("#2563eb")

#: The four suitability outcomes, mapped to ink colours so the PDF reads
#: the same as the outcome badges in the HTML report.
OUTCOME_INK = {
    "Suitable": GOOD,
    "Suitable with improvements": MID,
    "Needs technical checking": CALM,
    "Not recommended": BAD,
}

GRADE_TINT = {
    "A": colors.HexColor("#dcfce7"), "B": colors.HexColor("#dbeafe"),
    "C": colors.HexColor("#fef9c3"), "D": colors.HexColor("#ffedd5"),
    "E": colors.HexColor("#fee2e2"),
}
GRADE_INK = {
    "A": colors.HexColor("#166534"), "B": colors.HexColor("#1e40af"),
    "C": colors.HexColor("#854d0e"), "D": colors.HexColor("#9a3412"),
    "E": colors.HexColor("#991b1b"),
}

PAGE_W, PAGE_H = A4
MARGIN = 18 * mm
CONTENT_W = PAGE_W - 2 * MARGIN

# ---------------------------------------------------------------------------
# Text safety
# ---------------------------------------------------------------------------
#: The built-in PDF fonts are WinAnsi (cp1252). Map the typographic
#: characters the report actually uses, then force everything else into a
#: byte ReportLab can draw, so an odd glyph can never abort a download.
_CHAR_MAP = {
    "\u2014": "--", "\u2013": "-", "\u2010": "-", "\u2011": "-",
    "\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"',
    "\u2026": "...", "\u00a0": " ", "\u2212": "-",
    "\u2265": ">=", "\u2264": "<=", "\u00d7": "x", "\u00f7": "/",
}


def _safe(text) -> str:
    """Make ``text`` printable with ReportLab's built-in fonts."""
    out = "" if text is None else str(text)
    for src, dst in _CHAR_MAP.items():
        out = out.replace(src, dst)
    return out.encode("cp1252", "replace").decode("cp1252")


def _esc(text) -> str:
    """Escape user data before it goes anywhere near markup."""
    return _safe(escape("" if text is None else str(text)))


# ---------------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------------
def _styles() -> dict[str, ParagraphStyle]:
    base = dict(fontName="Helvetica", textColor=INK)
    return {
        "title": ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=21,
                                leading=25, spaceAfter=3, **{"textColor": INK}),
        "sub": ParagraphStyle("s", fontSize=11, leading=15, textColor=MUTED,
                              spaceAfter=14),
        "h2": ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=14,
                             leading=17, spaceBefore=2, spaceAfter=2),
        "body": ParagraphStyle("b", fontSize=9.6, leading=14.2,
                               textColor=colors.HexColor("#374151"),
                               spaceAfter=5),
        "muted": ParagraphStyle("m", fontSize=9, leading=13, textColor=MUTED,
                                spaceAfter=5),
        "small": ParagraphStyle("sm", fontSize=7.8, leading=11,
                                textColor=FAINT, spaceAfter=3),
        "note": ParagraphStyle("n", fontSize=8.8, leading=13, textColor=MUTED,
                               spaceBefore=4, spaceAfter=4),
        "label": ParagraphStyle("l", fontName="Helvetica-Bold", fontSize=8,
                                leading=11, textColor=MUTED,
                                spaceAfter=6),
        "cell": ParagraphStyle("c", fontSize=8.8, leading=12.4,
                               textColor=colors.HexColor("#374151")),
        "cellhead": ParagraphStyle("ch", fontName="Helvetica-Bold", fontSize=8.6,
                                   leading=11.5, textColor=INK),
        "cellnum": ParagraphStyle("cn", fontName="Helvetica-Bold", fontSize=9.2,
                                  leading=12, alignment=TA_CENTER, textColor=INK),
        "cardname": ParagraphStyle("cn2", fontName="Helvetica-Bold", fontSize=8.4,
                                   leading=11, alignment=TA_LEFT, textColor=INK),
        "cardvalue": ParagraphStyle("cv", fontName="Helvetica-Bold", fontSize=22,
                                    leading=25, alignment=TA_LEFT, textColor=INK),
        "bullet": ParagraphStyle("bl", fontSize=9.4, leading=13.6,
                                 textColor=colors.HexColor("#374151"),
                                 leftIndent=11, bulletIndent=0,
                                 spaceAfter=5),
        "tech": ParagraphStyle("tc", fontSize=7.6, leading=11,
                               textColor=FAINT, spaceAfter=2),
    }


# ---------------------------------------------------------------------------
# Small building blocks
# ---------------------------------------------------------------------------
def _heading(text: str, st: dict) -> list:
    """A section heading with the rule underneath, as in the HTML report."""
    return [Paragraph(_safe(text), st["h2"]),
            HRFlowable(width="100%", thickness=1.4, color=RULE,
                       spaceBefore=1, spaceAfter=7)]


def _bar(score: int) -> Table:
    """The little score bar the HTML report draws next to each principle."""
    width = 26 * mm
    score = max(0, min(100, int(score)))
    filled = max(1.0, width * score / 100.0)
    tint = GOOD if score >= 75 else MID if score >= 60 else BAD
    bar = Table([["", ""]], colWidths=[filled, max(0.5, width - filled)],
                rowHeights=[4.2])
    bar.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), tint),
        ("BACKGROUND", (1, 0), (1, 0), LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("LINEBELOW", (0, 0), (-1, -1), 0, colors.white),
    ]))
    return bar


def _swatches(palette) -> Table | None:
    """The dominant-colour row."""
    if not palette:
        return None
    cells, styles = [], []
    for index, hex_value in enumerate(palette[:8]):
        cells.append("")
        try:
            tint = colors.HexColor(str(hex_value))
        except Exception:
            tint = colors.white
        styles.append(("BACKGROUND", (index, 0), (index, 0), tint))
        styles.append(("BOX", (index, 0), (index, 0), 0.5, LINE))
    row = Table([cells], colWidths=[14 * mm] * len(cells), rowHeights=[10 * mm])
    row.setStyle(TableStyle(styles + [
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return row


def _design_image(path: str, st: dict) -> Image | None:
    """The uploaded design, scaled to fit the page. Never raises."""
    if not path:
        return None
    try:
        with PILImage.open(path) as source:
            source = source.convert("RGB")
            source.thumbnail((460, 340))
            width, height = source.size
            buffer = io.BytesIO()
            source.save(buffer, format="PNG")
        image = Image(io.BytesIO(buffer.getvalue()),
                      width=width, height=height)
        image.hAlign = "CENTER"
        return image
    except Exception:
        return None


# ---------------------------------------------------------------------------
# The three assessment components, side by side and never merged
# ---------------------------------------------------------------------------
def _component_header(title: str, source: str, ink, tint, edge) -> Table:
    card = Table([
        [Paragraph(f'<font color="{ink}">{_esc(title)}</font>',
                   _styles()["cardname"])],
        [Paragraph(_esc(source), _styles()["small"])],
    ], colWidths=[CONTENT_W / 3 - 4])
    card.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), tint),
        ("LINEBEFORE", (0, 0), (0, -1), 3, edge),
        ("BOX", (0, 0), (-1, -1), 0.5, edge),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return card


def _scores_table(ctx: dict, st: dict) -> list:
    """Design Quality Score | CLIP | NIMA - three separate columns."""
    record, ai, nima = ctx["r"], ctx["ai"], ctx["nima"]
    grade = str(record.get("grade") or "")
    grade_letter = grade[:1].upper()

    # Column 1: the deterministic computer-vision score.
    value_1 = Paragraph(f'{int(record.get("overall") or 0)}/100',
                        st["cardvalue"])
    badge_1 = Paragraph(
        f'<font color="{GRADE_INK.get(grade_letter, MUTED)}">'
        f'<b>{_esc(grade)}</b></font>', st["cell"])

    # Column 2: CLIP, its own 0-100 opinion.
    if ai.get("available"):
        value_2 = Paragraph(f'{int(ai["score"])}/100',
                            ParagraphStyle("v2", parent=st["cardvalue"],
                                           textColor=CLIP_INK))
        badge_2 = Paragraph(f'<b>{_esc(ai.get("band") or "")}</b>', st["cell"])
    else:
        value_2 = Paragraph("-", ParagraphStyle(
            "v2", parent=st["cardvalue"], textColor=FAINT))
        badge_2 = Paragraph("Not available", st["cell"])

    # Column 3: NIMA on its own native 0-10 scale - never rescaled.
    if nima.get("available"):
        value_3 = Paragraph(
            f'{float(nima["score"]):.1f}'
            '<font size="11">/10</font>',
            ParagraphStyle("v3", parent=st["cardvalue"], textColor=NIMA_INK))
        badge_3 = Paragraph(f'<b>{_esc(nima.get("band") or "")}</b>', st["cell"])
    else:
        value_3 = Paragraph("-", ParagraphStyle(
            "v3", parent=st["cardvalue"], textColor=FAINT))
        badge_3 = Paragraph("Not available", st["cell"])

    data = [
        [_component_header("Design Quality Score",
                           "Computer-vision analysis (0-100)",
                           INK, CV_TINT, LINE),
         _component_header("AI Aesthetic Opinion",
                           "CLIP zero-shot (0-100)",
                           CLIP_INK, CLIP_TINT, CLIP_EDGE),
         _component_header("Second Opinion - NIMA",
                           "NIMA aesthetic model (native 0-10)",
                           NIMA_INK, NIMA_TINT, NIMA_EDGE)],
        [value_1, value_2, value_3],
        [badge_1, badge_2, badge_3],
        [Paragraph(_esc(_cv_note()), st["small"]),
         Paragraph(_esc(
             "A separate AI opinion about the overall visual impression "
             "of your design."), st["small"]),
         Paragraph(_esc(
             "A separate look at the image only, reported on its own "
             "1-10 rating scale."), st["small"])],
    ]
    table = Table(data, colWidths=[CONTENT_W / 3] * 3)
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 1), (-1, 1), 8),
        ("BOTTOMPADDING", (0, 2), (-1, 2), 4),
        ("TOPPADDING", (0, 0), (-1, 0), 0),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 3), (-1, 3), 2),
    ]))
    return [table, Spacer(1, 8)]


def _cv_note() -> str:
    return ("How well your design follows the eight design principles: "
            "colour, contrast, alignment, typography, white space, layout, "
            "readability and visual hierarchy.")


NEVER_COMBINED = (
    "Each component below is measured and stored on its own scale. They "
    "are blended into the single Overall Design Score using the weights "
    "shown in the breakdown, and each one is still reported separately "
    "here so an administrator can see exactly what went into it."
)


# ---------------------------------------------------------------------------
# Sections
# ---------------------------------------------------------------------------
def _principles_table(record, st: dict) -> Table:
    rows = [[Paragraph("Principle", st["cellhead"]),
             Paragraph("Score", ParagraphStyle(
                 "sc", parent=st["cellhead"], alignment=TA_CENTER)),
             Paragraph("", st["cellhead"]),
             Paragraph("What we found", st["cellhead"])]]
    for category in record.get("categories") or []:
        score = int(category.get("score") or 0)
        rows.append([
            Paragraph(_esc(category.get("name")), st["cell"]),
            Paragraph(str(score), st["cellnum"]),
            _bar(score),
            Paragraph(_esc(category.get("summary")), st["cell"]),
        ])
    table = Table(rows, colWidths=[34 * mm, 14 * mm, 30 * mm, CONTENT_W - 78 * mm],
                  repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f9fafb")),
        ("LINEBELOW", (0, 0), (-1, 0), 0.7, LINE),
        ("LINEBELOW", (0, 1), (-1, -2), 0.4, colors.HexColor("#f3f4f6")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return table


def _feedback_section(title: str, subtitle: str, items, kind: str,
                      st: dict, empty: str) -> list:
    flow = _heading(title, st)
    flow.append(Paragraph(_esc(subtitle), st["muted"]))
    if not items:
        flow.append(Paragraph(_esc(empty), st["muted"]))
        return flow
    bullet = "\u2022" if kind != "numbered" else None
    for index, item in enumerate(items, start=1):
        if kind == "recommendations":
            label = _esc(item.get("category"))
            text = _esc(item.get("text"))
            marker = f"{index}."
            flow.append(Paragraph(
                f"<b>{label}</b> -- {text}", st["bullet"], bulletText=marker))
        else:
            name = _esc(item.get("name"))
            score = int(item.get("score") or 0)
            summary = _esc(item.get("summary"))
            flow.append(Paragraph(
                f"<b>{name} -- {score}/100</b><br/>{summary}",
                st["bullet"], bulletText=bullet))
    flow.append(Spacer(1, 4))
    return flow


def _clip_section(ctx: dict, st: dict) -> list:
    ai = ctx["ai"]
    flow = _heading("AI Assessment Summary", st)
    if ai.get("available"):
        flow.append(Paragraph(_esc(
            "The AI gave this design {score} out of 100 ({band}). It is a "
            "separate measurement from the design-principle score; both "
            "are stored on their own and both feed the Overall Design "
            "Score.".format(
                score=int(ai["score"]),
                band=str(ai.get("band") or "").lower()),
        ), st["muted"]))
    else:
        flow.append(Paragraph(_esc(
            "There is no AI opinion for this design. The assessment above "
            "is complete without it."), st["muted"]))
    if ai.get("available"):
        for row in ai.get("simple") or []:
            flow.append(Paragraph(
                f"<b>{_esc(row.get('name'))}</b> -- {_esc(row.get('reading'))}",
                st["bullet"], bulletText="\u2022"))
        if ai.get("feedback"):
            flow.append(Spacer(1, 3))
            flow.append(Paragraph(f"<b>{_esc(ai['feedback'])}</b>", st["body"]))
        gap = ai.get("gap")
        if gap == 0:
            note = ("The AI score is the same as the design-quality score. "
                    "Both are still reported separately here.")
        elif gap is not None:
            magnitude = abs(int(gap))
            direction = "higher" if gap > 0 else "lower"
            note = (f"The AI score is {magnitude} point"
                    f"{'' if magnitude == 1 else 's'} {direction} than the "
                    "design-quality score. Both are kept apart and each is "
                    "reported on its own scale.")
        else:
            note = ("Both scores are kept apart and each is reported on "
                    "its own scale.")
        flow.append(Paragraph(_esc(note), st["note"]))
        flow.append(Paragraph(_esc(ai.get("explanation") or ""), st["small"]))
    flow.append(Spacer(1, 4))
    return flow


def _nima_section(ctx: dict, st: dict) -> list:
    nima = ctx["nima"]
    flow = _heading("Second AI Opinion - NIMA", st)
    if not nima.get("available"):
        flow.append(Paragraph(_esc(
            "NIMA could not look at this design, so there is no second "
            "opinion recorded for it. The assessment above is complete "
            "without it."), st["muted"]))
        return flow

    score_line = Table([[
        Paragraph(f'<font color="{NIMA_INK}"><b>'
                  f'{float(nima["score"]):.1f}</b></font>'
                  '<font color="#6b7280"><b>/10</b></font>',
                  ParagraphStyle("nv", parent=st["cardvalue"],
                                 fontSize=20, leading=23)),
        Paragraph(f'<font color="{NIMA_INK}"><b>'
                  f'{_esc(nima.get("band"))}</b></font>',
                  ParagraphStyle("nb", parent=st["cell"], fontSize=9.5)),
    ]], colWidths=[34 * mm, CONTENT_W - 34 * mm])
    score_line.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    flow.append(score_line)

    # The verdict on this image, then one next step - the loudest text here.
    flow.append(Paragraph(f"<b>{_esc(nima.get('feedback'))}</b>",
                          ParagraphStyle(
                              "nf", parent=st["body"], fontSize=10.4,
                              leading=14.6, textColor=INK, spaceAfter=6)))

    advice = Table([[
        Paragraph(
            '<font color="#0891b2"><b>NEXT STEP</b></font><br/>'
            + _esc(nima.get("advice")), st["cell"]),
    ]], colWidths=[CONTENT_W])
    advice.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NIMA_TINT),
        ("LINEBEFORE", (0, 0), (0, -1), 2.5, NIMA_EDGE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    flow.append(advice)
    flow.append(Spacer(1, 6))

    flow.append(Paragraph(_esc(
        (nima.get("reading") or "") + " " + (nima.get("explanation") or "")
    ).strip(), st["small"]))
    flow.append(Paragraph(_esc(
        "NIMA reports its own 1-10 rating scale. For the Overall Design "
        "Score it is converted to 0-100; it is still shown here on the "
        "scale NIMA actually uses, and it shares no calculation with the "
        "design-principle score."), st["note"]))
    return flow


# ---------------------------------------------------------------------------
# Ordinary-user sections: one score, usage suitability, plain English
# ---------------------------------------------------------------------------
def _combined_section(ctx: dict, st: dict) -> list:
    """The single 0-100 score - the only score an ordinary reader gets."""
    combined = ctx.get("combined") or {}
    flow = _heading("Overall Design Score", st)

    if not combined.get("available"):
        flow.append(Paragraph(
            '<font size="26" color="#9ca3af"><b>--</b></font>',
            ParagraphStyle("cnx", parent=st["cardvalue"], fontSize=26,
                           leading=30, spaceAfter=4)))
        flow.append(Paragraph(_esc(combined.get("note") or ""), st["muted"]))
        return flow

    score = int(combined.get("score") or 0)
    level = str(combined.get("level") or "")
    band_colour = _level_colour(level)

    head = Table([[
        Paragraph(
            f'<font size="30"><b>{score}</b></font>'
            f'<font size="13" color="#6b7280">/100</font>',
            ParagraphStyle("csv", parent=st["cardvalue"], fontSize=30,
                           leading=34)),
        Paragraph(f'<font color="{band_colour}"><b>{_esc(level)}</b></font>',
                  ParagraphStyle("csl", parent=st["cell"], fontSize=13,
                                 leading=17)),
    ]], colWidths=[42 * mm, CONTENT_W - 42 * mm])
    head.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    flow.append(head)

    meta = combined.get("meta") or {}
    used = meta.get("used") or []
    if combined.get("partial"):
        flow.append(Paragraph(_esc(
            f"Based on {len(used)} of 3 measurements; the rest were "
            f"unavailable for this image and were left out rather than "
            f"counted as zero."), st["note"]))
    else:
        flow.append(Paragraph(_esc(
            "One score for the whole design, combining every measurement "
            "that was available for this image."), st["muted"]))
    return flow


def _level_colour(level: str) -> str:
    return {
        "Excellent": "#16a34a",
        "Very good": "#16a34a",
        "Good": "#2563eb",
        "Fair": "#d97706",
        "Needs improvement": "#dc2626",
    }.get(level, "#111827")


def _suitability_section(ctx: dict, st: dict) -> list:
    """The four usage categories, each with its own outcome."""
    suit = ctx.get("suit") or {}
    flow = _heading("Where This Design Will Work Best", st)

    if not suit.get("available"):
        flow.append(Paragraph(_esc(
            suit.get("note") or "Usage guidance is not available for this "
            "assessment."), st["muted"]))
        return flow

    flow.append(Paragraph(_esc(
        "Checked automatically for every upload; no purpose has to be "
        "chosen."), st["muted"]))

    head_style = ParagraphStyle("sh", parent=st["cellhead"])
    rows = [[Paragraph("Use", head_style),
             Paragraph("Outcome", head_style),
             Paragraph("Why", head_style)]]
    for category in suit.get("categories") or []:
        outcome = str(category.get("outcome") or "")
        ink = OUTCOME_INK.get(outcome, INK)
        rows.append([
            Paragraph(f"<b>{_esc(category.get('name'))}</b>", st["cell"]),
            Paragraph(f'<font color="{ink}"><b>{_esc(outcome)}</b></font>',
                      st["cell"]),
            Paragraph(_esc(" ".join(category.get("notes") or [])),
                      st["cell"]),
        ])

    table = Table(rows,
                  colWidths=[32 * mm, 40 * mm, CONTENT_W - 72 * mm],
                  repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f9fafb")),
        ("LINEBELOW", (0, 0), (-1, 0), 0.7, LINE),
        ("LINEBELOW", (0, 1), (-1, -2), 0.4, colors.HexColor("#f3f4f6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    flow.append(table)
    flow.append(Spacer(1, 5))

    description = str(suit.get("description") or "")
    if description:
        flow.append(Paragraph(_esc("File: " + description), st["small"]))
    flow.append(Paragraph(_esc(suit.get("disclaimer") or ""), st["small"]))
    flow.append(Spacer(1, 4))
    return flow


def _plain_sections(ctx: dict, st: dict) -> list:
    """Positives, then the top three improvements, then the recommendation.

    No scores, no jargon, no model names - this is what an ordinary
    reader takes away from the document.
    """
    plain = ctx.get("plain") or {}
    flow: list = []

    # -- What is working well ------------------------------------------
    flow += _heading("What Is Working Well", st)
    flow.append(Paragraph(_esc(plain.get("summary") or ""), st["muted"]))
    positives = plain.get("positives") or []
    if positives:
        for item in positives:
            flow.append(Paragraph(
                f"<b>{_esc(item.get('label'))}</b> -- "
                f"{_esc(item.get('text'))}",
                st["bullet"], bulletText="\u2022"))
    else:
        flow.append(Paragraph(_esc(
            "No area reached the strong range this time. The suggestions "
            "below are the quickest wins."), st["muted"]))
    flow.append(Spacer(1, 4))

    # -- Improvements, in priority order -------------------------------
    improvements = plain.get("improvements") or []
    title = (f"Top {len(improvements)} Things to Improve"
             if improvements else "Nothing to Improve Right Now")
    flow += _heading(title, st)
    flow.append(Paragraph(_esc("In priority order -- start at the top."),
                          st["muted"]))
    if improvements:
        for index, item in enumerate(improvements, start=1):
            flow.append(Paragraph(
                f"<b>{_esc(item.get('label'))}</b> -- "
                f"{_esc(item.get('text'))}",
                st["bullet"], bulletText=f"{index}."))
    else:
        flow.append(Paragraph(_esc(
            "Every checked area came through strongly."), st["muted"]))
    flow.append(Spacer(1, 4))

    # -- The one closing sentence --------------------------------------
    recommendation = str(ctx.get("recommendation") or "")
    if recommendation:
        flow += _heading("Recommendation", st)
        box = Table([[Paragraph(_esc(recommendation), st["body"])]],
                    colWidths=[CONTENT_W])
        box.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), CV_TINT),
            ("LINEBEFORE", (0, 0), (0, -1), 3, colors.HexColor("#94a3b8")),
            ("LEFTPADDING", (0, 0), (-1, -1), 9),
            ("RIGHTPADDING", (0, 0), (-1, -1), 9),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ]))
        flow.append(box)
        flow.append(Spacer(1, 6))
    return flow


def _combined_breakdown(ctx: dict, st: dict) -> list:
    """Which components went into the score and at what weight."""
    combined = ctx.get("combined") or {}
    meta = combined.get("meta") or {}
    flow = _heading("Combined Score Breakdown", st)

    weights = meta.get("weights") or {}
    if not weights:
        flow.append(Paragraph(_esc(
            "No component breakdown was stored for this record."), st["muted"]))
        return flow

    labels = {"cv": "Design-principle analysis (CV)",
              "clip": "CLIP aesthetic estimate",
              "nima": "NIMA second opinion"}
    native = meta.get("native") or {}
    converted = meta.get("converted") or {}

    rows = [[Paragraph("Component", st["cellhead"]),
             Paragraph("Measured", ParagraphStyle(
                 "m1", parent=st["cellhead"], alignment=TA_CENTER)),
             Paragraph("On 0-100", ParagraphStyle(
                 "m2", parent=st["cellhead"], alignment=TA_CENTER)),
             Paragraph("Weight", ParagraphStyle(
                 "m3", parent=st["cellhead"], alignment=TA_CENTER))]]
    for key, weight in weights.items():
        native_value = native.get(key)
        converted_value = converted.get(key)
        rows.append([
            Paragraph(_esc(labels.get(key, key)), st["cell"]),
            Paragraph(_esc("--" if native_value is None else native_value),
                      st["cellnum"]),
            Paragraph(_esc("--" if converted_value is None
                           else converted_value), st["cellnum"]),
            Paragraph(_esc(f"{float(weight) * 100:.1f}%"), st["cellnum"]),
        ])
    table = Table(rows,
                  colWidths=[70 * mm, 30 * mm, 30 * mm,
                             CONTENT_W - 130 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f9fafb")),
        ("LINEBELOW", (0, 0), (-1, 0), 0.7, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    flow.append(table)
    flow.append(Spacer(1, 4))

    missing = meta.get("missing") or []
    if missing:
        flow.append(Paragraph(_esc(
            "Unavailable for this image and left out of the blend (weights "
            "renormalised across what was available): "
            + ", ".join(missing) + "."), st["note"]))
    return flow


# ---------------------------------------------------------------------------
# Page furniture
# ---------------------------------------------------------------------------
def _page_furniture(canvas, doc) -> None:
    """Title metadata plus the running footer."""
    canvas.saveState()
    canvas.setTitle("DesignScore Assessment Report")
    canvas.setAuthor("DesignScore")
    canvas.setSubject("AI-Powered Graphic Design Quality Assessment")
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(FAINT)
    canvas.drawString(MARGIN, 11 * mm,
                      "DesignScore - AI-Powered Graphic Design Quality "
                      "Assessment")
    canvas.drawRightString(PAGE_W - MARGIN, 11 * mm, f"Page {canvas.getPageNumber()}")
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.6)
    canvas.line(MARGIN, 14 * mm, PAGE_W - MARGIN, 14 * mm)
    canvas.restoreState()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def build_pdf(ctx: dict, image_path: str = "") -> bytes:
    """Render the report context into PDF bytes.

    ``ctx`` is the dictionary ``_report_context()`` already builds for the
    HTML report, so both documents read exactly the same stored numbers
    and reveal exactly the same thing: ``ctx["show_details"]`` is the
    viewer's role, read from the database in ``app.py``.

    Ordinary readers get the combined score, the usage suitability, the
    plain-English feedback and the recommendation. Administrators get
    those plus every technical section below.
    """
    record = ctx["r"]
    st = _styles()
    show_details = bool(ctx.get("show_details"))

    story: list = []
    story.append(Paragraph(_safe("Design Assessment Report"), st["title"]))
    story.append(Paragraph(_esc(
        f'{record.get("filename")}  \u00b7  Assessed on {ctx.get("when")}  '
        f'\u00b7  Report #{record.get("id")}'), st["sub"]))

    # 1. The design itself.
    story += _heading("Your Design", st)
    image = _design_image(image_path, st)
    if image is not None:
        story.append(image)
        story.append(Spacer(1, 8))
    else:
        story.append(Paragraph(_esc(
            "The preview file could not be opened."), st["muted"]))
    swatches = _swatches(record.get("palette"))
    if swatches is not None:
        story.append(swatches)
        story.append(Spacer(1, 3))
        story.append(Paragraph(_esc("Main colours found in your design."),
                               st["small"]))
    story.append(Spacer(1, 6))

    # 2. ONE combined score - the only score an ordinary reader sees.
    story += _combined_section(ctx, st)

    # 3. Where the design will work best, assessed automatically.
    story += _suitability_section(ctx, st)

    # 4. Plain-English feedback and the closing recommendation.
    story += _plain_sections(ctx, st)

    # 5. Technical sections - administrators only, role-gated.
    if show_details:
        story += _combined_breakdown(ctx, st)

        story += _heading("Scores at a Glance", st)
        story += _scores_table(ctx, st)
        story.append(Paragraph(_safe(NEVER_COMBINED), st["note"]))

        story += _heading("Design Principle Scores", st)
        story.append(Paragraph(_esc(
            "Category scores for each principle, out of 100."), st["muted"]))
        story.append(_principles_table(record, st))
        story.append(Spacer(1, 6))

        feedback = ctx.get("fb") or {}
        story += _feedback_section(
            "Strengths", "What your design already does well.",
            feedback.get("strengths") or [], "strengths", st,
            "No principle reached the strength mark this time.")
        story += _feedback_section(
            "Areas to Improve", "Weaknesses we found in your design.",
            feedback.get("weaknesses") or [], "weaknesses", st,
            "Nothing fell below the weakness mark.")
        story += _feedback_section(
            "Recommended Actions",
            "Recommendations to improve your design, easiest fix first.",
            feedback.get("recommendations") or [], "recommendations", st,
            "No action needed right now.")

        story += _clip_section(ctx, st)
        story += _nima_section(ctx, st)

        story += _heading("Technical AI Details", st)
        ai = ctx.get("ai") or {}
        nima = ctx.get("nima") or {}
        story.append(Paragraph(_esc(
            f'CLIP model: {ai.get("model")} - {ai.get("label")} - '
            f'{ai.get("status")}. Method: zero-shot AI assessment using a '
            "pre-trained model."), st["tech"]))
        story.append(Paragraph(_esc(
            f'NIMA model: {nima.get("model")} - {nima.get("label")} - '
            f'{nima.get("status")}. Reported on its native 0-10 scale.'),
            st["tech"]))
        story.append(Paragraph(_esc(
            "The design-principle scores are calculated separately through "
            "computer-vision analysis. No model was trained on this "
            "project's data."), st["tech"]))

    story.append(Spacer(1, 10))
    story.append(Paragraph(_esc(
        f'Generated by DesignScore - AI-Powered Graphic Design Quality '
        f'Assessment. {ctx.get("when")}'), st["small"]))

    buffer = io.BytesIO()
    document = SimpleDocTemplate(
        buffer, pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN, bottomMargin=20 * mm,
        title="DesignScore Assessment Report",
        author="DesignScore",
    )
    document.build(story, onFirstPage=_page_furniture,
                   onLaterPages=_page_furniture)
    return buffer.getvalue()
