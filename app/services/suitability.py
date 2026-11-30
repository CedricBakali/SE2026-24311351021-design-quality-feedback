"""Automatic usage-suitability assessment (four categories, no user input).

The designer never picks a purpose: this service looks at what the file
actually is - pixels, aspect ratio, format, size - plus the combined
quality score, and says where the design is likely to work.

The four categories
-------------------
1. Social media            feed posts, stories, profile graphics
2. Printing                posters, flyers, cards, photos
3. Professional use        presentations, client work, portfolios, web
4. General digital sharing email, messaging, blogs, documents

The four outcomes (best to worst)
---------------------------------
``Suitable`` / ``Suitable with improvements`` /
``Needs technical checking`` / ``Not recommended``

Honesty rules this module keeps
-------------------------------
* **Pixels are not DPI.** Printing guidance is derived from pixel counts
  and a stated pixel density (ppi) assumption only. A DPI value is never
  read, guessed or claimed - see ``PRINT_DISCLAIMER``.
* **No guarantees.** Every outcome is a likelihood, not a promise; the
  wording says so and ``DISCLAIMER`` is attached to every assessment.
* **Balanced, not auto-rejecting.** The weakest of resolution and quality
  decides, so a design that needs work comes back as "Suitable with
  improvements" or "Needs technical checking" first. "Not recommended" is
  reserved for physically too-small files or a very low quality score.
* **Fail-soft.** An unreadable file yields ``available: False`` and no
  invented numbers.
"""
from __future__ import annotations

import math
import os

from PIL import Image

# --------------------------------------------------------------------- #
# Outcomes - fixed strings, used verbatim in the DB, HTML, report and PDF
# --------------------------------------------------------------------- #
SUITABLE = "Suitable"
WITH_IMPROVEMENTS = "Suitable with improvements"
TECHNICAL_CHECK = "Needs technical checking"
NOT_RECOMMENDED = "Not recommended"

#: Worst -> best, so outcomes can be compared with index().
OUTCOMES = (NOT_RECOMMENDED, TECHNICAL_CHECK, WITH_IMPROVEMENTS, SUITABLE)

#: Applied to every assessment: suitability is a likelihood, never a promise.
DISCLAIMER = (
    "These are guidance outcomes based on the file's pixels and its "
    "measured quality, not a guarantee. Printers, platforms and viewers "
    "all apply their own requirements, so check the destination's "
    "specification before you commit."
)

#: Pixels are not DPI. This sentence travels with every printing outcome.
PRINT_DISCLAIMER = (
    "Printing depends on pixel count and pixel density (ppi). This file "
    "does not report a DPI value, so the real print resolution cannot be "
    "confirmed from the image alone - the numbers below assume a pixel "
    "density and must be checked against your printer or prepress "
    "settings."
)

#: Pixel-density assumptions used to translate pixels into print size.
#: Stated as assumptions precisely because DPI is NOT known.
PRINT_PPI_HIGH = 300   # press-quality density
PRINT_PPI_LOW = 150    # draft / large-format density

#: Resolution tiers per category, in pixels of the limiting side.
#: (suitable_at, improve_at, check_at) evaluated on the chosen side.
_SOCIAL_SHORT = (1000, 600, 400)
_PRINT_SHORT = (1800, 1200, 600)
_PRO_SHORT = (2000, 1200, 800)
_GENERAL_LONG = (800, 400, 200)

#: Quality tiers from the combined 0-100 score.
#: None (unknown quality) lands on the "needs checking" tier.
_QUALITY_TIERS = ((70, 3), (55, 2), (45, 1))
_QUALITY_UNKNOWN_TIER = 1
_QUALITY_NOT_RECOMMENDED_BELOW = 45

CATEGORIES = (
    ("social_media", "Social media"),
    ("printing", "Printing"),
    ("professional", "Professional use"),
    ("general", "General digital sharing"),
)

#: Shown where an outcome is rendered, so no reading reads as a promise.
OUTCOME_NOTE = "A likelihood based on this file, not a guarantee."

#: One short phrase per outcome for the COMPACT "Suggested uses" list on
#: the simplified result page. The full outcome name and the detailed
#: explanations are still shown in the detailed assessment; this is only
#: the glanceable version of the same stored value - it never changes an
#: outcome.
SHORT_OUTCOME = {
    SUITABLE: "Ready to use",
    WITH_IMPROVEMENTS: "Good after a few small fixes",
    TECHNICAL_CHECK: "Check the file before using it",
    NOT_RECOMMENDED: "Best avoided for this use",
}


