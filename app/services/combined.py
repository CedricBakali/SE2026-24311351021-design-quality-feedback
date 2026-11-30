"""Combined design-quality score (0-100).

Three independent measurements exist in DesignScore:

================  =========  =========================================
Component         Native     Source
================  =========  =========================================
``cv``            0-100      deterministic rule-based analysis (8 principles)
``clip``          0-100      CLIP zero-shot aesthetic estimate
``nima``          0-10       NIMA predicted mean rating
================  =========  =========================================

This module folds them into ONE number on a 0-100 scale plus one quality
level, which is what an ordinary user is shown. The component numbers are
still stored and still shown to administrators - nothing here deletes or
replaces them.

Rules this module guarantees
----------------------------
* NIMA's 0-10 output is converted by multiplying by 10. It is the only
  scale conversion in the project and it happens here, once.
* When a component is unavailable its weight is redistributed across the
  components that ARE available (renormalisation). A missing component is
  never treated as 0 and never silently averaged in as a zero.
* If no component is available at all the result is ``None`` - there is
  no combined score rather than a made-up one.
* ``partial`` is True whenever fewer than three components contributed.
* The weights come from ``config.combined_weights()`` - one configurable
  location, provisional pending supervisor review.

This module performs arithmetic only. It makes no scientific-validation
claim and adds no wording of its own.
"""
from __future__ import annotations

from config import combined_weights

#: Component keys in a fixed display order.
COMPONENTS = ("cv", "clip", "nima")

#: Human labels for each component (technical view only).
COMPONENT_LABELS = {
    "cv": "Design-principle analysis",
    "clip": "AI aesthetic estimate",
    "nima": "AI second opinion",
}

#: The native scale each component is measured on, for the technical view.
COMPONENT_SCALES = {
    "cv": "0-100",
    "clip": "0-100",
    "nima": "0-10",
}

#: Quality bands, highest first: (minimum score, label).
#: Fixed thresholds, so the same number always maps to the same words.
QUALITY_BANDS = (
    (85, "Excellent"),
    (70, "Very good"),
    (55, "Good"),
    (45, "Fair"),
)
QUALITY_BOTTOM = "Needs improvement"


def nima_to_100(value) -> float | None:
    """Convert NIMA's native 0-10 rating to the 0-100 combined scale.

    ``value * 10``, clamped into range. Returns ``None`` for anything
    that is not a usable number, so an unavailable NIMA result stays
    unavailable instead of becoming 0.
    """
    if value is None or isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if number != number:  # NaN
        return None
    return max(0.0, min(100.0, number * 10.0))


def _component_100(key: str, value) -> float | None:
    """A component's value on the shared 0-100 scale, or None."""
    if value is None or isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if number != number:  # NaN
        return None
    if key == "nima":
        return nima_to_100(number)
    return max(0.0, min(100.0, number))


def _native(value) -> float | None:
    """The component's own-scale value as a float, or None."""
    if value is None or isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return None if number != number else number


def quality_level(score) -> str:
    """Map a 0-100 combined score onto a fixed quality level."""
    if score is None:
        return ""
    try:
        value = float(score)
    except (TypeError, ValueError):
        return ""
    for threshold, label in QUALITY_BANDS:
        if value >= threshold:
            return label
    return QUALITY_BOTTOM


def combine(cv_score=None, clip_score=None, nima_score=None,
            weights: dict | None = None) -> dict | None:
    """Blend the available components into one 0-100 score.

    Args:
        cv_score:    rule-based design score, 0-100 (or None).
        clip_score:  CLIP aesthetic score, 0-100 (or None).
        nima_score:  NIMA rating, 0-10 (or None).
        weights:     optional override of ``config.combined_weights()``.

    Returns:
        ``None`` when no component is usable, otherwise a dict::

            {
              "score":      int   0-100 rounded,
              "raw_score":  float unrounded blend,
              "level":      str   quality level,
              "partial":    bool  True if fewer than 3 components used,
              "used":       [..]  component keys that contributed,
              "missing":    [..]  component keys that were unavailable,
              "weights":    {..}  normalised weights actually applied,
              "native":     {..}  each component on its own scale,
              "converted":  {..}  each used component on 0-100,
            }
    """
    supplied = {
        "cv": cv_score,
        "clip": clip_score,
        "nima": nima_score,
    }

    converted = {key: _component_100(key, value)
                 for key, value in supplied.items()}
    available = {key: value for key, value in converted.items()
                 if value is not None}

    # Nothing usable -> no combined score. Never invent one.
    if not available:
        return None

    base = dict(weights) if weights is not None else combined_weights()
    wanted = {key: max(0.0, float(base.get(key, 0.0)))
              for key in available}
    total = sum(wanted.values())

    if total <= 0:
        # Every configured weight for the available components is zero:
        # an equal split is the honest fallback (still not a zero score).
        wanted = {key: 1.0 for key in available}
        total = float(len(available))

    # Renormalise across the components that actually exist, so the
    # remaining weights still sum to 1.0 and no gap is left behind.
    applied = {key: wanted[key] / total for key in wanted}

    raw = sum(applied[key] * available[key] for key in applied)
    score = int(round(raw))

    # "used" means actually contributed: available AND given a non-zero
    # weight. A component switched off by its weight is reported as
    # missing from the blend rather than silently counted as present.
    used = [key for key in COMPONENTS
            if key in available and applied.get(key, 0.0) > 0.0]
    missing = [key for key in COMPONENTS if key not in used]

    return {
        "score": score,
        "raw_score": round(raw, 4),
        "level": quality_level(score),
        "partial": len(used) < len(COMPONENTS),
        "used": used,
        "missing": missing,
        "weights": {key: round(value, 6) for key, value in applied.items()},
        "native": {key: _native(value)
                   for key, value in supplied.items()},
        "converted": {key: round(available[key], 4)
                      for key in used},
    }
