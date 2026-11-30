"""Central Flask configuration for DesignScore.

Use:  app.config.from_object("config.Config")
"""
from __future__ import annotations

import os
import secrets

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

#: Where a generated session key is kept when DESIGNSCORE_SECRET is unset.
#: Gitignored (see .gitignore) - a session-signing key must never be
#: committed, published or shipped in a repository.
SECRET_KEY_FILE = os.path.join(BASE_DIR, ".designscore_secret")


def resolve_secret_key() -> str:
    """The Flask session-signing key, resolved safely.

    Priority:

    1. ``DESIGNSCORE_SECRET`` in the environment. It always wins, so a
       redeploy with the same variable keeps everyone logged in.
    2. The random key persisted in ``.designscore_secret``, generated once
       on the first run and reused after that - sessions therefore survive
       a restart without the key being a known constant.
    3. Otherwise generate one and persist it. If the checkout is read-only
       the key still exists for this process, it simply is not saved.

    The previous hard-coded fallback has been removed. A published default
    is a real weakness: anyone who knows it can forge a signed session
    cookie and impersonate any user, including an administrator.
    """
    env = os.environ.get("DESIGNSCORE_SECRET", "").strip()
    if env:
        return env

    try:
        with open(SECRET_KEY_FILE, encoding="utf-8") as fh:
            stored = fh.read().strip()
        if stored:
            return stored
    except OSError:
        pass

    key = secrets.token_hex(32)
    try:
        # O_EXCL: if another process created it a moment ago, fail here and
        # read theirs instead, so two workers never disagree on the key.
        fd = os.open(SECRET_KEY_FILE,
                     os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(key)
    except FileExistsError:
        try:
            with open(SECRET_KEY_FILE, encoding="utf-8") as fh:
                key = fh.read().strip() or key
        except OSError:
            pass
    except OSError:
        pass  # unwritable location: usable for this process, not persisted
    return key


# ---------------------------------------------------------------------------
# Combined quality score (0-100)
# ---------------------------------------------------------------------------
# Provisional weighting for the single combined score. These three numbers
# are the ONE place the blend is defined: app/services/combined.py reads
# them through combined_weights() and nothing else hard-codes a weight.
#
# They are provisional pending the supervisor's review and are deliberately
# overridable by environment variable so a re-weighting needs no code edit:
#
#   DESIGNSCORE_W_CV / DESIGNSCORE_W_CLIP / DESIGNSCORE_W_NIMA
#
# The three values are normalised to sum to 1.0 at read time, so they do
# not have to add up exactly - a single component can also be set to 0 to
# drop it from the blend.
COMBINED_WEIGHTS = {
    "cv": float(os.environ.get("DESIGNSCORE_W_CV", "0.50")),
    "clip": float(os.environ.get("DESIGNSCORE_W_CLIP", "0.25")),
    "nima": float(os.environ.get("DESIGNSCORE_W_NIMA", "0.25")),
}


def combined_weights() -> dict:
    """The combined-score weights, normalised to sum to 1.0.

    Negative weights are clamped to 0 (a weight can exclude a component,
    it can never subtract from the score). If every weight is 0 or
    negative the caller falls back to an equal split across whichever
    components are actually available.
    """
    out = {key: max(0.0, float(value))
           for key, value in COMBINED_WEIGHTS.items()}
    total = sum(out.values())
    if total <= 0:
        return out
    return {key: value / total for key, value in out.items()}


def debug_enabled() -> bool:
    """True only when FLASK_DEBUG explicitly asks for the Werkzeug debugger.

    Off by default: while the debugger is active it exposes a console that
    can execute code on this machine. Set ``FLASK_DEBUG=1`` for development.
    """
    return os.environ.get("FLASK_DEBUG", "").strip().lower() in {
        "1", "true", "yes", "on",
    }


class Config:
    SECRET_KEY = resolve_secret_key()
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 MB
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "bmp", "gif"}
    DATABASE_PATH = os.path.join(BASE_DIR, "app", "models", "designscore.db")
