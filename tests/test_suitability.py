"""Usage suitability: four categories, four outcomes, honest print wording.

Guard rails covered here:
* dimensions/format/size are read from the real file, fail-soft;
* the four categories and four outcomes are fixed strings;
* pixels are never presented as DPI, and DPI is never claimed;
* a workable design is not auto-rejected (improve before reject);
* an unreadable file reports unavailable instead of guessing.
"""
from __future__ import annotations

import os
import re

import pytest

from app.services import suitability as S


def _png(path, size=(1200, 1200), colour=(40, 90, 160)):
    from PIL import Image

    Image.new("RGB", size, colour).save(path, format="PNG")
    return path


# ------------------------------------------------------------- reading

def test_reads_real_dimensions_format_and_size(tmp_path):
    path = _png(str(tmp_path / "a.png"), size=(1080, 1350))
    props = S.read_image_properties(path)
    assert props["width"] == 1080
    assert props["height"] == 1350
    assert props["format"] == "PNG"
    assert props["size_bytes"] == os.path.getsize(path)
    assert props["size_bytes"] > 0


def test_read_is_fail_soft_on_missing_file():
    props = S.read_image_properties("does/not/exist.png")
    assert props["width"] is None
    assert props["height"] is None
    assert props["format"] is None
    assert props["size_bytes"] is None


def test_read_is_fail_soft_on_empty_path():
    assert S.read_image_properties("")["width"] is None


# ------------------------------------------------------------- structure

def test_all_four_categories_are_always_reported():
    out = S.assess_suitability({"width": 1200, "height": 1200}, 80)
    assert [c["key"] for c in out["categories"]] == [
        "social_media", "printing", "professional", "general"]
    assert [c["name"] for c in out["categories"]] == [
        "Social media", "Printing", "Professional use",
        "General digital sharing"]


def test_outcomes_are_only_the_four_allowed_strings():
    allowed = {S.SUITABLE, S.WITH_IMPROVEMENTS, S.TECHNICAL_CHECK,
               S.NOT_RECOMMENDED}
    assert S.OUTCOMES == (S.NOT_RECOMMENDED, S.TECHNICAL_CHECK,
                          S.WITH_IMPROVEMENTS, S.SUITABLE)
    for props in ({"width": 100, "height": 100},
                  {"width": 4000, "height": 4000},
                  {"width": 1080, "height": 1080}):
        for quality in (None, 10, 50, 95):
            out = S.assess_suitability(props, quality)
            assert {c["outcome"] for c in out["categories"]} <= allowed
            assert out["overall"] in allowed


def test_unreadable_file_is_marked_unavailable():
    out = S.assess_suitability({}, None)
    assert out["available"] is False
    assert out["has_dimensions"] is False
    assert out["quality_known"] is False
    # Still four categories, still nothing invented.
    assert len(out["categories"]) == 4
    assert out["width"] is None


# ---------------------------------------------------------- happy path

def test_large_high_quality_design_is_suitable_everywhere():
    out = S.assess_suitability({"width": 2400, "height": 3508,
                                "format": "PNG",
                                "size_bytes": 3_000_000}, 88)
    assert out["available"] is True
    assert out["overall"] == S.SUITABLE
    assert all(c["outcome"] == S.SUITABLE for c in out["categories"])
    assert out["best_use"] is not None


def test_balanced_not_auto_rejecting():
    """A decent 1200px design with a Fair-good score is improved, not banned."""
    out = S.assess_suitability({"width": 1200, "height": 1200}, 60)
    outcomes = {c["key"]: c["outcome"] for c in out["categories"]}
    assert outcomes["social_media"] == S.WITH_IMPROVEMENTS
    assert outcomes["general"] == S.WITH_IMPROVEMENTS
    assert S.NOT_RECOMMENDED not in outcomes.values()


def test_tiny_file_is_not_recommended_but_says_why():
    out = S.assess_suitability({"width": 120, "height": 120}, 90)
    outcomes = {c["key"]: c["outcome"] for c in out["categories"]}
    assert outcomes["social_media"] == S.NOT_RECOMMENDED
    social = next(c for c in out["categories"]
                  if c["key"] == "social_media")
    assert any("too small in pixels" in n for n in social["notes"])


def test_quality_can_limit_but_is_explained():
    out = S.assess_suitability({"width": 3000, "height": 3000}, 35)
    printing = next(c for c in out["categories"] if c["key"] == "printing")
    assert printing["outcome"] == S.NOT_RECOMMENDED
    assert any("Quality is the limiting factor" in n
               for n in printing["notes"])


def test_unknown_quality_caps_outcome_at_needs_checking():
    out = S.assess_suitability({"width": 3000, "height": 3000}, None)
    assert out["quality_known"] is False
    assert all(c["outcome"] == S.TECHNICAL_CHECK
               for c in out["categories"])
    assert any("quality score was unavailable" in n
               for c in out["categories"] for n in c["notes"])


# ------------------------------------------------------------- printing

