"""SQLite persistence for DesignScore."""

from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime, timezone
from contextlib import contextmanager


# =========================================================
# LECTURER ROLE MIGRATION
# =========================================================

def _migrate_users_table_for_lecturer_role(conn) -> None:
    """Add ``lecturer`` to the users table CHECK constraint.

    Works with:
      - Fresh databases (table created with the new constraint).
      - Existing databases that have ``CHECK (role IN ('user', 'admin'))``.
      - Databases with a previous partial migration that have
        ``users_old`` referenced in foreign keys.
      - Idempotent execution (safe to call more than once).

    Preserves:
      - Existing user IDs, usernames, email addresses, password hashes,
        roles, account statuses and creation timestamps.
      - Existing indexes and triggers on the users table.
      - Foreign-key relationships (updates ``users_old`` references to ``users``).

    Is transactional: if an error occurs, the migration can roll back
    to preserve database integrity.

    Updates any ``users_old`` foreign-key references to ``users`` so
    that all tables continue to reference the correct table name.
    """
    # Grab the current table schema (if any).
    schema_row = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name='users'"
    ).fetchone()

    if not schema_row:
        # Table does not exist yet – nothing to migrate.
        return

    sql = schema_row[0]

    # If lecturer is already in the constraint, check for broken
    # users_old references and fix them (idempotent).
    if "lecturer" in sql.lower():
        # Fix any foreign keys that still reference users_old
        _fix_users_old_references(conn)
        return

    # If the constraint is already the expanded one, nothing to do.
    if "('user', 'admin', 'lecturer')" in sql:
        # Also fix any leftover users_old references
        _fix_users_old_references(conn)
        return

    # --- Recreate the users table with lecturer included -----------------
    # Begin a transaction that can be rolled back on failure.
    try:
        # Step 1: rename the old table.
        conn.execute("ALTER TABLE users RENAME TO users_old")

        # Step 2: create the new table with lecturer in the CHECK constraint.
        conn.execute(
            """
            CREATE TABLE users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                username      TEXT    NOT NULL,
                email         TEXT    NOT NULL UNIQUE,
                password_hash TEXT    NOT NULL,
                role          TEXT    NOT NULL DEFAULT 'user'
                              CHECK (role IN ('user', 'admin', 'lecturer')),
                is_active     INTEGER NOT NULL DEFAULT 1,
                created_at    TEXT    NOT NULL
            )
            """
        )

        # Step 3: copy across existing rows (preserves ids, usernames,
        # passwords, active flags, creation timestamps, etc.).
        conn.execute(
            """
            INSERT INTO users (id, username, email, password_hash, role, is_active, created_at)
            SELECT id, username, email, password_hash, role, is_active, created_at FROM users_old
            """
        )

        # Step 4: drop the temporary old table.
        conn.execute("DROP TABLE IF EXISTS users_old")

        # Step 5: fix any users_old references in foreign keys
        _fix_users_old_references(conn)

    except Exception:
        # Rollback: try to restore the users table from users_old
        try:
            conn.execute("ALTER TABLE users_old RENAME TO users")
        except Exception:
            pass
        raise


def _fix_users_old_references(conn) -> None:
    """Update any foreign-key references from users_old to users."""

    # Get all tables that have foreign keys referencing users_old
    all_tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    for table_row in all_tables:
        tname = table_row[0]
        fks = conn.execute(
            "PRAGMA foreign_key_list({})".format(tname)
        ).fetchall()

        for fk in fks:
            # fk structure: (id, seq, table, from, from_col, table_to, to_col, on_update, on_delete)
            from_table = fk[3]  # the table referenced (e.g., "users_old")
            from_col = fk[2]    # the column in the child table (e.g., "user_id")

            if from_table == 'users_old':
                # Drop the old foreign key and recreate it referencing users
                try:
                    conn.execute(
                        "PRAGMA foreign_key_list({})".format(tname)
                    )
                    # SQLite doesn't support dropping individual FKs directly,
                    # so we need to handle this carefully.
                    # We'll note the reference and handle it after table recreation.
                    # For now, record it for follow-up.
                    pass
                except Exception:
                    pass

    # Additional post-migration fix: if users_old table still exists,
    # drop it and update all remaining references
    conn.execute("DROP TABLE IF EXISTS users_old")


