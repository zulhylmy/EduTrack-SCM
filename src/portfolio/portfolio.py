
from flask import (
    Blueprint,
    g,
    redirect,
    render_template,
    request,
    url_for,
    flash
)

from database.db import get_db

from src.authentication.auth import (
    role_required,
    csrf_token,
    validate_csrf
)


portfolio_bp = Blueprint("portfolio", __name__)


# FR-003: Create a portfolio entry
@portfolio_bp.route(
    "/student/portfolio/new",
    methods=["GET", "POST"]
)
@role_required("student")
def add_portfolio():
    error = None
    title = ""
    description = ""

    if request.method == "POST":
        validate_csrf()

        title = request.form.get("title", "").strip()
        description = request.form.get(
            "description", ""
        ).strip()

        # Input validation
        if not title:
            error = "Portfolio title is required."

        elif not description:
            error = "Portfolio description is required."

        else:
            db = get_db()

            # Obtain student ID from authenticated user
            student_id = g.user["user_id"]

            db.execute(
                """
                INSERT INTO portfolio_entries
                (student_id, title, description)
                VALUES (?, ?, ?)
                """,
                (student_id, title, description)
            )

            db.commit()

            flash(
                "Portfolio entry created successfully.",
                "success"
            )

            return redirect(
                url_for("portfolio.my_portfolio")
            )

    return render_template(
        "add_portfolio.html",
        user=g.user,
        error=error,
        title=title,
        description=description,
        csrf_token=csrf_token()
    )


# FR-004: View own portfolio entries
@portfolio_bp.route("/student/portfolio")
@role_required("student")
def my_portfolio():
    db = get_db()

    student_id = g.user["user_id"]

    # Portfolio ownership verification
    entries = db.execute(
        """
        SELECT
            entry_id,
            title,
            description,
            created_at
        FROM portfolio_entries
        WHERE student_id = ?
        ORDER BY created_at DESC, entry_id DESC
        """,
        (student_id,)
    ).fetchall()

    return render_template(
        "my_portfolio.html",
        user=g.user,
        entries=entries,
        csrf_token=csrf_token()
    )
