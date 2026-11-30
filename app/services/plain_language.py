"""Plain-English translation of the eight design principles.

The eight principles are still calculated exactly as before in
``app/services/analysis.py`` and their technical scores still go to the
database and to the administrator's technical view. This module exists so
an ordinary user can read the result without a design education:

* each principle gets a short **plain label** ("Text visibility" rather
  than "Readability") and one sentence explaining what it means;
* each score band gets a sentence a person can act on - written for
  **strong** areas as well as weak ones, because a report that only lists
  problems is not a review;
* improvements are ordered weakest-first and capped at **three**, so the
  reader is given a short list rather than eight chores;
* a single **final recommendation** combines where the design fits best
  with the one thing to fix first.

What never appears here: model names, CV/CLIP/NIMA numbers, the word
"lean", or any claim of scientific validation. Every sentence traces back
to a stored category score, and nothing invents a score.
"""
from __future__ import annotations

STRENGTH_THRESHOLD = 75   # matches app.services.feedback.STRENGTH_THRESHOLD
MAX_IMPROVEMENTS = 3
MIN_HEDGED_POSITIVE = 55  # below this we do not call anything a strength

#: The eight principles, keyed by the exact ``CategoryResult.name`` the
#: analyzer produces.
#:
#: * ``label``    - the plain-English name shown to users. Deliberately
#:                  free of the words a first-time user would have to look
#:                  up: no "typography", "contrast", "alignment",
#:                  "hierarchy" or "colour harmony" on its own.
#: * ``meaning``  - one sentence of context.
#: * ``good``/``ok``/``weak`` - the three band sentences, written for the
#:                  detailed assessment view.
#: * ``action``   - ONE imperative sentence: the single thing to do about
#:                  this principle. Used for the "one main improvement" on
#:                  the simplified result page.
#: * ``strong_bit`` / ``weak_bit`` - a short clause (never a full sentence)
#:                  describing this principle at its best and at its worst.
#:                  These are stitched into the short appearance comment so
#:                  that comment reflects the real analysis instead of
#:                  being the same line for every upload.
#:
#: Nothing here changes a score: these are words attached to numbers that
#: already exist.
PRINCIPLES: dict[str, dict] = {
    "Contrast": {
        "label": "How easy things are to see",
        "meaning": "How clearly the text and key shapes stand out from "
                   "what is behind them.",
        "good": "The words and key shapes are easy to see against the "
                "background, so the design reads at a glance.",
        "ok": "Most things are easy to see, though a few could stand out "
              "more from their background.",
        "weak": "Some words are difficult to see against the background. "
                "Making the text darker or lighter would fix that "
                "quickly.",
        "action": "Make the words easier to see against the background.",
        "strong_bit": "the words are easy to see against the background",
        "weak_bit": "some words are difficult to see",
    },
    "Color Harmony": {
        "label": "How the colours work together",
        "meaning": "How well the colours in the design work together.",
        "good": "The colours work well together and give the design a "
                "consistent, deliberate feel.",
        "ok": "Most of the colours go together, with one or two pulling "
              "against the rest.",
        "weak": "Some colours do not work well together. Using a few "
                "related colours would make the design look far more "
                "intentional.",
        "action": "Use fewer colours that go well together.",
        "strong_bit": "the colours go well together",
        "weak_bit": "some colours do not work well together",
    },
    "White Space": {
        "label": "Room around the content",
        "meaning": "How much empty space is left around and between the "
                   "elements.",
        "good": "There is comfortable empty space around the content, so "
                "nothing feels crowded.",
        "ok": "There is enough room in most places, though a few areas "
              "feel slightly tight.",
        "weak": "The design could use its space better. Giving the main "
                "elements more room to breathe would make it calmer and "
                "easier to follow.",
        "action": "Give the main elements more room so nothing feels "
                  "crowded.",
        "strong_bit": "nothing feels crowded",
        "weak_bit": "the design could use its space better",
    },
    "Alignment": {
        "label": "How neatly things line up",
        "meaning": "Whether edges, columns and baselines line up with "
                   "each other.",
        "good": "Everything lines up neatly, which makes the design feel "
                "tidy and deliberate.",
        "ok": "Most things line up, though a few sit slightly off the "
              "others.",
        "weak": "Some elements could be arranged more neatly. Lining "
                "their edges up would make the design look far more "
                "professional.",
        "action": "Line the edges up so everything sits neatly.",
        "strong_bit": "everything lines up neatly",
        "weak_bit": "some elements could be arranged more neatly",
    },
    "Typography": {
        "label": "Font and text choices",
        "meaning": "Whether the fonts suit the message and are used "
                   "consistently.",
        "good": "The fonts suit the message and are used consistently "
                "throughout the design.",
        "ok": "The fonts mostly work, though they could be more "
              "consistent in size.",
        "weak": "Some text is difficult to read because of the font "
                "choices. One clear font in a few consistent sizes would "
                "look much more polished.",
        "action": "Use one clear font in a few consistent sizes.",
        "strong_bit": "the fonts suit the message",
        "weak_bit": "some text is difficult to read",
    },
    "Readability": {
        "label": "Text visibility",
        "meaning": "Whether the words can actually be read comfortably "
                   "at the size they are set.",
        "good": "The text is comfortable to read, with sizes and spacing "
                "that suit the medium.",
        "ok": "The text is readable, but a little more size or spacing "
              "would help.",
        "weak": "Parts of the text are hard to read. Larger type, more "
                "line spacing and shorter lines would fix this quickly.",
        "action": "Make the smaller text clearer so people can read it "
                  "easily.",
        "strong_bit": "the text is easy to read",
        "weak_bit": "some of the text is hard to read",
    },
    "Layout": {
        "label": "Overall layout",
        "meaning": "How the whole page is organised and balanced.",
        "good": "The layout is balanced and the content sits in a logical, "
                "easy-to-follow arrangement.",
        "ok": "The layout works, though a couple of elements compete for "
              "attention.",
        "weak": "The page does not feel balanced. Grouping related items "
                "and giving one area clear priority would steady it.",
        "action": "Group related items together and give the main message "
                  "clear priority.",
        "strong_bit": "everything is arranged in a sensible order",
        "weak_bit": "the page does not feel balanced",
    },
    "Visual Hierarchy": {
        "label": "What stands out first",
        "meaning": "Whether the eye is guided to the most important "
                   "element first.",
        "good": "The design leads the eye to the most important element "
                "first, then on through the rest.",
        "ok": "There is a sense of order, though the main message does "
              "not stand out clearly enough.",
        "weak": "The most important information needs to stand out more. "
                "Making it clearly the largest or boldest thing gives the "
                "design an obvious focal point.",
        "action": "Make the most important message the biggest and "
                  "boldest thing on the page.",
        "strong_bit": "the main message is easy to find",
        "weak_bit": "the most important information needs to stand out "
                    "more",
    },
}