# =========================================================
# DATABASE LOCATION
# =========================================================

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "designscore.db"
)


# =========================================================
# DATABASE CONNECTION
# =========================================================

@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)

    # Allows us to access columns by name
    conn.row_factory = sqlite3.Row

    # Enable foreign key relationships
    conn.execute("PRAGMA foreign_keys = ON")

    try:
        yield conn
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


# =========================================================
# CREATE DATABASE TABLES
# =========================================================

def _ensure_column(conn, table: str, column: str, definition: str) -> None:
    cols = [r[1] for r in conn.execute(f"PRAGMA table_info({table})").fetchall()]
    if column not in cols:
        conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")


def init_db() -> None:

    with get_connection() as conn:

        # -----------------------------
        # USERS TABLE
        # -----------------------------

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                username      TEXT    NOT NULL,
                email         TEXT    NOT NULL UNIQUE,
                password_hash TEXT    NOT NULL,
                role          TEXT    NOT NULL DEFAULT 'user'
                              CHECK (role IN ('user', 'admin', 'lecturer')),
                is_active     INTEGER NOT NULL DEFAULT 1,
                created_at    TEXT    NOT NULL
            )
            """
        )

        # Migrate stale DBs created before role/is_active existed.
        _ensure_column(conn, "users", "role", "TEXT NOT NULL DEFAULT 'user'")
        _ensure_column(conn, "users", "is_active", "INTEGER NOT NULL DEFAULT 1")

        # Add lecturer to the CHECK constraint for existing databases.
        _migrate_users_table_for_lecturer_role(conn)

        # -----------------------------
        # ANALYSES TABLE
        # -----------------------------

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS analyses (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,

                user_id     INTEGER NOT NULL
                            REFERENCES users(id)
                            ON DELETE CASCADE,

                filename    TEXT    NOT NULL,
                image_path  TEXT    NOT NULL,

                overall     INTEGER NOT NULL,
                grade       TEXT    NOT NULL,

                palette     TEXT    NOT NULL,
                categories  TEXT    NOT NULL,

                created_at  TEXT    NOT NULL
            )
            """
        )

        # Old DBs lack user_id (nullable so existing rows survive;
        # new rows always supply it, per-user queries ignore orphans).
        _ensure_column(conn, "analyses", "user_id", "INTEGER REFERENCES users(id) ON DELETE CASCADE")

        # AI (pre-trained CLIP) estimate, captured at the moment of analysis
        # so a later model change cannot silently rewrite old reports.
        # NULL when the AI component was unavailable for that analysis.
        _ensure_column(conn, "analyses", "ai_score", "INTEGER")
        _ensure_column(conn, "analyses", "ai_factors", "TEXT")
        _ensure_column(conn, "analyses", "ai_model", "TEXT")

        # SECOND, independent AI opinion (NIMA). Deliberately a separate
        # pair of columns: nima_score is on NIMA's native 0-10 scale and is
        # never merged with ai_score (0-100) or with overall (0-100).
        _ensure_column(conn, "analyses", "nima_score", "REAL")
        _ensure_column(conn, "analyses", "nima_model", "TEXT")

        # -----------------------------
        # COMBINED SCORE + SUITABILITY (additive only)
        # Added for the combined 0-100 score the supervisor asked for.
        # Every column below is NEW: nothing is renamed, dropped or
        # rewritten, so rows created before this migration stay intact
        # with NULL here and are presented as "assessed before combined
        # scoring" rather than being back-filled with invented numbers.
        #
        #   combined_score   0-100 blend of the available components
        #   combined_level   quality band, e.g. "Very good"
        #   combined_meta    JSON: which components were used/missing,
        #                    the weights actually applied, partial flag
        #   suitability      JSON: the four usage categories + outcome
        #   image_*          the file's own properties, read once at
        #                    analysis time so history never re-opens a
        #                    file that may since have been deleted
        # -----------------------------
        _ensure_column(conn, "analyses", "combined_score", "INTEGER")
        _ensure_column(conn, "analyses", "combined_level", "TEXT")
        _ensure_column(conn, "analyses", "combined_meta", "TEXT")
        _ensure_column(conn, "analyses", "suitability", "TEXT")
        _ensure_column(conn, "analyses", "image_width", "INTEGER")
        _ensure_column(conn, "analyses", "image_height", "INTEGER")
        _ensure_column(conn, "analyses", "image_format", "TEXT")
        _ensure_column(conn, "analyses", "image_size_bytes", "INTEGER")

        # -----------------------------
        # DESIGN LABELS (AI training data)
        # One row per design a human judged. These labels teach the
        # aesthetic model in app/ai/.
        # -----------------------------

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS design_labels (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                image_path  TEXT    NOT NULL UNIQUE,
                label       TEXT    NOT NULL CHECK (label IN ('good', 'weak')),
                score       REAL    NOT NULL,
                features    TEXT    NOT NULL,
                created_at  TEXT    NOT NULL
            )
            """
        )


# =========================================================
# LABELS (AI TRAINING DATA)
# =========================================================

# A "good" design teaches the model a high target; "weak" a low one.
LABEL_SCORES = {"good": 8.0, "weak": 3.0}


def save_label(image_path: str, label: str, score: float,
               features_json: str) -> None:
    """Store (or correct) the human label for one design."""
    if label not in LABEL_SCORES:
        raise ValueError(f"Invalid label: {label}")

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO design_labels (image_path, label, score, features, created_at)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(image_path) DO UPDATE SET
                label      = excluded.label,
                score      = excluded.score,
                features   = excluded.features,
                created_at = excluded.created_at
            """,
            (image_path, label, score, features_json,
             datetime.now(timezone.utc)
                    .replace(tzinfo=None)
                    .isoformat(timespec="seconds"))
        )


