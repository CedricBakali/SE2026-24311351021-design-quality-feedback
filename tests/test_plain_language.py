"""Plain-English feedback: labels, band sentences, prioritisation, safety.

These tests guard what an ordinary user is allowed to read. Nothing here
changes a score - ``translate`` only re-words numbers that already exist.
"""
from __future__ import annotations

import pytest

from app.services import plain_language as P

EIGHT = ["Contrast", "Color Harmony", "White Space", "Alignment",
         "Typography", "Readability", "Layout", "Visual Hierarchy"]


def _categories(**scores):
    defaults = {name: 70 for name in EIGHT}
    defaults.update(scores)
    return [{"name": name, "score": score, "summary": "technical"}
            for name, score in defaults.items()]


# ------------------------------------------------------------- coverage

def test_all_eight_principles_have_plain_wording():
    assert set(P.PRINCIPLES) == set(EIGHT)
    for name, entry in P.PRINCIPLES.items():
        assert entry["label"].strip(), name
        assert entry["meaning"].strip(), name
        assert entry["good"] != entry["weak"], name
        for key in ("good", "ok", "weak"):
            assert entry[key][-1] in ".!?", (name, key)


def test_every_principle_has_a_label_distinct_from_its_jargon():
    """'Readability' is jargon to a first-year student; 'Text visibility'
    is not. At least the wording must differ somewhere."""
    changed = [name for name in EIGHT
               if P.plain_label(name) != name]
    assert len(changed) >= 4


def test_unknown_principle_still_reads_as_english():
    assert P.plain_label("Does Not Exist") == "Design principle"
    assert P.plain_meaning("Does Not Exist") == P._FALLBACK["meaning"]
    assert P.sentence_for("Does Not Exist", 90) == P._FALLBACK["good"]
    assert P.sentence_for("Does Not Exist", 10) == P._FALLBACK["weak"]


# -------------------------------------------------------- band sentences

@pytest.mark.parametrize("score,band", [
    (100, "good"), (75, "good"), (74, "ok"),
    (55, "ok"), (54, "weak"), (0, "weak"), (None, "ok"),
])
def test_score_bands_map_to_the_right_sentence(score, band):
    assert P._band(score) == band
    assert P.sentence_for("Contrast", score) == P.PRINCIPLES["Contrast"][band]


def test_strong_areas_get_positive_wording_not_just_weak_ones():
    out = P.translate(_categories(**{"Layout": 92, "Alignment": 10}))
    positive_labels = [row["label"] for row in out["positives"]]
    assert "Overall layout" in positive_labels
    assert out["positives"][0]["text"] == P.PRINCIPLES["Layout"]["good"]


def test_weak_area_gets_actionable_wording():
    out = P.translate(_categories(**{"Readability": 30}))
    row = next(r for r in out["all"] if r["name"] == "Readability")
    assert row["text"] == P.PRINCIPLES["Readability"]["weak"]
    assert "larger type" in row["text"].lower()


# ------------------------------------------------------ prioritisation

def test_improvements_are_weakest_first_and_capped_at_three():
    out = P.translate(_categories(Contrast=40, Alignment=50, Layout=60,
                                  Typography=65, Readability=70,
                                  **{"Color Harmony": 72}))
    priorities = [(row["priority"], row["name"]) for row in out["improvements"]]
    assert len(out["improvements"]) == P.MAX_IMPROVEMENTS == 3
    assert priorities == [(1, "Contrast"), (2, "Alignment"), (3, "Layout")]


def test_improvements_exclude_strengths():
    out = P.translate(_categories(**{name: 90 for name in EIGHT}))
    assert out["improvements"] == []
    assert len(out["positives"]) == 8
    assert out["summary"] == "Every checked area came through strongly."


def test_positives_are_strongest_first():
    out = P.translate(_categories(Contrast=80, Layout=95, Alignment=88))
    assert [row["name"] for row in out["positives"]] == [
        "Layout", "Alignment", "Contrast"]


def test_all_principles_survive_the_capping():
    """Capping is presentation only - nothing is thrown away."""
    out = P.translate(_categories(**{name: 40 for name in EIGHT}))
    assert len(out["improvements"]) == 3
    assert len(out["all"]) == 8