#: Used for any category the table above does not know about, so a new
#: principle added later still reads as English instead of disappearing.
_FALLBACK = {
    "label": "Design principle",
    "meaning": "One of the eight design principles this assessment checks.",
    "good": "This area is one of the stronger parts of the design.",
    "ok": "This area is acceptable and could be tightened a little.",
    "weak": "This area needs attention before the design is finished.",
    "action": "Give this area a little more attention.",
    "strong_bit": "this area is one of the stronger parts",
    "weak_bit": "this area needs some attention",
}


def plain_label(name: str) -> str:
    """The plain-English name of a principle."""
    return PRINCIPLES.get(name, _FALLBACK)["label"]


def plain_meaning(name: str) -> str:
    """One sentence explaining what the principle measures."""
    return PRINCIPLES.get(name, _FALLBACK)["meaning"]


def sentence_for(name: str, score: int | float | None) -> str:
    """The band sentence for a principle: strong, middle or weak."""
    entry = PRINCIPLES.get(name, _FALLBACK)
    if score is None:
        return entry["ok"]
    if score >= STRENGTH_THRESHOLD:
        return entry["good"]
    if score >= MIN_HEDGED_POSITIVE:
        return entry["ok"]
    return entry["weak"]


def _band(score) -> str:
    if score is None:
        return "ok"
    if score >= STRENGTH_THRESHOLD:
        return "good"
    if score >= MIN_HEDGED_POSITIVE:
        return "ok"
    return "weak"


def translate(categories: list[dict]) -> dict:
    """Turn stored category results into user-facing plain English.

    Args:
        categories: list of ``{"name": str, "score": int, ...}``.

    Returns::

        {
          "positives":    [ {"name","label","meaning","text"}, ... ]
                          strongest first, score >= 75 (may be empty),
          "improvements": [ {"name","label","meaning","text","priority"}
                            ... ] weakest first, capped at 3,
          "all":          [ every principle, plain-labelled ],
          "has_positives": bool,
          "summary":      str,
        }

    Only presentation: no score is created, changed or discarded - the
    full set stays available in ``all`` and in the database.
    """
    rows = []
    for category in categories or []:
        if not isinstance(category, dict):
            continue
        name = str(category.get("name") or "")
        if not name:
            continue
        score = category.get("score")
        try:
            numeric = None if score is None else float(score)
        except (TypeError, ValueError):
            numeric = None
        entry = PRINCIPLES.get(name, _FALLBACK)
        rows.append({
            "name": name,
            "label": entry["label"],
            "meaning": entry["meaning"],
            "score": numeric,
            "band": _band(numeric),
            "text": sentence_for(name, numeric),
            # Presentation-only extras: one thing to do about this
            # principle, and a short clause for the appearance comment.
            "action": entry["action"],
            "strong_bit": entry["strong_bit"],
            "weak_bit": entry["weak_bit"],
        })

    scored = [row for row in rows if row["score"] is not None]
    positives = sorted(
        (row for row in scored if row["score"] >= STRENGTH_THRESHOLD),
        key=lambda row: -row["score"],
    )

    # If nothing reached the strength threshold, the strongest area that is
    # at least respectable is still worth naming - honestly hedged, never
    # dressed up as a strength it is not.
    hedged = False
    if not positives:
        best = max(scored, key=lambda row: row["score"], default=None)
        if best is not None and best["score"] >= MIN_HEDGED_POSITIVE:
            positives = [dict(best, text=(
                best["label"] + " is the strongest part of this design, "
                "even though it has room to improve."
            ))]
            hedged = True

    improvements = sorted(
        (row for row in scored if row["score"] < STRENGTH_THRESHOLD),
        key=lambda row: row["score"],
    )[:MAX_IMPROVEMENTS]
    improvements = [dict(row, priority=index)
                    for index, row in enumerate(improvements, start=1)]

    if not rows:
        summary = "No design-principle results were stored for this " \
                  "assessment."
    elif improvements and positives:
        summary = (f"{len(positives)} area"
                   f"{'s' if len(positives) != 1 else ''} came through "
                   f"strongly; {len(improvements)} "
                   f"{'is' if len(improvements) == 1 else 'are'} worth "
                   f"working on next.")
    elif improvements:
        summary = ("Nothing reached the strong range this time - the "
                   "suggestions below are the quickest wins.")
    else:
        summary = "Every checked area came through strongly."

    return {
        "positives": positives,
        "improvements": improvements,
        "all": rows,
        "has_positives": bool(positives),
        "positives_are_hedged": hedged,
        "summary": summary,
    }


