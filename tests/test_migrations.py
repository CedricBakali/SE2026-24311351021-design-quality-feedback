"""Additive schema migration: new columns appear, nothing is lost.

The combined score, quality level, suitability and image properties are
added with ``ALTER TABLE ... ADD COLUMN``. These tests pin down that:

* a database created before the change still opens and gains the columns;
* the rows already in it keep every value they had;
* no column and no row is dropped, renamed or rewritten;
* rows with no combined score stay NULL and are reported as unscored,
  never back-filled with a number they were never assessed with.
"""
from __future__ import annotations

import json
import os
import sqlite3

import pytest

from app.models import database

#: The analyses table exactly as it shipped before combined scoring.
LEGACY_ANALYSES = """
CREATE TABLE analyses (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER,
    filename    TEXT    NOT NULL,
    image_path  TEXT    NOT NULL,
    overall     INTEGER NOT NULL,
    grade       TEXT    NOT NULL,
    palette     TEXT    NOT NULL,
    categories  TEXT    NOT NULL,
    created_at  TEXT    NOT NULL
)
"""

LEGACY_USER = """
CREATE TABLE users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT    NOT NULL,
    email         TEXT    NOT NULL UNIQUE,
    password_hash TEXT    NOT NULL,
    role          TEXT    NOT NULL DEFAULT 'user',
    is_active     INTEGER NOT NULL DEFAULT 1,
    created_at    TEXT    NOT NULL
)
"""

#: The original analyses columns, in order, before combined scoring.
LEGACY_COLUMNS = ["id", "user_id", "filename", "image_path", "overall",
                  "grade", "palette", "categories", "created_at"]

#: Added by earlier (already shipped) migrations.
AI_COLUMNS = ["ai_score", "ai_factors", "ai_model", "nima_score",
              "nima_model"]

NEW_COLUMNS = [
    "combined_score", "combined_level", "combined_meta", "suitability",
    "image_width", "image_height", "image_format", "image_size_bytes",
]


@pytest.fixture()
def legacy_db(tmp_path, monkeypatch):
    """A database in the pre-combined-scoring shape, with one old row."""
    path = str(tmp_path / "legacy.db")
    conn = sqlite3.connect(path)
    conn.execute(LEGACY_USER)
    conn.execute(LEGACY_ANALYSES)
    conn.execute(
        "INSERT INTO users (username, email, password_hash, role,"
        " is_active, created_at) VALUES ('old', 'old@x.com', 'h', 'user',"
        " 1, '2026-01-01T00:00:00')"
    )
    conn.execute(
        "INSERT INTO analyses (user_id, filename, image_path, overall,"
        " grade, palette, categories, created_at) VALUES"
        " (1, 'poster.png', 'static/uploads/poster.png', 77, 'B - Good',"
        " '[1,2,3]', '[{\"name\": \"Contrast\", \"score\": 80}]',"
        " '2026-01-01T00:00:00')"
    )
    conn.commit()
    conn.close()

    monkeypatch.setattr(database, "DB_PATH", path)
    return path


def _columns(path, table="analyses"):
    conn = sqlite3.connect(path)
    try:
        return [row[1] for row in
                conn.execute(f"PRAGMA table_info({table})").fetchall()]
    finally:
        conn.close()


def _rows(path, sql, params=()):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        return conn.execute(sql, params).fetchall()
    finally:
        conn.close()


# ------------------------------------------------------------- migration

def test_migration_adds_every_new_column(legacy_db):
    before = set(_columns(legacy_db))
    database.init_db()
    after = set(_columns(legacy_db))
    assert set(NEW_COLUMNS) <= after
    assert after >= before


def test_migration_removes_nothing(legacy_db):
    before = _columns(legacy_db)
    database.init_db()
    after = _columns(legacy_db)
    # Strict prefix: no column dropped and none renamed...
    assert after[:len(before)] == before
    # ...and the only additions are the documented ones.
    assert set(after) == set(before) | set(AI_COLUMNS) | set(NEW_COLUMNS)


def test_existing_rows_survive_untouched(legacy_db):
    database.init_db()
    rows = _rows(legacy_db, "SELECT * FROM analyses WHERE id = 1")
    assert len(rows) == 1
    row = rows[0]
    assert row["overall"] == 77
    assert row["grade"] == "B - Good"
    assert row["filename"] == "poster.png"
    assert json.loads(row["categories"])[0]["name"] == "Contrast"


