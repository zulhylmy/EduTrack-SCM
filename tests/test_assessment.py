
import sqlite3

import pytest

from werkzeug.security import generate_password_hash

from app import app as flask_app
from database.db import get_db, init_db


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Prepare an isolated database for assessment tests."""

    monkeypatch.setitem(
        flask_app.config, "TESTING", True
    )

    monkeypatch.setitem(
        flask_app.config,
        "SECRET_KEY",
        "assessment-testing-only"
    )

    monkeypatch.setitem(
        flask_app.config,
        "SESSION_COOKIE_SECURE",
        False
    )

    monkeypatch.setitem(
        flask_app.config,
        "DATABASE",
        str(tmp_path / "test_assessment.sqlite3")
    )

    with flask_app.app_context():

        init_db()

        db = get_db()

        db.executemany(
            """
            INSERT INTO users
            (username, password_hash, role)
            VALUES (?, ?, ?)
            """,
            [
                (
                    "test_student",
                    generate_password_hash("StudentTest123"),
                    "student"
                ),
                (
                    "test_lecturer",
                    generate_password_hash("LecturerTest123"),
                    "lecturer"
                )
            ]
        )

        db.execute(
            """
            INSERT INTO portfolio_entries
            (student_id, title, description)
            VALUES (?, ?, ?)
            """,
            (
                1,
                "Software Engineering Project",
                "Developed a Flask and SQLite application."
            )
        )

        db.commit()

    yield flask_app.test_client()


def login(client, username, password):
    """Authenticate a test user."""

    response = client.get("/login")

    assert response.status_code == 200

    with client.session_transaction() as session:
        token = session["_csrf_token"]

    response = client.post(
        "/login",
        data={
            "username": username,
            "password": password,
            "csrf_token": token
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    assert response.request.path in (
        "/student/dashboard",
        "/lecturer/dashboard"
    )

    return response


def login_lecturer(client):
    """Authenticate as a lecturer."""

    return login(
        client,
        "test_lecturer",
        "LecturerTest123"
    )


def submit_assessment(
    client,
    marks,
    feedback,
    entry_id=1
):
    """Submit assessment data using a valid CSRF token."""

    response = client.get(
        f"/lecturer/assessment/{entry_id}"
    )

    assert response.status_code == 200

    with client.session_transaction() as session:
        token = session["_csrf_token"]

    return client.post(
        f"/lecturer/assessment/{entry_id}",
        data={
            "marks": str(marks),
            "feedback": feedback,
            "csrf_token": token
        },
        follow_redirects=True
    )


def count_assessments():
    """Return the total number of assessment records."""

    with flask_app.app_context():

        db = get_db()

        return db.execute(
            "SELECT COUNT(*) FROM assessments"
        ).fetchone()[0]


def get_assessment():
    """Retrieve the assessment for the test portfolio."""

    with flask_app.app_context():

        db = get_db()

        record = db.execute(
            """
            SELECT *
            FROM assessments
            WHERE entry_id = ?
            """,
            (1,)
        ).fetchone()

        return dict(record) if record else None


# TC-ASS-001
def test_review_student_portfolios(client):

    login_lecturer(client)

    response = client.get("/lecturer/portfolios")

    assert response.status_code == 200

    assert b"Software Engineering Project" in response.data

    assert b"test_student" in response.data

    assert b"Pending" in response.data


# TC-ASS-002
def test_save_valid_assessment(client):

    login_lecturer(client)

    response = submit_assessment(
        client,
        85,
        "Good implementation and documentation."
    )

    assert response.status_code == 200

    assert response.request.path == "/lecturer/portfolios"

    assert b"Assessment recorded successfully." in response.data

    assert count_assessments() == 1

    record = get_assessment()

    assert record["entry_id"] == 1

    assert record["lecturer_id"] == 2

    assert record["marks"] == 85

    assert record["feedback"] == (
        "Good implementation and documentation."
    )


# TC-ASS-003 to TC-ASS-007
@pytest.mark.parametrize(
    "marks, expected_error",
    [
        (
            "-1",
            "Marks must be between 0 and 100."
        ),
        (
            "101",
            "Marks must be between 0 and 100."
        ),
        (
            "abc",
            "Marks must be a valid integer."
        ),
        (
            "85.5",
            "Marks must be a valid integer."
        ),
        (
            "",
            "Marks must be a valid integer."
        )
    ],
    ids=[
        "TC-ASS-003-negative-marks",
        "TC-ASS-004-above-100",
        "TC-ASS-005-non-numeric",
        "TC-ASS-006-decimal-marks",
        "TC-ASS-007-empty-marks"
    ]
)
def test_invalid_assessment_marks(
    client,
    marks,
    expected_error
):

    login_lecturer(client)

    response = submit_assessment(
        client,
        marks,
        "Valid written feedback."
    )

    assert response.status_code == 200

    assert expected_error.encode() in response.data

    assert count_assessments() == 0


# TC-ASS-008
def test_empty_assessment_feedback(client):

    login_lecturer(client)

    response = submit_assessment(
        client,
        85,
        ""
    )

    assert response.status_code == 200

    assert b"Written feedback is required." in response.data

    assert count_assessments() == 0


# TC-ASS-009
def test_duplicate_assessment_prevention(client):

    login_lecturer(client)

    response = submit_assessment(
        client,
        85,
        "Original assessment feedback."
    )

    assert response.status_code == 200

    assert count_assessments() == 1

    # Attempt to submit another assessment directly.
    response = submit_assessment(
        client,
        95,
        "Duplicate assessment attempt."
    )

    assert response.status_code == 200

    assert b"This portfolio has already been assessed." in response.data

    assert count_assessments() == 1

    record = get_assessment()

    # Original assessment must remain unchanged.
    assert record["marks"] == 85

    assert record["feedback"] == (
        "Original assessment feedback."
    )


# TC-ASS-010
def test_student_cannot_access_assessment_module(client):

    login(
        client,
        "test_student",
        "StudentTest123"
    )

    protected_routes = [
        "/lecturer/portfolios",
        "/lecturer/assessment/1",
        "/lecturer/assessments"
    ]

    for path in protected_routes:

        response = client.get(path)

        assert response.status_code == 403

    with client.session_transaction() as session:
        token = session["_csrf_token"]

    response = client.post(
        "/lecturer/assessment/1",
        data={
            "marks": "100",
            "feedback": "Unauthorized assessment.",
            "csrf_token": token
        }
    )

    assert response.status_code == 403

    assert count_assessments() == 0


# TC-ASS-011
def test_unauthenticated_assessment_access(client):

    protected_routes = [
        "/lecturer/portfolios",
        "/lecturer/assessment/1",
        "/lecturer/assessments"
    ]

    for path in protected_routes:

        response = client.get(path)

        assert response.status_code == 302

        assert response.location.endswith("/login")

    response = client.post(
        "/lecturer/assessment/1",
        data={
            "marks": "90",
            "feedback": "Unauthenticated submission."
        }
    )

    assert response.status_code == 302

    assert response.location.endswith("/login")

    assert count_assessments() == 0


# TC-ASS-012
def test_invalid_assessment_csrf_token(client):

    login_lecturer(client)

    response = client.post(
        "/lecturer/assessment/1",
        data={
            "marks": "85",
            "feedback": "CSRF validation test.",
            "csrf_token": "invalid-token"
        }
    )

    assert response.status_code == 400

    assert count_assessments() == 0


# TC-ASS-013
def test_nonexistent_portfolio_assessment(client):

    login_lecturer(client)

    response = client.get(
        "/lecturer/assessment/999999"
    )

    assert response.status_code == 404

    assert count_assessments() == 0


# TC-ASS-014 and TC-ASS-015
@pytest.mark.parametrize(
    "marks",
    [0, 100],
    ids=[
        "TC-ASS-014-minimum-marks",
        "TC-ASS-015-maximum-marks"
    ]
)
def test_valid_assessment_boundary_marks(client, marks):

    login_lecturer(client)

    response = submit_assessment(
        client,
        marks,
        "Boundary value testing."
    )

    assert response.status_code == 200

    assert b"Assessment recorded successfully." in response.data

    assert count_assessments() == 1

    record = get_assessment()

    assert record["marks"] == marks


# TC-ASS-016
def test_assessment_history_and_persistence(client):

    login_lecturer(client)

    response = submit_assessment(
        client,
        85,
        "Assessment persistence verification."
    )

    assert response.status_code == 200

    # Verify data using an independent database connection.
    connection = sqlite3.connect(
        flask_app.config["DATABASE"]
    )

    try:

        record = connection.execute(
            """
            SELECT marks, feedback
            FROM assessments
            WHERE entry_id = ?
            """,
            (1,)
        ).fetchone()

        assert record is not None

        assert record[0] == 85

        assert record[1] == (
            "Assessment persistence verification."
        )

    finally:

        connection.close()

    # Verify the assessment history page.
    response = client.get("/lecturer/assessments")

    assert response.status_code == 200

    assert b"Software Engineering Project" in response.data

    assert b"test_student" in response.data

    assert b"test_lecturer" in response.data

    assert b"85.0" in response.data

    assert b"Assessment persistence verification." in response.data

    # Verify the read-only assessment interface.
    response = client.get("/lecturer/assessment/1")

    assert response.status_code == 200

    assert b"View Assessment" in response.data

    assert b"This portfolio has already been assessed." in response.data


# CR-002 / FR-008: PDF Export Tests

@pytest.fixture
def pdf_assessment(client):
    with flask_app.app_context():
        db = get_db()

        lecturer = db.execute(
            "SELECT user_id FROM users WHERE username = ?",
            ("test_lecturer",)
        ).fetchone()

        entry = db.execute(
            "SELECT entry_id FROM portfolio_entries WHERE title = ?",
            ("Software Engineering Project",)
        ).fetchone()

        cursor = db.execute(
            """
            INSERT INTO assessments
            (entry_id, lecturer_id, marks, feedback)
            VALUES (?, ?, ?, ?)
            """,
            (
                entry["entry_id"],
                lecturer["user_id"],
                85,
                "Good <work> & clear evidence."
            )
        )

        assessment_id = cursor.lastrowid
        db.commit()

    return client, assessment_id


# TC-PDF-001
def test_cr002_lecturer_download_pdf(pdf_assessment):
    client, assessment_id = pdf_assessment

    login_lecturer(client)

    response = client.get(
        f"/lecturer/assessments/{assessment_id}/pdf"
    )

    assert response.status_code == 200
    assert response.mimetype == "application/pdf"
    assert response.data.startswith(b"%PDF-")

    assert "attachment" in response.headers[
        "Content-Disposition"
    ]

    assert f"EduTrack_Assessment_{assessment_id}.pdf" in (
        response.headers["Content-Disposition"]
    )

    assert "no-store" in response.headers["Cache-Control"]
    assert "private" in response.headers["Cache-Control"]


# TC-PDF-002
def test_cr002_pdf_content_accuracy(pdf_assessment):
    from io import BytesIO
    from pypdf import PdfReader

    client, assessment_id = pdf_assessment

    login_lecturer(client)

    response = client.get(
        f"/lecturer/assessments/{assessment_id}/pdf"
    )

    assert response.status_code == 200

    reader = PdfReader(BytesIO(response.data))

    text = " ".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    text = " ".join(text.split())

    assert "EduTrack" in text
    assert "Student Assessment Report" in text
    assert "test_student" in text
    assert "test_lecturer" in text
    assert "Software Engineering Project" in text
    assert "85 / 100" in text
    assert "Good <work> & clear evidence." in text
    assert "UTC" in text


# TC-PDF-003
def test_cr002_unauthenticated_pdf_access(pdf_assessment):
    client, assessment_id = pdf_assessment

    response = client.get(
        f"/lecturer/assessments/{assessment_id}/pdf"
    )

    assert response.status_code == 302
    assert response.location.endswith("/login")
    assert response.mimetype != "application/pdf"


# TC-PDF-004
def test_cr002_student_pdf_access_denied(pdf_assessment):
    client, assessment_id = pdf_assessment

    login(
        client,
        "test_student",
        "StudentTest123"
    )

    response = client.get(
        f"/lecturer/assessments/{assessment_id}/pdf"
    )

    assert response.status_code == 403
    assert response.mimetype != "application/pdf"


# TC-PDF-005
def test_cr002_nonexistent_assessment_pdf(pdf_assessment):
    client, assessment_id = pdf_assessment

    login_lecturer(client)

    response = client.get(
        "/lecturer/assessments/999999/pdf"
    )

    assert response.status_code == 404
    assert response.mimetype != "application/pdf"


# TC-PDF-006
def test_cr002_export_pdf_button(pdf_assessment):
    client, assessment_id = pdf_assessment

    login_lecturer(client)

    response = client.get("/lecturer/assessments")

    assert response.status_code == 200
    assert b"Export PDF" in response.data

    expected_url = (
        f"/lecturer/assessments/{assessment_id}/pdf"
    )

    assert expected_url.encode() in response.data
