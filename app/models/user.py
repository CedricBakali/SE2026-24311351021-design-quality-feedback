from __future__ import annotations

from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timezone
import sqlite3

from app.models.database import get_connection


# =========================================================
# PASSWORD FUNCTIONS
# =========================================================

def hash_password(password: str) -> str:
    """
    Convert a plain-text password into a secure password hash.
    """

    return generate_password_hash(password)


def check_password(password: str, password_hash: str) -> bool:
    """
    Check whether the entered password matches
    the stored password hash.
    """

    return check_password_hash(password_hash, password)


# =========================================================
# CREATE USER
# =========================================================

def create_user(
    username: str,
    email: str,
    password: str
) -> int:
    """
    Create a normal user account.

    New accounts automatically receive:
        role = 'user'
        is_active = 1

    Returns:
        int: ID of the newly created user.
    """

    password_hash = hash_password(password)

    with get_connection() as conn:

        cursor = conn.execute(
            """
            INSERT INTO users (
                username,
                email,
                password_hash,
                role,
                is_active,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                username,
                email,
                password_hash,
                "user",
                1,
                datetime.now(timezone.utc)
                       .replace(tzinfo=None)
                       .isoformat(timespec="seconds")
            )
        )

        return int(cursor.lastrowid)


# =========================================================
# GET USER BY EMAIL
# =========================================================

def get_user_by_email(email: str):
    """
    Find a user using their email address.

    Returns:
        sqlite3.Row or None
    """

    with get_connection() as conn:

        return conn.execute(
            """
            SELECT *
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()


# =========================================================
# GET USER BY ID
# =========================================================

def get_user_by_id(user_id: int):
    """
    Find a user using their database ID.

    Returns:
        sqlite3.Row or None
    """

    with get_connection() as conn:

        return conn.execute(
            """
            SELECT *
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()


# =========================================================
# CHECK IF EMAIL EXISTS
# =========================================================

def email_exists(email: str) -> bool:
    """
    Check whether an email address is already registered.
    """

    with get_connection() as conn:

        row = conn.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        return row is not None


# =========================================================
# CHECK IF USER IS ACTIVE
# =========================================================

def is_user_active(user_id: int) -> bool:
    """
    Check whether a user's account is active.
    """

    with get_connection() as conn:

        row = conn.execute(
            """
            SELECT is_active
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

        if row is None:
            return False

        return bool(row["is_active"])


# =========================================================
# GET USER ROLE
# =========================================================
def get_user_role(user_id: int) -> str | None:
    """
    Return the role of a user.

    Possible values:
        user
        admin
        lecturer
    """

    with get_connection() as conn:

        row = conn.execute(
            """
            SELECT role
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

        if row is None:
            return None

        return row["role"]


# =========================================================
# CHECK IF USER IS LECTURER
# =========================================================
def is_lecturer(user_id: int) -> bool:
    """Return True if the user has the lecturer role."""
    return get_user_role(user_id) == "lecturer"


# =========================================================
# SET ACCOUNT ACTIVE / DISABLED (ADMIN)
# =========================================================

def set_user_active(user_id: int, active: bool) -> bool:
    """
    Enable or disable a user account.

    Returns:
        True if a row was updated, False otherwise.
    """

    with get_connection() as conn:

        cursor = conn.execute(
            """
            UPDATE users
            SET is_active = ?
            WHERE id = ?
            """,
            (1 if active else 0, user_id)
        )

        return cursor.rowcount > 0


# =========================================================
# DELETE ACCOUNT (ADMIN)
# =========================================================

def delete_user_account(user_id: int) -> list[str]:
    """
    Permanently delete a user account.

    The schema declares the analyses foreign key with ON DELETE CASCADE
    and the connection enables foreign key enforcement, so the account's
    assessment records are removed in the same transaction - no
    orphaned row can be left pointing at an account that no longer
    exists.

    Returns:
        list[str]: the stored upload paths (static/uploads/...) that
        belonged to this account, so the caller can remove the files
        from disk as well.
    """

    with get_connection() as conn:

        rows = conn.execute(
            """
            SELECT image_path
            FROM analyses
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchall()

        cursor = conn.execute(
            "DELETE FROM users WHERE id = ?",
            (user_id,)
        )

        if cursor.rowcount == 0:
            return []

        # dict.fromkeys keeps the order while dropping duplicates: two
        # assessments can never share a file (each upload gets its own
        # uuid name) but the guard costs nothing.
        return list(dict.fromkeys(
            row["image_path"] for row in rows if row["image_path"]
        ))


# =========================================================
# UPDATE PASSWORD (OWN ACCOUNT)
# =========================================================

def update_password(user_id: int, password: str) -> bool:
    """
    Replace a user's password with a newly hashed one.

    The plain-text password is never stored or logged.

    Returns:
        True if a row was updated, False otherwise.
    """

    password_hash = hash_password(password)

    with get_connection() as conn:

        cursor = conn.execute(
            """
            UPDATE users
            SET password_hash = ?
            WHERE id = ?
            """,
            (password_hash, user_id)
        )

        return cursor.rowcount > 0