def test_old_rows_have_null_combined_values_not_zeros(legacy_db):
    database.init_db()
    row = _rows(legacy_db, "SELECT * FROM analyses WHERE id = 1")[0]
    for column in NEW_COLUMNS:
        assert row[column] is None, column


def test_migration_is_idempotent(legacy_db):
    database.init_db()
    first = _columns(legacy_db)
    database.init_db()
    database.init_db()
    assert _columns(legacy_db) == first


def test_init_db_on_a_fresh_file_creates_the_new_columns(tmp_path,
                                                          monkeypatch):
    path = str(tmp_path / "fresh.db")
    monkeypatch.setattr(database, "DB_PATH", path)
    database.init_db()
    assert set(NEW_COLUMNS) <= set(_columns(path))


# ---------------------------------------------------------- save_analysis

class _FakeResult:
    """Minimal stand-in for the analyzer's result object."""

    def as_dict(self):
        return {
            "overall": 81,
            "grade": "B - Good",
            "palette": [10, 20, 30],
            "categories": [{"name": "Contrast", "score": 80}],
        }


@pytest.fixture()
def db(tmp_db):
    """An initialised temp DB plus a user to own analyses."""
    with tmp_db.get_connection() as conn:
        conn.execute(
            "INSERT INTO users (username, email, password_hash, role,"
            " is_active, created_at) VALUES ('u', 'u@x.com', 'h', 'user',"
            " 1, '2026-01-01T00:00:00')"
        )
    return tmp_db


def test_save_analysis_without_new_arguments_still_works(db):
    aid = db.save_analysis(1, "a.png", "static/uploads/a.png",
                           _FakeResult())
    record = db.get_analysis(aid, 1)
    assert record["combined_score"] is None
    assert record["combined_level"] is None
    assert record["combined_meta"] is None
    assert record["suitability"] is None
    assert record["image_width"] is None


def test_save_analysis_persists_combined_and_suitability(db):
    meta = {"partial": True, "used": ["cv"], "missing": ["clip", "nima"]}
    suit = {"overall": "Suitable", "best_use": "Social media",
            "categories": [{"key": "social_media", "outcome": "Suitable"}]}
    aid = db.save_analysis(
        1, "b.png", "static/uploads/b.png", _FakeResult(),
        combined_score=74, combined_level="Good", combined_meta=meta,
        suitability=suit, image_width=1080, image_height=1350,
        image_format="PNG", image_size_bytes=204800,
    )
    record = db.get_analysis(aid, 1)
    assert record["combined_score"] == 74
    assert record["combined_level"] == "Good"
    assert record["combined_meta"] == meta
    assert record["suitability"] == suit
    assert record["image_width"] == 1080
    assert record["image_height"] == 1350
    assert record["image_format"] == "PNG"
    assert record["image_size_bytes"] == 204800


def test_zero_combined_score_is_kept_as_zero(db):
    """0 is a real score; only NULL means 'no combined score'."""
    aid = db.save_analysis(1, "c.png", "static/uploads/c.png",
                           _FakeResult(), combined_score=0,
                           combined_level="Needs improvement")
    record = db.get_analysis(aid, 1)
    assert record["combined_score"] == 0
    assert record["combined_level"] == "Needs improvement"


def test_old_and_new_rows_coexist(db):
    old = db.save_analysis(1, "old.png", "static/uploads/old.png",
                           _FakeResult())
    new = db.save_analysis(1, "new.png", "static/uploads/new.png",
                           _FakeResult(), combined_score=66,
                           combined_level="Good")
    history = db.get_history(1)
    assert len(history) == 2
    by_id = {row["id"]: row for row in history}
    assert by_id[old]["combined_score"] is None
    assert by_id[new]["combined_score"] == 66


# ------------------------------------------------------------ row reading

def test_row_to_dict_survives_a_row_without_the_new_columns(legacy_db):
    """A row read before migration must yield None, not raise."""
    database.init_db()
    conn = sqlite3.connect(legacy_db)
    conn.row_factory = sqlite3.Row
    try:
        # Simulate a snapshot taken from a DB that predates the change by
        # reading through a view that hides the new columns.
        row = conn.execute(
            "SELECT id, user_id, filename, image_path, overall, grade,"
            " palette, categories, ai_score, ai_factors, ai_model,"
            " nima_score, nima_model, created_at"
            " FROM analyses WHERE id = 1"
        ).fetchone()
    finally:
        conn.close()

    record = database._row_to_dict(row)
    assert record["overall"] == 77
    assert record["combined_score"] is None
    assert record["suitability"] is None
    assert record["image_width"] is None