# --------------------------------------------------------------------- #
# Reading the file
# --------------------------------------------------------------------- #
def read_image_properties(path: str) -> dict:
    """Width, height, format and byte size of an image. Never raises.

    A failure returns whatever could be read (often all ``None``) so the
    caller can mark the assessment unavailable instead of guessing.
    """
    props = {
        "width": None,
        "height": None,
        "format": None,
        "size_bytes": None,
    }
    if not path:
        return props

    try:
        props["size_bytes"] = int(os.path.getsize(path))
    except (OSError, ValueError):
        pass

    try:
        with Image.open(path) as image:
            width, height = image.size
            props["width"] = int(width)
            props["height"] = int(height)
            props["format"] = (image.format or "").upper() or None
    except Exception:  # noqa: BLE001 - unreadable file, keep what we have
        pass

    return props


def _as_int(value) -> int | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        number = int(value)
    except (TypeError, ValueError):
        return None
    return number if number > 0 else None


def _as_number(value) -> float | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return None if number != number else number


def _aspect_label(width: int, height: int) -> str:
    """'16:9', '4:5', '1:1' ... reduced by the greatest common divisor."""
    if not width or not height:
        return ""
    divisor = math.gcd(int(width), int(height))
    if not divisor:
        return ""
    rw, rh = int(width) // divisor, int(height) // divisor
    # Very thin ratios (13:731) read worse as numbers than as a shape.
    if rw > 40 or rh > 40:
        ratio = width / height
        if ratio >= 1:
            return f"{ratio:.1f}:1 wide"
        return f"1:{1 / ratio:.1f} tall"
    return f"{rw}:{rh}"


def describe_properties(props: dict) -> str:
    """One human line: '1080 x 1080 px (1.2 MP), PNG, 245 KB'."""
    width, height = _as_int(props.get("width")), _as_int(props.get("height"))
    parts = []
    if width and height:
        mp = width * height / 1_000_000
        area = (f"{width} x {height} px"
                + (f" ({mp:.1f} MP)" if mp >= 0.1 else ""))
        parts.append(area)
    if props.get("format"):
        parts.append(str(props["format"]))
    size = _as_number(props.get("size_bytes"))
    if size is not None:
        parts.append(_human_bytes(size))
    return ", ".join(parts) if parts else "File details unavailable"


def _human_bytes(size: float) -> str:
    if size < 1024:
        return f"{int(size)} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.0f} KB"
    return f"{size / (1024 * 1024):.1f} MB"


# --------------------------------------------------------------------- #
# Tiers
# --------------------------------------------------------------------- #
def _resolution_tier(side: int | None, thresholds) -> int:
    """3 = suitable, 2 = with improvements, 1 = check, 0 = not recommended."""
    if side is None:
        return _QUALITY_UNKNOWN_TIER  # dimensions unknown: cannot confirm
    suitable_at, improve_at, check_at = thresholds
    if side >= suitable_at:
        return 3
    if side >= improve_at:
        return 2
    if side >= check_at:
        return 1
    return 0


def _quality_tier(score) -> int:
    if score is None:
        return _QUALITY_UNKNOWN_TIER
    if score < _QUALITY_NOT_RECOMMENDED_BELOW:
        return 0
    for floor, tier in _QUALITY_TIERS:
        if score >= floor:
            return tier
    return _QUALITY_UNKNOWN_TIER


_TIER_OUTCOME = {
    3: SUITABLE,
    2: WITH_IMPROVEMENTS,
    1: TECHNICAL_CHECK,
    0: NOT_RECOMMENDED,
}


# --------------------------------------------------------------------- #
# Notes (format and file size feed these, they never change an outcome)
# --------------------------------------------------------------------- #
def _format_note(props: dict, category: str) -> str | None:
    fmt = str(props.get("format") or "").upper()
    if not fmt:
        return None
    if category == "printing" and fmt in {"JPEG", "JPG", "GIF", "WEBP"}:
        return (f"{fmt} is a compressed format: check it closely at final "
                f"print size, because compression can show up as softness "
                f"or blocking in large prints.")
    if fmt == "GIF" and category in {"professional", "general"}:
        return ("GIF holds a limited palette, so gradients and photographs "
                "can band. Export PNG or JPG for sharing.")
    if fmt == "BMP" and category in {"professional", "general"}:
        return ("BMP files are very large for their size - convert to PNG "
                "or JPG before uploading or emailing.")
    return None


def _size_note(props: dict) -> str | None:
    width = _as_int(props.get("width"))
    height = _as_int(props.get("height"))
    size = _as_number(props.get("size_bytes"))
    if not width or not height or size is None:
        return None
    per_pixel = size / float(width * height)
    if per_pixel < 0.4:
        return ("This file is small for its pixel count, which often means "
                "heavy compression - zoom in on text and edges before you "
                "publish it.")
    if per_pixel > 12:
        return ("This file is unusually large for its pixel count, so it "
                "may be slow to upload or email.")
    return None