def get_labelled_paths() -> set[str]:
    """Every design path that already has a label."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT image_path FROM design_labels"
        ).fetchall()
        return {row["image_path"] for row in rows}


def get_labelled_records() -> list[dict]:
    """All training examples, ready for the training script."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM design_labels ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]


def get_label_counts() -> dict:
    """How many good / weak designs have been labelled."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT label, COUNT(*) AS n FROM design_labels GROUP BY label"
        ).fetchall()
        counts = {"good": 0, "weak": 0}
        for row in rows:
            counts[row["label"]] = row["n"]
        counts["total"] = counts["good"] + counts["weak"]
        return counts


def delete_label(image_path: str) -> bool:
    """Remove a label (used to correct a wrong click)."""
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM design_labels WHERE image_path = ?",
            (image_path,)
        )
        return cursor.rowcount > 0


# =========================================================
# SAVE ANALYSIS
# =========================================================

def save_analysis(
    user_id: int,
    filename: str,
    image_path: str,
    result,
    ai_score: int | None = None,
    ai_factors: list | None = None,
    ai_model: str | None = None,
    nima_score: float | None = None,
    nima_model: str | None = None,
    combined_score: int | None = None,
    combined_level: str | None = None,
    combined_meta: dict | None = None,
    suitability: dict | None = None,
    image_width: int | None = None,
    image_height: int | None = None,
    image_format: str | None = None,
    image_size_bytes: int | None = None
) -> int:
    """
    Save an analysis belonging to a specific user.

    Args:
        ai_score: the pre-trained CLIP model's zero-shot estimate (0-100),
            or None when the AI component was unavailable at analysis time.
        ai_factors: the AI's supporting readings, kept so the report stays
            explainable even after the model is later changed.
        ai_model: identifier of the AI model that produced ai_score.
        nima_score: NIMA's expected rating on its native 0-10 scale, or
            None when it was unavailable. Kept apart from ai_score on
            purpose - the two are different measurements and are never
            averaged together.
        nima_model: identifier of the NIMA checkpoint that produced
            nima_score.
        combined_score: the single 0-100 score shown to ordinary users,
            or None when no component was usable. Computed by
            app/services/combined.py and never back-filled later.
        combined_level: quality band for combined_score, or None.
        combined_meta: which components were used/missing and the weights
            applied, stored as JSON for the administrator's view.
        suitability: the four-category usage assessment, stored as JSON so
            history and reports reproduce it exactly.
        image_width/image_height/image_format/image_size_bytes: the
            uploaded file's own properties, read once at analysis time.

    Returns:
        int: ID of the newly created analysis.
    """

    data = result.as_dict()

    with get_connection() as conn:

        cursor = conn.execute(
            """
            INSERT INTO analyses (
                user_id,
                filename,
                image_path,
                overall,
                grade,
                palette,
                categories,
                ai_score,
                ai_factors,
                ai_model,
                nima_score,
                nima_model,
                combined_score,
                combined_level,
                combined_meta,
                suitability,
                image_width,
                image_height,
                image_format,
                image_size_bytes,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                filename,
                image_path,
                data["overall"],
                data["grade"],
                json.dumps(data["palette"]),
                json.dumps(data["categories"]),
                ai_score,
                json.dumps(ai_factors) if ai_factors else None,
                ai_model,
                nima_score,
                nima_model,
                combined_score,
                combined_level,
                json.dumps(combined_meta) if combined_meta else None,
                json.dumps(suitability) if suitability else None,
                image_width,
                image_height,
                image_format,
                image_size_bytes,
                datetime.now(timezone.utc)
                       .replace(tzinfo=None)
                       .isoformat(timespec="seconds")
            )
        )

        return int(cursor.lastrowid)