def test_printing_always_carries_the_dpi_disclaimer():
    out = S.assess_suitability({"width": 2400, "height": 3508}, 85)
    printing = next(c for c in out["categories"] if c["key"] == "printing")
    assert any("DPI" in n for n in printing["notes"])
    assert any("cannot be confirmed" in n for n in printing["notes"])
    assert out["print_disclaimer"] == S.PRINT_DISCLAIMER


def test_print_advice_uses_pixels_and_ppi_never_a_claimed_dpi():
    out = S.assess_suitability({"width": 1500, "height": 2100}, 80)
    printing = next(c for c in out["categories"] if c["key"] == "printing")
    joined = " ".join(printing["notes"])
    assert "pixels" in joined
    assert "ppi" in joined
    # No number is ever presented as a DPI value.
    assert not re.search(r"\d+\s*dpi", joined, re.IGNORECASE)
    assert "1500 x 2100 pixels" in joined
    # The stated ppi assumptions produce sensible inch figures.
    assert "5.0 x 7.0 in" in joined        # at 300 ppi
    assert "10.0 x 14.0 in" in joined      # at 150 ppi


def test_print_disclaimer_is_attached_to_the_whole_assessment():
    out = S.assess_suitability({"width": 800, "height": 600}, 70)
    assert out["disclaimer"] == S.DISCLAIMER
    assert "not a guarantee" in out["disclaimer"].lower()


def test_print_outcome_depends_on_the_short_side():
    # 1200 x 1800 -> short 1200 -> "with improvements"
    out = S.assess_suitability({"width": 1200, "height": 1800}, 85)
    printing = next(c for c in out["categories"] if c["key"] == "printing")
    assert printing["outcome"] == S.WITH_IMPROVEMENTS

    # 600 x 900 -> short 600 -> "needs technical checking"
    out = S.assess_suitability({"width": 600, "height": 900}, 85)
    printing = next(c for c in out["categories"] if c["key"] == "printing")
    assert printing["outcome"] == S.TECHNICAL_CHECK


# ------------------------------------------------------- format & size

def test_compressed_format_gets_a_print_note():
    out = S.assess_suitability({"width": 2400, "height": 3508,
                                "format": "JPEG"}, 85)
    printing = next(c for c in out["categories"] if c["key"] == "printing")
    assert any("JPEG" in n and "compressed" in n for n in printing["notes"])


def test_very_small_file_gets_a_compression_warning():
    out = S.assess_suitability({"width": 2000, "height": 2000,
                                "format": "PNG", "size_bytes": 20_000}, 85)
    general = next(c for c in out["categories"] if c["key"] == "general")
    assert any("small for its pixel count" in n for n in general["notes"])


def test_format_never_changes_an_outcome_on_its_own():
    """Same pixels + quality, different format -> same outcomes."""
    a = S.assess_suitability({"width": 1600, "height": 900,
                              "format": "PNG"}, 75)
    b = S.assess_suitability({"width": 1600, "height": 900,
                              "format": "JPEG"}, 75)
    assert ([c["outcome"] for c in a["categories"]]
            == [c["outcome"] for c in b["categories"]])


# --------------------------------------------------------- presentation

def test_describe_properties_is_human_readable():
    text = S.describe_properties({"width": 1080, "height": 1080,
                                  "format": "PNG", "size_bytes": 250_880})
    assert "1080 x 1080 px" in text
    assert "PNG" in text
    assert "245 KB" in text


def test_describe_properties_fails_soft():
    assert S.describe_properties({}) == "File details unavailable"


def test_aspect_ratio_is_reduced():
    assert S.assess_suitability({"width": 1080, "height": 1080})["aspect"] \
        == "1:1"
    assert S.assess_suitability({"width": 1920, "height": 1080})["aspect"] \
        == "16:9"
    assert S.assess_suitability({"width": 1080, "height": 1350})["aspect"] \
        == "4:5"
    assert S.assess_suitability({"width": 1000, "height": 1000},
                                )["aspect"] == "1:1"


def test_missing_dimensions_report_an_unavailable_description():
    out = S.assess_suitability({"size_bytes": 4096}, 70)
    assert out["has_dimensions"] is False
    assert out["aspect"] == ""
    printing = next(c for c in out["categories"] if c["key"] == "printing")
    assert any("could not be read" in n for n in printing["notes"])


def test_outcome_note_says_it_is_not_a_guarantee():
    out = S.assess_suitability({"width": 1600, "height": 1600}, 80)
    assert "not a guarantee" in out["outcome_note"].lower()


@pytest.mark.parametrize("props,quality", [
    ({"width": 1080, "height": 1080}, 72),
    ({"width": 640, "height": 480}, 40),
    ({"width": 3000, "height": 2000, "format": "JPEG",
      "size_bytes": 900_000}, None),
])
def test_assessment_is_deterministic(props, quality):
    a = S.assess_suitability(dict(props), quality)
    b = S.assess_suitability(dict(props), quality)
    assert a == b