def test_row_to_dict_tolerates_broken_json():
    class FakeRow(dict):
        def __getitem__(self, key):
            return dict.__getitem__(self, key)

    row = FakeRow({
        "id": 1, "user_id": 1, "filename": "f.png",
        "image_path": "static/uploads/f.png", "overall": 50,
        "grade": "C - Fair", "palette": "[1, 2, 3]",
        "categories": "[{\"name\": \"Layout\", \"score\": 50}]",
        "ai_score": None,
        "ai_factors": None, "ai_model": None, "nima_score": None,
        "nima_model": None, "combined_score": 55,
        "combined_level": "Good", "combined_meta": "{broken",
        "suitability": "{broken", "image_width": 10,
        "image_height": 10, "image_format": "PNG",
        "image_size_bytes": 1, "created_at": "2026-01-01T00:00:00",
    })
    record = database._row_to_dict(row)
    assert record["combined_meta"] is None
    assert record["suitability"] is None
    assert record["combined_score"] == 55


# ------------------------------------------------------------- statistics

def _seed(db):
    for score, level in ((90, "Excellent"), (70, "Very good"),
                         (None, None), (None, None)):
        db.save_analysis(1, "x.png", "static/uploads/x.png", _FakeResult(),
                         combined_score=score, combined_level=level)


def test_stats_average_only_rows_that_have_a_combined_score(db):
    _seed(db)
    stats = db.get_user_stats(1)
    # (90 + 70) / 2 = 80. The two NULL rows are NOT averaged in as 0.
    assert stats["combined_average"] == 80
    assert stats["combined_best"] == 90
    assert stats["combined_count"] == 2
    assert stats["unscored"] == 2
    assert stats["total"] == 4


def test_stats_report_combined_levels_for_the_profile(db):
    _seed(db)
    stats = db.get_user_stats(1)
    assert stats["levels"] == {"Excellent": 1, "Very good": 1}


def test_stats_with_no_combined_scores_report_none_not_zero(db):
    db.save_analysis(1, "x.png", "static/uploads/x.png", _FakeResult())
    stats = db.get_user_stats(1)
    assert stats["combined_average"] is None
    assert stats["combined_best"] is None
    assert stats["combined_count"] == 0
    assert stats["unscored"] == 1
    assert stats["levels"] == {}


def test_stats_for_a_brand_new_user(db):
    stats = db.get_user_stats(999)
    assert stats["total"] == 0
    assert stats["combined_average"] is None
    assert stats["combined_count"] == 0
    assert stats["levels"] == {}


# ============================================================
# LECTURER ROLE MIGRATION TESTS
# ============================================================

LEGACY_USER_CONSTRAINT = """
CREATE TABLE users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT    NOT NULL,
    email         TEXT    NOT NULL UNIQUE,
    password_hash TEXT    NOT NULL,
    role          TEXT    NOT NULL DEFAULT 'user',
    is_active     INTEGER NOT NULL DEFAULT 1,
    created_at    TEXT    NOT NULL,
    CHECK (role IN ('user', 'admin'))
)
"""

LECTURER_CONSTRAINT = """
CREATE TABLE users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT    NOT NULL,
    email         TEXT    NOT NULL UNIQUE,
    password_hash TEXT    NOT NULL,
    role          TEXT    NOT NULL DEFAULT 'user',
    is_active     INTEGER NOT NULL DEFAULT 1,
    created_at    TEXT    NOT NULL,
    CHECK (role IN ('user', 'admin', 'lecturer'))
)
"""