def final_recommendation(*, level: str = "", best_use: str = "",
                         best_outcome: str = "",
                         improvement_label: str = "",
                         suitability_available: bool = True) -> str:
    """One closing sentence: where it fits best, and what to do first.

    Built only from values already computed elsewhere - the quality level,
    the suitability outcome and the top improvement. Never mentions a
    component score or a model.
    """
    readiness = {
        "Suitable": "It is ready to use there as it is.",
        "Suitable with improvements":
            "It is close - one round of polish and it will be ready.",
        "Needs technical checking":
            "Before you use it there, check the file at full size first.",
        "Not recommended":
            "It is not ready for that use yet.",
    }

    sentences: list[str] = []
    if level:
        sentences.append(f"Overall this design is rated {level}.")
    if suitability_available and best_use and best_outcome:
        sentences.append(f"{best_use} is where it fits best. "
                         + readiness.get(best_outcome, ""))
    elif not suitability_available:
        sentences.append("Usage guidance is not available for this "
                         "assessment.")
    if improvement_label:
        sentences.append(
            f"Start with {improvement_label} - that will make the "
            f"biggest difference."
        )
    if not sentences:
        return ""
    return " ".join(sentences)


# --------------------------------------------------------------------- #
# The two short lines on the simplified result page.
# --------------------------------------------------------------------- #

#: How the quality level reads when it is folded into one plain sentence.
#: Kept deliberately short: this is a glanceable comment, not a paragraph.
_LEVEL_LOOK = {
    "Excellent": "looks polished and professional",
    "Very good": "looks attractive and well arranged",
    "Good": "looks clear and easy to follow",
    "Fair": "looks reasonable",
    "Needs improvement": "needs some work before it is ready",
}


def _bit(row, key: str):
    """The short clause for a principle, from the row or from the table.

    ``translate`` rows carry it already; a bare ``{"name": ...}`` (or a
    principle this table does not know) falls back to the table, and
    finally to nothing rather than to an invented sentence.
    """
    if not isinstance(row, dict):
        return None
    value = row.get(key)
    if value:
        return str(value)
    name = row.get("name")
    entry = PRINCIPLES.get(name) if name else None
    if entry is None:
        return _FALLBACK.get(key)
    return entry.get(key)


def appearance_comment(*, level: str = "", positives: list | None = None,
                       improvements: list | None = None) -> str:
    """One short sentence describing how the design looks.

    Built from three things that are already computed for this specific
    assessment - the quality level, the strongest principle and the
    weakest one - so two different designs never get the same line.

    Rules:

    * a strength is mentioned when there is one, because a first-time
      reader needs to hear what works as well as what does not;
    * otherwise the weakest area is named, in the everyday wording of
      ``weak_bit``;
    * never a component score, a model name, or a claim of validation.
    """
    positives = list(positives or [])
    improvements = list(improvements or [])

    look = _LEVEL_LOOK.get(level or "")
    strong = _bit(positives[0], "strong_bit") if positives else None
    weak = _bit(improvements[0], "weak_bit") if improvements else None

    if look and strong:
        return f"Your design {look}, and {strong}."
    if look and weak:
        return f"Your design {look}, but {weak}."
    if look:
        return f"Your design {look}."
    if strong:
        return f"The strongest part of your design is that {strong}."
    if weak:
        return f"There is still room to improve: {weak}."
    return ("Your design has been assessed; open the detailed assessment "
            "below to see what was checked.")


def main_suggestion(improvements: list | None = None) -> str:
    """The single most important improvement, as one imperative sentence.

    The improvements list is already ordered weakest-first, so the first
    entry IS the most important one. Falls back to the full sentence for
    a principle the table does not know about.
    """
    for row in improvements or []:
        if not isinstance(row, dict):
            continue
        action = row.get("action")
        if action:
            return str(action)
        text = row.get("text")
        if text:
            return str(text)
    return ""
