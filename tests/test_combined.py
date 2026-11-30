"""Combined score: arithmetic, NIMA conversion, renormalisation, levels.

These tests pin the maths down so a later re-weighting has to be a
deliberate, reviewed change. Nothing here touches a model: every input
is a plain number.
"""
from __future__ import annotations

import math

import pytest

from app.services import combined
from config import combined_weights


# ------------------------------------------------------------- NIMA scale

def test_nima_is_multiplied_by_ten():
    assert combined.nima_to_100(7.2) == 72.0
    assert combined.nima_to_100(0) == 0.0
    assert combined.nima_to_100(10) == 100.0
    assert combined.nima_to_100(5.55) == pytest.approx(55.5)


def test_nima_conversion_is_clamped():
    assert combined.nima_to_100(12.0) == 100.0
    assert combined.nima_to_100(-3.0) == 0.0


def test_nima_unavailable_stays_unavailable():
    """None must never become 0 - that would silently average in a zero."""
    assert combined.nima_to_100(None) is None
    assert combined.nima_to_100("not a number") is None
    assert combined.nima_to_100(True) is None
    assert combined.nima_to_100(float("nan")) is None


# --------------------------------------------------------- basic blending

def test_full_blend_uses_configured_weights():
    # cv 0.50 * 80 + clip 0.25 * 60 + nima(7.0 -> 70) 0.25 * 70
    #   = 40 + 15 + 17.5 = 72.5 -> round() uses banker's rounding -> 72
    out = combined.combine(cv_score=80, clip_score=60, nima_score=7.0)
    assert out is not None
    assert out["raw_score"] == 72.5
    assert out["score"] == round(72.5)
    assert out["partial"] is False
    assert out["used"] == ["cv", "clip", "nima"]
    assert out["missing"] == []


def test_weights_come_from_one_configurable_place():
    weights = combined_weights()
    assert set(weights) == {"cv", "clip", "nima"}
    assert math.isclose(sum(weights.values()), 1.0, abs_tol=1e-9)
    assert weights["cv"] == 0.50
    assert weights["clip"] == 0.25
    assert weights["nima"] == 0.25


def test_component_values_are_clamped_to_scale():
    out = combined.combine(cv_score=140, clip_score=-5, nima_score=99.0)
    assert out["converted"]["cv"] == 100.0
    assert out["converted"]["clip"] == 0.0
    assert out["converted"]["nima"] == 100.0


# ------------------------------------------------------- missing pieces

def test_missing_component_renormalises_instead_of_zeroing():
    # Only CV and CLIP: 0.50 / 0.75 -> 0.6667 and 0.25 / 0.75 -> 0.3333
    out = combined.combine(cv_score=90, clip_score=30, nima_score=None)
    assert out["partial"] is True
    assert out["used"] == ["cv", "clip"]
    assert out["missing"] == ["nima"]
    assert math.isclose(out["weights"]["cv"], 2 / 3, abs_tol=1e-6)
    assert math.isclose(out["weights"]["clip"], 1 / 3, abs_tol=1e-6)
    assert math.isclose(sum(out["weights"].values()), 1.0, abs_tol=1e-9)
    # 90 * 2/3 + 30 * 1/3 = 60 + 10 = 70 - NOT (90+30+0)/3 = 40
    assert out["score"] == 70


def test_missing_clip_keeps_cv_and_nima():
    out = combined.combine(cv_score=80, clip_score=None, nima_score=6.0)
    assert out["partial"] is True
    assert out["missing"] == ["clip"]
    # 80 * (0.5/0.75) + 60 * (0.25/0.75) = 53.333 + 20 = 73.333
    assert out["score"] == 73


def test_single_available_component_takes_full_weight():
    out = combined.combine(cv_score=None, clip_score=None, nima_score=8.0)
    assert out["score"] == 80
    assert out["partial"] is True
    assert out["used"] == ["nima"]
    assert out["weights"] == {"nima": 1.0}


def test_no_usable_component_means_no_combined_score():
    assert combined.combine() is None
    assert combined.combine(cv_score=None, clip_score=None,
                            nima_score=None) is None
    assert combined.combine(cv_score="abc", clip_score=object(),
                            nima_score=None) is None


def test_zero_is_a_value_not_a_missing_one():
    """A real 0 must count as available; only None means unavailable."""
    out = combined.combine(cv_score=0, clip_score=None, nima_score=None)
    assert out is not None
    assert out["score"] == 0
    assert out["used"] == ["cv"]
    assert out["partial"] is True


def test_all_weights_zero_falls_back_to_equal_split():
    out = combined.combine(cv_score=60, clip_score=80, nima_score=None,
                           weights={"cv": 0, "clip": 0, "nima": 0})
    assert out["score"] == 70
    assert math.isclose(sum(out["weights"].values()), 1.0, abs_tol=1e-9)


def test_zero_weight_excludes_a_component():
    out = combined.combine(cv_score=100, clip_score=0, nima_score=10.0,
                           weights={"cv": 1.0, "clip": 0.0, "nima": 0.0})
    assert out["used"] == ["cv"]
    assert out["missing"] == ["clip", "nima"]
    assert out["partial"] is True
    assert out["score"] == 100


def test_negative_weight_is_clamped_not_subtracted():
    out = combined.combine(cv_score=80, clip_score=80, nima_score=8.0,
                           weights={"cv": 1.0, "clip": -5.0, "nima": 1.0})
    assert out["score"] == 80


# --------------------------------------------------------- quality level

def test_quality_bands_are_fixed_and_inclusive():
    assert combined.quality_level(100) == "Excellent"
    assert combined.quality_level(85) == "Excellent"
    assert combined.quality_level(84) == "Very good"
    assert combined.quality_level(70) == "Very good"
    assert combined.quality_level(69) == "Good"
    assert combined.quality_level(55) == "Good"
    assert combined.quality_level(54) == "Fair"
    assert combined.quality_level(45) == "Fair"
    assert combined.quality_level(44) == "Needs improvement"
    assert combined.quality_level(0) == "Needs improvement"


def test_level_is_derived_from_the_combined_score():
    out = combined.combine(cv_score=88, clip_score=86, nima_score=8.7)
    assert out["level"] == combined.quality_level(out["score"])
    assert out["level"] == "Excellent"


def test_level_handles_missing_input():
    assert combined.quality_level(None) == ""
    assert combined.quality_level("abc") == ""


# ------------------------------------------------------------- metadata

def test_metadata_reports_both_native_and_converted_scales():
    out = combined.combine(cv_score=80, clip_score=60, nima_score=7.0)
    assert out["native"]["nima"] == 7.0          # still 0-10
    assert out["converted"]["nima"] == 70.0      # shown on 0-100
    assert combined.COMPONENT_SCALES["nima"] == "0-10"
    assert combined.COMPONENT_SCALES["cv"] == "0-100"


def test_repeatability():
    a = combined.combine(cv_score=71, clip_score=58, nima_score=6.4)
    b = combined.combine(cv_score=71, clip_score=58, nima_score=6.4)
    assert a == b