@pytest.fixture()
def legacy_lecturer_db(tmp_path, monkeypatch):
    """A database with the old CHECK (role IN ('user', 'admin')) constraint and some data."""
    path = str(tmp_path / "legacy_lecturer.db")
    conn = sqlite3.connect(path)
    conn.execute(LEGACY_USER_CONSTRAINT)
    conn.execute(
        "INSERT INTO users (username, email, password_hash, role, is_active, created_at) "
        "VALUES ('admin_user', 'admin@test.com', 'hash123', 'admin', 1, '2024-01-15')"
    )
    conn.execute(
        "INSERT INTO users (username, email, password_hash, role, is_active, created_at) "
        "VALUES ('regular_user', 'user@test.com', 'hash456', 'user', 1, '2024-02-20')"
    )
    conn.commit()
    conn.close()

    monkeypatch.setattr(database, "DB_PATH", path)
    return path


def test_lecturer_migration_adds_lecturer_to_constraint(legacy_lecturer_db):
    """Migration adds lecturer to the CHECK constraint."""
    before_constraint = LEGACY_USER_CONSTRAINT
    after_constraint = LECTURER_CONSTRAINT
    # The migration should change the constraint to include lecturer
    database.init_db()
    conn = sqlite3.connect(legacy_lecturer_db)
    new_sql = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name='users'"
    ).fetchone()[0]
    assert "lecturer" in new_sql.lower(), "Constraint should include lecturer after migration"
    conn.close()


def test_lecturer_migration_preserves_user_ids(legacy_lecturer_db):
    """Migration preserves existing user IDs."""
    database.init_db()
    conn = sqlite3.connect(legacy_lecturer_db)
    users = conn.execute("SELECT id, username, role, is_active FROM users").fetchall()
    conn.close()
    assert len(users) == 2, f"Expected 2 users, got {len(users)}"
    assert users[0][0] == 1, "First user ID should be 1"
    assert users[1][0] == 2, "Second user ID should be 2"
    assert users[0][1] == "admin_user", f"First user should be admin_user, got {users[0][1]}"
    assert users[1][1] == "regular_user", f"Second user should be regular_user, got {users[1][1]}"
    assert users[0][2] == "admin", f"First user role should be admin, got {users[0][2]}"
    assert users[1][2] == "user", f"Second user role should be user, got {users[1][2]}"
    assert users[0][3] == 1, "First user should be active"
    assert users[1][3] == 1, "Second user should be active"


def test_lecturer_migration_preserves_emails(legacy_lecturer_db):
    """Migration preserves existing user email addresses."""
    database.init_db()
    conn = sqlite3.connect(legacy_lecturer_db)
    conn.row_factory = sqlite3.Row
    emails = [r["email"] for r in conn.execute("SELECT email FROM users").fetchall()]
    conn.close()
    assert "admin@test.com" in emails, "Admin email should be preserved"
    assert "user@test.com" in emails, "User email should be preserved"


def test_lecturer_migration_preserves_password_hashes(legacy_lecturer_db):
    """Migration preserves existing user password hashes."""
    database.init_db()
    conn = sqlite3.connect(legacy_lecturer_db)
    conn.row_factory = sqlite3.Row
    hashes = [r["password_hash"] for r in conn.execute("SELECT password_hash FROM users").fetchall()]
    conn.close()
    assert "hash123" in hashes, "Admin hash should be preserved"
    assert "hash456" in hashes, "User hash should be preserved"


def test_lecturer_migration_preserves_account_statuses(legacy_lecturer_db):
    """Migration preserves existing user account statuses (is_active)."""
    database.init_db()
    conn = sqlite3.connect(legacy_lecturer_db)
    conn.row_factory = sqlite3.Row
    statuses = [r["is_active"] for r in conn.execute("SELECT is_active FROM users").fetchall()]
    conn.close()
    assert all(s == 1 for s in statuses), "All accounts should remain active after migration"


def test_lecturer_migration_idempotent(legacy_lecturer_db):
    """Migration can be safely executed more than once."""
    database.init_db()  # First migration
    database.init_db()  # Second migration (should be idempotent)
    database.init_db()  # Third migration

    conn = sqlite3.connect(legacy_lecturer_db)
    # Verify constraint still has lecturer
    new_sql = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name='users'"
    ).fetchone()[0]
    assert "lecturer" in new_sql.lower(), "Lecturer constraint should persist after multiple migrations"

    # Verify records still present
    users = conn.execute("SELECT username, role FROM users").fetchall()
    conn.close()
    assert len(users) == 2, "Records should be preserved after multiple migrations"


