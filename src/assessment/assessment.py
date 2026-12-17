
import sqlite3

from flask import (
    Blueprint,
    abort,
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


assessment_bp = Blueprint("assessment", __name__)


# FR-005: Review all student portfolio entries
@assessment_bp.route("/lecturer/portfolios")
@role_required("lecturer")
def review_portfolios():

    db = get_db()

    entries = db.execute(
        """
        SELECT
            p.entry_id,
            p.title,
            p.description,
            p.created_at,
            u.username AS student_name,
            a.assessment_id,
            a.marks,
            a.feedback,
            a.assessed_at
        FROM portfolio_entries AS p

        JOIN users AS u
            ON p.student_id = u.user_id

        LEFT JOIN assessments AS a
            ON p.entry_id = a.entry_id

        ORDER BY p.created_at DESC,
                 p.entry_id DESC
        """
    ).fetchall()

    total_entries = len(entries)

    assessed_entries = sum(
        1 for entry in entries
        if entry["assessment_id"] is not None
    )

    pending_entries = (
        total_entries - assessed_entries
    )

    return render_template(
        "review_portfolios.html",
        user=g.user,
        entries=entries,
        total_entries=total_entries,
        assessed_entries=assessed_entries,
        pending_entries=pending_entries,
        csrf_token=csrf_token()
    )


# FR-006 and FR-007: Record marks and feedback
@assessment_bp.route(
    "/lecturer/assessment/<int:entry_id>",
    methods=["GET", "POST"]
)
@role_required("lecturer")
def assess_portfolio(entry_id):

    db = get_db()

    entry = db.execute(
        """
        SELECT
            p.entry_id,
            p.title,
            p.description,
            p.created_at,
            u.username AS student_name
        FROM portfolio_entries AS p

        JOIN users AS u
            ON p.student_id = u.user_id

        WHERE p.entry_id = ?
        """,
        (entry_id,)
    ).fetchone()

    if entry is None:
        abort(404)

    existing_assessment = db.execute(
        """
        SELECT
            a.assessment_id,
            a.marks,
            a.feedback,
            a.assessed_at,
            u.username AS lecturer_name
        FROM assessments AS a

        JOIN users AS u
            ON a.lecturer_id = u.user_id

        WHERE a.entry_id = ?
        """,
        (entry_id,)
    ).fetchone()

    error = None
    marks_input = ""
    feedback = ""

    if request.method == "POST":

        validate_csrf()

        marks_input = request.form.get(
            "marks", ""
        ).strip()

        feedback = request.form.get(
            "feedback", ""
        ).strip()

        # Prevent duplicate assessments
        if existing_assessment is not None:

            error = (
                "This portfolio has already been assessed."
            )

        else:

            marks = None

            # FR-007: Validate assessment marks
            try:

                marks = int(marks_input)

            except ValueError:

                error = (
                    "Marks must be a valid integer."
                )

            if error is None:

                if not 0 <= marks <= 100:

                    error = (
                        "Marks must be between 0 and 100."
                    )

                elif not feedback:

                    error = (
                        "Written feedback is required."
                    )

            # Save valid assessment
            if error is None:

                lecturer_id = g.user["user_id"]

                try:

                    db.execute(
                        """
                        INSERT INTO assessments
                        (
                            entry_id,
                            lecturer_id,
                            marks,
                            feedback
                        )
                        VALUES (?, ?, ?, ?)
                        """,
                        (
                            entry_id,
                            lecturer_id,
                            marks,
                            feedback
                        )
                    )

                    db.commit()

                except sqlite3.IntegrityError:

                    db.rollback()

                    error = (
                        "Unable to save assessment "
                        "because a database constraint "
                        "was violated."
                    )

                else:

                    flash(
                        "Assessment recorded successfully.",
                        "success"
                    )

                    return redirect(
                        url_for(
                            "assessment.review_portfolios"
                        )
                    )

    return render_template(
        "assess_portfolio.html",
        user=g.user,
        entry=entry,
        existing_assessment=existing_assessment,
        error=error,
        marks_input=marks_input,
        feedback=feedback,
        csrf_token=csrf_token()
    )


# View completed assessments
@assessment_bp.route("/lecturer/assessments")
@role_required("lecturer")
def assessment_history():

    db = get_db()

    assessments = db.execute(
        """
        SELECT
            a.assessment_id,
            a.entry_id,
            a.marks,
            a.feedback,
            a.assessed_at,
            p.title,
            student.username AS student_name,
            lecturer.username AS lecturer_name
        FROM assessments AS a

        JOIN portfolio_entries AS p
            ON a.entry_id = p.entry_id

        JOIN users AS student
            ON p.student_id = student.user_id

        JOIN users AS lecturer
            ON a.lecturer_id = lecturer.user_id

        ORDER BY a.assessed_at DESC,
                 a.assessment_id DESC
        """
    ).fetchall()

    return render_template(
        "assessment_history.html",
        user=g.user,
        assessments=assessments,
        csrf_token=csrf_token()
    )
