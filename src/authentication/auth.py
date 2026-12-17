
import secrets
from functools import wraps

from flask import (
    Blueprint,
    abort,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for
)

from werkzeug.security import check_password_hash
from database.db import get_db


auth_bp = Blueprint("auth", __name__)


# CSRF Protection
def csrf_token():
    if "_csrf_token" not in session:
        session["_csrf_token"] = secrets.token_hex(32)

    return session["_csrf_token"]


def validate_csrf():
    expected = session.get("_csrf_token")
    submitted = request.form.get("csrf_token", "")

    if not expected or not secrets.compare_digest(
        expected, submitted
    ):
        abort(400, description="Invalid CSRF token.")


# Retrieve authenticated user
@auth_bp.before_app_request
def load_logged_in_user():
    user_id = session.get("user_id")

    if user_id is None:
        g.user = None
    else:
        g.user = get_db().execute(
            """
            SELECT user_id, username, role
            FROM users
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchone()

        if g.user is None:
            session.clear()


# Login protection
def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if g.user is None:
            return redirect(url_for("auth.login"))

        return view(*args, **kwargs)

    return wrapped_view


# Role-Based Access Control
def role_required(role):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped_view(*args, **kwargs):
            if g.user["role"] != role:
                abort(403)

            return view(*args, **kwargs)

        return wrapped_view

    return decorator


# CR-001: Centralized credential verification
def credentials_are_valid(user, password):
    """Verify credentials without modifying the password."""
    if user is None or not password:
        return False

    return check_password_hash(
        user["password_hash"],
        password
    )


# Login function
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        validate_csrf()

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = get_db().execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        if not username or not password:
            error = "Username and password are required."

        elif not credentials_are_valid(user, password):
            error = "Invalid username or password."

        else:
            session.clear()
            session["user_id"] = user["user_id"]
            session.permanent = True

            return redirect(url_for("auth.dashboard"))

    return render_template(
        "login.html",
        error=error,
        csrf_token=csrf_token()
    )


# Dashboard routing
@auth_bp.route("/dashboard")
@login_required
def dashboard():
    if g.user["role"] == "student":
        return redirect(url_for("auth.student_dashboard"))

    if g.user["role"] == "lecturer":
        return redirect(url_for("auth.lecturer_dashboard"))

    abort(403)


# Student dashboard
@auth_bp.route("/student/dashboard")
@role_required("student")
def student_dashboard():
    return render_template(
        "student_dashboard.html",
        user=g.user,
        csrf_token=csrf_token()
    )


# Lecturer dashboard
@auth_bp.route("/lecturer/dashboard")
@role_required("lecturer")
def lecturer_dashboard():
    return render_template(
        "lecturer_dashboard.html",
        user=g.user,
        csrf_token=csrf_token()
    )


# Logout function
@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    validate_csrf()
    session.clear()

    return redirect(url_for("auth.login"))
