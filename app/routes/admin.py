"""Admin routes (Module 10).

Separate from the normal user dashboard. Every route requires
@login_required + @admin_required, enforced by the backend so that
hiding links in HTML is never the only protection.
"""
from __future__ import annotations

import os

from flask import Blueprint, abort, flash, redirect, render_template, session, url_for

from app.models import database
from app.models.user import (
    delete_user_account,
    get_user_by_id,
    set_user_active,
)
from app.routes.auth import admin_required, login_required


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

# Same folder app.py writes uploads into, resolved from this file the
# same way training.py does (three levels up: app/routes -> app -> root).
# Kept as a module constant so tests can point it at a temp folder.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
UPLOAD_DIR = os.path.join(PROJECT_ROOT, "static", "uploads")


@admin_bp.route("/")
@login_required
@admin_required
def dashboard():
    stats = database.get_stats()
    users = database.get_all_users_with_counts()
    recent = database.get_recent_assessments(limit=10)
    return render_template(
        "admin/dashboard.html",
        stats=stats,
        users=users,
        recent=recent,
    )


@admin_bp.route("/users")
@login_required
@admin_required
def users():
    users = database.get_all_users_with_counts()
    return render_template("admin/users.html", users=users)


@admin_bp.route("/users/<int:user_id>")
@login_required
@admin_required
def user_detail(user_id: int):
    user = get_user_by_id(user_id)
    if user is None:
        abort(404)
    assessments = database.get_history(user_id, limit=30)
    return render_template(
        "admin/user_detail.html",
        user=dict(user),
        assessments=assessments,
    )


@admin_bp.route("/users/<int:user_id>/toggle", methods=["POST"])
@login_required
@admin_required
def toggle_user(user_id: int):
    if user_id == session.get("user_id"):
        flash("You cannot disable your own admin account.")
        return redirect(url_for("admin.user_detail", user_id=user_id))
    user = get_user_by_id(user_id)
    if user is None:
        abort(404)
    set_user_active(user_id, not user["is_active"])
    flash(
        f"Account {user['email']} "
        + ("enabled." if not user["is_active"] else "disabled.")
    )
    return redirect(url_for("admin.user_detail", user_id=user_id))


@admin_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@login_required
@admin_required
def delete_user(user_id: int):
    """Permanently delete an account, its assessments and its uploads.

    Mirrors toggle_user: an administrator cannot delete their own
    account, an unknown id is a 404, and the outcome is flashed back
    to the users list (the detail page no longer exists afterwards).
    """
    if user_id == session.get("user_id"):
        flash("You cannot delete your own admin account.")
        return redirect(url_for("admin.user_detail", user_id=user_id))
    user = get_user_by_id(user_id)
    if user is None:
        abort(404)

    # The assessment rows go with the account through ON DELETE CASCADE;
    # the stored design files (and any human label keyed to them) must
    # be removed by hand.
    image_paths = delete_user_account(user_id)
    removed = _remove_uploads(image_paths)
    for rel in image_paths:
        database.delete_label(rel)

    if image_paths:
        flash(
            f"Account {user['email']} and its {len(image_paths)} "
            f"assessment{'' if len(image_paths) == 1 else 's'} deleted "
            f"({removed} design file{'s' if removed != 1 else ''} removed)."
        )
    else:
        flash(f"Account {user['email']} deleted.")
    return redirect(url_for("admin.users"))


def _remove_uploads(image_paths: list[str]) -> int:
    """Delete the stored design files of a removed account.

    Only bare file names inside the upload folder are ever touched -
    the same guard the static download routes use - and a file that
    no longer exists counts as already removed.
    """
    root = os.path.realpath(UPLOAD_DIR)
    removed = 0
    for rel in image_paths:
        name = rel.replace("\\", "/").rsplit("/", 1)[-1]
        if not name:
            continue
        path = os.path.realpath(os.path.join(root, name))
        if not path.startswith(root + os.sep):
            continue
        try:
            os.remove(path)
            removed += 1
        except OSError:
            continue
    return removed