# --------------------------------------------------------------------- #
# The assessment
# --------------------------------------------------------------------- #
def assess_suitability(properties: dict, quality_score=None) -> dict:
    """Rate a design across the four usage categories.

    Args:
        properties:     output of :func:`read_image_properties`.
        quality_score:  the combined 0-100 score, or None when unknown.

    Returns:
        A dict with ``available``, ``categories`` (four entries, each with
        ``key``/``name``/``outcome``/``notes``), ``overall``, ``best_use``
        and the two disclaimer strings. ``available`` is False when the
        file could not be read at all.
    """
    properties = properties or {}
    width = _as_int(properties.get("width"))
    height = _as_int(properties.get("height"))
    has_dimensions = bool(width and height)

    quality = _as_number(quality_score)
    if quality is not None:
        quality = max(0.0, min(100.0, quality))

    readable = has_dimensions or _as_number(properties.get("size_bytes")) is not None
    short = min(width, height) if has_dimensions else None
    long_ = max(width, height) if has_dimensions else None

    res_tiers = {
        "social_media": _resolution_tier(short, _SOCIAL_SHORT),
        "printing": _resolution_tier(short, _PRINT_SHORT),
        "professional": _resolution_tier(long_, _PRO_SHORT),
        "general": _resolution_tier(long_, _GENERAL_LONG),
    }
    qual_tier = _quality_tier(quality)

    size_note = _size_note(properties)
    categories = []
    for key, name in CATEGORIES:
        # Weakest wins: the worse of "will it fit?" and "is it good?".
        tier = min(res_tiers[key], qual_tier)
        notes = []

        if not has_dimensions:
            notes.append(
                "The image size could not be read from this file, so the "
                "resolution could not be checked."
            )
        if key == "printing":
            # The pixels-vs-DPI distinction travels with EVERY printing
            # outcome, whether or not the dimensions could be read.
            if has_dimensions:
                notes.append(_print_size_note(width, height, short))
            notes.append(PRINT_DISCLAIMER)
            if has_dimensions and res_tiers[key] < 3:
                notes.append(
                    f"The short side is {short} px, which limits how large "
                    f"this can print at press density. Ask for a larger "
                    f"export if the finished piece needs to be big."
                )
        elif has_dimensions and res_tiers[key] < 3:
            notes.append(_resolution_note(key, short, long_, res_tiers[key]))

        if quality is None:
            notes.append(
                "The quality score was unavailable for this assessment, so "
                "quality could not be confirmed either."
            )
        elif qual_tier < res_tiers[key]:
            notes.append(
                f"Quality is the limiting factor here (score "
                f"{round(quality)}/100): improving the design itself would "
                f"lift this outcome before anything else."
            )

        fmt_note = _format_note(properties, key)
        if fmt_note:
            notes.append(fmt_note)
        if size_note and key in {"social_media", "general"}:
            notes.append(size_note)

        categories.append({
            "key": key,
            "name": name,
            "outcome": _TIER_OUTCOME[tier],
            "tier": tier,
            "notes": [note for note in notes if note],
        })

    ranked = sorted(categories,
                    key=lambda item: (-item["tier"], item["name"]))
    best = ranked[0]
    overall = best["outcome"] if readable else TECHNICAL_CHECK

    return {
        "available": readable,
        "quality_score": None if quality is None else round(quality),
        "quality_known": quality is not None,
        "has_dimensions": has_dimensions,
        "width": width,
        "height": height,
        "aspect": _aspect_label(width, height) if has_dimensions else "",
        "description": describe_properties(properties),
        "categories": categories,
        "overall": overall,
        "best_use": best["name"],
        "best_outcome": best["outcome"],
        "disclaimer": DISCLAIMER,
        "print_disclaimer": PRINT_DISCLAIMER,
        "outcome_note": OUTCOME_NOTE,
        "ppi_high": PRINT_PPI_HIGH,
        "ppi_low": PRINT_PPI_LOW,
    }


def _print_size_note(width: int, height: int, short: int) -> str:
    """Largest print size at two stated pixel densities - never DPI."""
    wide_in = width / PRINT_PPI_HIGH
    tall_in = height / PRINT_PPI_HIGH
    wide_low = width / PRINT_PPI_LOW
    tall_low = height / PRINT_PPI_LOW
    return (
        f"At {PRINT_PPI_HIGH} ppi these {width} x {height} pixels would "
        f"print about {wide_in:.1f} x {tall_in:.1f} in; at "
        f"{PRINT_PPI_LOW} ppi about {wide_low:.1f} x {tall_low:.1f} in. "
        f"Print size shrinks as the required pixel density rises."
    )


def _resolution_note(key: str, short, long_, tier: int) -> str:
    if tier == 0:
        return ("This image is too small in pixels for this use - it will "
                "look soft or blocky. Re-export the design at a larger "
                "size rather than scaling this file up.")
    if key == "social_media":
        return (f"Short side is {short} px. Social platforms resize "
                f"aggressively, so a larger export keeps text crisp.")
    if key == "professional":
        return (f"Longest side is {long_} px. On a large screen or "
                f"projector this may show visible pixelation.")
    return (f"Longest side is {long_} px, which is on the small side for "
            f"this use.")