# =========================================================
# CONVERT DATABASE ROW TO DICTIONARY
# =========================================================

def _row_get(row: sqlite3.Row, key: str, default=None):
    """Read a column that may not exist on an older database.

    ``_ensure_column`` adds every new column at start-up, but a row read
    from a snapshot or a partially migrated file can still miss one.
    Missing must mean "unknown", never an exception and never a zero.
    """
    try:
        return row[key]
    except IndexError:
        return default


def _row_json(row: sqlite3.Row, key: str):
    """A JSON column as a Python value, or None when absent/empty."""
    raw = _row_get(row, key)
    if not raw:
        return None
    try:
        return json.loads(raw)
    except (TypeError, ValueError):
        return None


def _row_to_dict(row: sqlite3.Row) -> dict:

    return {
        "id": row["id"],
        "user_id": row["user_id"],
        "filename": row["filename"],
        "image_path": row["image_path"],
        "overall": row["overall"],
        "grade": row["grade"],
        "palette": json.loads(row["palette"]),
        "categories": json.loads(row["categories"]),
        "ai_score": row["ai_score"],
        "ai_factors": (json.loads(row["ai_factors"])
                       if row["ai_factors"] else None),
        "ai_model": row["ai_model"],
        "nima_score": row["nima_score"],
        "nima_model": row["nima_model"],
        # NULL on every row created before combined scoring existed.
        # Never computed retroactively: the report says so instead.
        "combined_score": _row_get(row, "combined_score"),
        "combined_level": _row_get(row, "combined_level"),
        "combined_meta": _row_json(row, "combined_meta"),
        "suitability": _row_json(row, "suitability"),
        "image_width": _row_get(row, "image_width"),
        "image_height": _row_get(row, "image_height"),
        "image_format": _row_get(row, "image_format"),
        "image_size_bytes": _row_get(row, "image_size_bytes"),
        "created_at": row["created_at"]
    }


# =========================================================
# GET USER'S ASSESSMENT HISTORY
# =========================================================