def test_lecturer_migration_preserves_indexes(legacy_lecturer_db):
    """Migration preserves existing indexes."""
    database.init_db()
    conn = sqlite3.connect(legacy_lecturer_db)
    # Check indexes before/after migration - SQLite auto-creates indexes for UNIQUE constraints
    # The auto-index name is sqlite_autoindex_users_N, it should be preserved
    indexes_before = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='index' AND tbl_name='users'"
    ).fetchall()
    conn.close()

    database.init_db()  # second run (idempotent)

    conn = sqlite3.connect(legacy_lecturer_db)
    indexes_after = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='index' AND tbl_name='users'"
    ).fetchall()
    conn.close()

    # Compare index names (auto-indexes may get re-numbered but should still exist)
    before_names = {i[0] for i in indexes_before}
    after_names = {i[0] for i in indexes_after}
    # At least one index should be preserved
    assert len(before_names) > 0, "Should have at least one index before migration"
    assert len(after_names) > 0, "Should have at least one index after migration"
    # The auto-index for UNIQUE email constraint should still exist
    assert any("sqlite_autoindex" in name for name in after_names), \
        "Auto-index for UNIQUE constraint should be preserved after migration"


def test_lecturer_account_creation_after_migration(legacy_lecturer_db):
    """Lecturer account can be created after migration."""
    database.init_db()
    # After migration, we should be able to insert a lecturer
    from app.models.user import create_user
    import sqlite3

    # Use the application's create_user function or directly insert
    conn = sqlite3.connect(legacy_lecturer_db)
    try:
        conn.execute(
            "INSERT INTO users (username, email, password_hash, role, is_active, created_at) "
            "VALUES ('lecturer_user', 'lecturer@test.com', 'hash789', 'lecturer', 1, '2024-03-10')"
        )
        conn.commit()
        # Verify the lecturer was created
        user = conn.execute(
            "SELECT username, role, is_active FROM users WHERE username = 'lecturer_user'"
        ).fetchone()
        assert user is not None, "Lecturer user should exist"
        assert user[1] == "lecturer", f"Role should be lecturer, got {user[1]}"
        assert user[2] == 1, "Lecturer should be active"
    finally:
        # Clean up - remove the lecturer we added
        conn.execute("DELETE FROM users WHERE username = 'lecturer_user'")
        conn.commit()
        conn.close()


def test_ordinary_user_and_admin_after_migration(legacy_lecturer_db):
    """Ordinary user and admin accounts work after migration."""
    database.init_db()
    conn = sqlite3.connect(legacy_lecturer_db)
    # Verify existing accounts are preserved
    users = conn.execute("SELECT username, role FROM users").fetchall()
    roles = {u[1] for u in users}
    assert "admin" in roles, "Admin role should exist among preserved users"
    assert "user" in roles, "User role should exist among preserved users"
    # Verify lecturer role is now supported by the constraint
    constraint_sql = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name='users'"
    ).fetchone()[0]
    assert "lecturer" in constraint_sql.lower(), \
        "CHECK constraint should include lecturer after migration"
    conn.close()


def test_invalid_role_rejected_after_migration(legacy_lecturer_db):
    """Invalid roles are rejected after migration."""
    database.init_db()
    conn = sqlite3.connect(legacy_lecturer_db)
    try:
        conn.execute(
            "INSERT INTO users (username, email, password_hash, role, is_active, created_at) "
            "VALUES ('bad_user', 'bad@test.com', 'hash', 'moderator', 1, '2024-04-01')"
        )
        conn.commit()
        # If we get here without error, the constraint isn't working
        conn.execute("SELECT COUNT(*) FROM users WHERE role = 'moderator'").fetchone()
        conn.close()
        assert False, "Invalid role 'moderator' should have been rejected by CHECK constraint"
    except sqlite3.IntegrityError:
        # Expected - the CHECK constraint should reject invalid roles
        conn.close()
        # Test passes - invalid role was rejected


def test_fresh_database_supports_lecturer(monkeypatch, tmp_path):
    """Fresh database initialization supports lecturer role."""
    path = str(tmp_path / "fresh_lecturer.db")
    monkeypatch.setattr(database, "DB_PATH", path)
    database.init_db()

    conn = sqlite3.connect(path)
    new_sql = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name='users'"
    ).fetchone()[0]
    conn.close()

    assert "lecturer" in new_sql.lower(), \
        f"Fresh database should have lecturer in CHECK constraint, got: {new_sql}"
    os.unlink(path)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