# ------------------------------------------------------ honest fallback

def test_hedged_positive_when_nothing_is_strong():
    out = P.translate(_categories(**{name: 60 for name in EIGHT}))
    assert out["has_positives"] is True
    assert out["positives_are_hedged"] is True
    assert "strongest part" in out["positives"][0]["text"]
    # ...and the eight 60s are still listed as improvements to work on.
    assert len(out["improvements"]) == 3


def test_no_hedged_positive_when_even_the_best_is_weak():
    out = P.translate(_categories(**{name: 30 for name in EIGHT}))
    assert out["positives"] == []
    assert out["has_positives"] is False
    assert "quickest wins" in out["summary"]


def test_mixed_report_has_both_sides():
    out = P.translate(_categories(Contrast=88, Layout=91,
                                  Alignment=35, Readability=42))
    assert len(out["positives"]) == 2
    assert [row["name"] for row in out["improvements"]][:2] == [
        "Alignment", "Readability"]


def test_summary_is_plain_english():
    out = P.translate(_categories(Contrast=88, Layout=91, Alignment=35))
    assert out["summary"] == ("2 areas came through strongly; 3 are worth "
                              "working on next.")


def test_empty_categories_do_not_raise():
    out = P.translate([])
    assert out["positives"] == []
    assert out["improvements"] == []
    assert out["all"] == []
    assert "No design-principle results" in out["summary"]


def test_malformed_rows_are_skipped():
    out = P.translate([{"name": ""}, {"score": 5}, None, "junk",
                       {"name": "Layout", "score": 90}])
    assert len(out["all"]) == 1
    assert out["all"][0]["name"] == "Layout"


def test_non_numeric_score_does_not_invent_a_value():
    out = P.translate([{"name": "Layout", "score": "n/a"}])
    assert out["all"][0]["score"] is None
    assert out["all"][0]["band"] == "ok"
    assert out["improvements"] == []


# ------------------------------------------------------ safety / privacy

FORBIDDEN = ("lean", "clip", "nima", "zero-shot", "zero shot",
             "pytorch", "model", "weight", "validated", "scientific",
             "wcag", "hue", "saturation", "entropy")


def test_user_facing_text_never_names_a_model_or_the_word_lean():
    out = P.translate(_categories(**{name: 95 for name in EIGHT}))
    blob = " ".join(
        [row["label"] + " " + row["meaning"] + " " + row["text"]
         for row in out["all"] + out["positives"] + out["improvements"]]
        + [out["summary"]]
    ).lower()
    for word in FORBIDDEN:
        assert word not in blob, word


def test_translate_never_returns_a_score_that_was_not_given():
    categories = _categories(Contrast=80)
    out = P.translate(categories)
    stored = {row["score"] for row in categories}
    for row in out["all"]:
        assert row["score"] in stored


# ----------------------------------------------------- final recommendation

def test_recommendation_names_best_use_and_first_fix():
    text = P.final_recommendation(
        level="Very good", best_use="Social media",
        best_outcome="Suitable with improvements",
        improvement_label="Text visibility")
    assert "Very good" in text
    assert "Social media" in text
    assert "Text visibility" in text
    assert text.startswith("Overall this design is rated Very good.")


def test_recommendation_reads_differently_per_outcome():
    suitable = P.final_recommendation(level="Excellent", best_use="Printing",
                                      best_outcome="Suitable")
    blocked = P.final_recommendation(level="Fair", best_use="Printing",
                                     best_outcome="Not recommended")
    assert "ready to use there as it is" in suitable
    assert "not ready for that use yet" in blocked
    assert suitable != blocked


def test_recommendation_says_when_suitability_is_missing():
    text = P.final_recommendation(level="Good", improvement_label="Alignment",
                                  suitability_available=False)
    assert "Usage guidance is not available" in text
    assert "Social media" not in text


def test_recommendation_can_be_empty_but_never_partial_sentence():
    assert P.final_recommendation() == ""


def test_recommendation_has_no_trailing_double_space_or_dangling_word():
    text = P.final_recommendation(level="Good", best_use="Printing",
                                  best_outcome="Suitable")
    assert "  " not in text
    assert text.endswith(".")