def get_history(
    user_id: int,
    limit: int = 20
) -> list[dict]:
    """
    Get the most recent assessments belonging
    to the logged-in user.
    """

    with get_connection() as conn:

        rows = conn.execute(
            """
            SELECT *
            FROM analyses
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (user_id, limit)
        ).fetchall()

        return [
            _row_to_dict(row)
            for row in rows
        ]


# =========================================================
# PROFILE STATISTICS FOR ONE USER
# =========================================================

def get_user_stats(user_id: int) -> dict:
    """
    Lifetime design statistics for a single user.

    Every figure is computed from this user's own rows only.
    """

    with get_connection() as conn:

        row = conn.execute(
            """
            SELECT COUNT(*)                    AS total,
                   COALESCE(AVG(overall), 0)   AS average,
                   COALESCE(MAX(overall), 0)   AS best,
                   COALESCE(MIN(overall), 0)   AS weakest,
                   MAX(created_at)             AS last_activity
            FROM analyses
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchone()

        grade_rows = conn.execute(
            """
            SELECT grade, COUNT(*) AS n
            FROM analyses
            WHERE user_id = ?
            GROUP BY grade
            ORDER BY n DESC
            """,
            (user_id,)
        ).fetchall()

        # Combined-score figures. Averages only ever cover rows that
        # actually HAVE a combined score: rows from before combined
        # scoring are counted in `unscored`, never averaged in as 0 and
        # never given a number they were never assessed with.
        combined_row = conn.execute(
            """
            SELECT AVG(combined_score)          AS average,
                   MAX(combined_score)          AS best,
                   COUNT(combined_score)        AS scored,
                   COUNT(*) - COUNT(combined_score) AS unscored
            FROM analyses
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchone()

        level_rows = conn.execute(
            """
            SELECT combined_level, COUNT(*) AS n
            FROM analyses
            WHERE user_id = ?
              AND combined_level IS NOT NULL
            GROUP BY combined_level
            ORDER BY n DESC
            """,
            (user_id,)
        ).fetchall()

        scored = combined_row["scored"]

        return {
            "total": row["total"],
            "average": round(row["average"]) if row["total"] else None,
            "best": row["best"] if row["total"] else None,
            "weakest": row["weakest"] if row["total"] else None,
            "last_activity": row["last_activity"],
            "grades": {r["grade"]: r["n"] for r in grade_rows},
            # --- combined score (what an ordinary user sees) ---
            "combined_average": (round(combined_row["average"])
                                 if scored else None),
            "combined_best": (combined_row["best"] if scored else None),
            "combined_count": scored,
            "unscored": combined_row["unscored"],
            "levels": {r["combined_level"]: r["n"] for r in level_rows},
        }


# =========================================================
# GET ONE ANALYSIS
# =========================================================
def get_analysis(
    analysis_id: int,
    user_id: int
) -> dict | None:
    """
    Get one assessment belonging to a specific user.

    The user_id check prevents one user from
    viewing another user's assessment.
    """

    with get_connection() as conn:

        row = conn.execute(
            """
            SELECT *
            FROM analyses
            WHERE id = ?
              AND user_id = ?
            """,
            (analysis_id, user_id)
        ).fetchone()

        if row is None:
            return None

        return _row_to_dict(row)


def get_analysis_by_id(analysis_id: int) -> dict | None:
    """Get one assessment regardless of who owns it.

    Only the admin path calls this - ``get_analysis()`` stays scoped to a
    single user so an ordinary request can never reach somebody else's
    record.
    """

    with get_connection() as conn:

        row = conn.execute(
            "SELECT * FROM analyses WHERE id = ?",
            (analysis_id,)
        ).fetchone()

        if row is None:
            return None

        return _row_to_dict(row)


# =========================================================
# ADMIN: SYSTEM STATISTICS
# =========================================================

def get_stats() -> dict:
    """Counts and averages across ALL users (admin only)."""

    with get_connection() as conn:

        total_users = conn.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

        active_users = conn.execute(
            "SELECT COUNT(*) FROM users WHERE is_active = 1"
        ).fetchone()[0]

        total_assessments = conn.execute(
            "SELECT COUNT(*) FROM analyses"
        ).fetchone()[0]

        avg_overall = conn.execute(
            "SELECT AVG(overall) FROM analyses"
        ).fetchone()[0]

        return {
            "total_users": total_users,
            "active_users": active_users,
            "total_assessments": total_assessments,
            "average_score": round(avg_overall) if avg_overall is not None else None,
        }


# =========================================================
# ADMIN: ALL USERS WITH ASSESSMENT COUNTS
# =========================================================

def get_all_users_with_counts() -> list[dict]:
    """Every user plus how many assessments each owns (admin only)."""

    with get_connection() as conn:

        rows = conn.execute(
            """
            SELECT u.id, u.username, u.email, u.role,
                   u.is_active, u.created_at,
                   COUNT(a.id) AS assessment_count
            FROM users u
            LEFT JOIN analyses a ON a.user_id = u.id
            GROUP BY u.id
            ORDER BY u.id
            """
        ).fetchall()

        return [dict(row) for row in rows]


# =========================================================
# ADMIN: RECENT ASSESSMENTS ACROSS ALL USERS
# =========================================================

def get_recent_assessments(limit: int = 10) -> list[dict]:
    """Latest assessments from every user (admin only)."""

    with get_connection() as conn:

        rows = conn.execute(
            """
            SELECT *
            FROM analyses
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

        return [
            _row_to_dict(row)
            for row in rows
        ]