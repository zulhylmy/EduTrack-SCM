
import sqlite3

import pytest

from werkzeug.security import generate_password_hash

from app import app as flask_app
from database.db import get_db, init_db


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Prepare an isolated database for portfolio tests."""

    monkeypatch.setitem(
        flask_app.config, "TESTING", True
    )

    monkeypatch.setitem(
        flask_app.config, "SECRET_KEY", "portfolio-testing-only"
    )

    monkeypatch.setitem(
        flask_app.config, "SESSION_COOKIE_SECURE", False
    )

    monkeypatch.setitem(
        flask_app.config,
        "DATABASE",
        str(tmp_path / "test_portfolio.sqlite3")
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
                    "test_student1",
                    generate_password_hash("StudentTest123"),
                    "student"
                ),
                (
                    "test_student2",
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


def create_portfolio(
    client,
    title,
    description,
    extra_data=None
):
    """Submit a portfolio entry with a valid CSRF token."""

    response = client.get("/student/portfolio/new")

    assert response.status_code == 200

    with client.session_transaction() as session:
        token = session["_csrf_token"]

    data = {
        "title": title,
        "description": description,
        "csrf_token": token
    }

    if extra_data:
        data.update(extra_data)

    return client.post(
        "/student/portfolio/new",
        data=data,
        follow_redirects=True
    )


def count_entries():
    """Return the total number of portfolio entries."""

    with flask_app.app_context():
        db = get_db()

        return db.execute(
            "SELECT COUNT(*) FROM portfolio_entries"
        ).fetchone()[0]


# TC-PORT-001
def test_create_valid_portfolio(client):

    login(
        client,
        "test_student1",
        "StudentTest123"
    )

    response = create_portfolio(
        client,
        "Software Engineering Project",
        "Developed a web application using Flask."
    )

    assert response.status_code == 200

    assert response.request.path == "/student/portfolio"

    assert b"Portfolio entry created successfully." in response.data

    assert b"Software Engineering Project" in response.data

    assert count_entries() == 1


# TC-PORT-002
def test_student_can_view_only_own_portfolio(client):

    with flask_app.app_context():

        db = get_db()

        db.executemany(
            """
            INSERT INTO portfolio_entries
            (student_id, title, description)
            VALUES (?, ?, ?)
            """,
            [
                (
                    1,
                    "Student One Portfolio",
                    "Portfolio belonging to student one."
                ),
                (
                    2,
                    "Student Two Private Portfolio",
                    "Portfolio belonging to student two."
                )
            ]
        )

        db.commit()

    login(
        client,
        "test_student1",
        "StudentTest123"
    )

    response = client.get("/student/portfolio")

    assert response.status_code == 200

    assert b"Student One Portfolio" in response.data

    assert b"Student Two Private Portfolio" not in response.data


# TC-PORT-003
def test_empty_portfolio_title(client):

    login(
        client,
        "test_student1",
        "StudentTest123"
    )

    response = create_portfolio(
        client,
        "",
        "Valid portfolio description."
    )

    assert response.status_code == 200

    assert b"Portfolio title is required." in response.data

    assert count_entries() == 0


# TC-PORT-004
def test_empty_portfolio_description(client):

    login(
        client,
        "test_student1",
        "StudentTest123"
    )

    response = create_portfolio(
        client,
        "Valid Portfolio Title",
        ""
    )

    assert response.status_code == 200

    assert b"Portfolio description is required." in response.data

    assert count_entries() == 0


# TC-PORT-005
def test_lecturer_cannot_access_student_portfolio(client):

    login(
        client,
        "test_lecturer",
        "LecturerTest123"
    )

    response = client.get("/student/portfolio")

    assert response.status_code == 403

    response = client.get("/student/portfolio/new")

    assert response.status_code == 403

    with client.session_transaction() as session:
        token = session["_csrf_token"]

    response = client.post(
        "/student/portfolio/new",
        data={
            "title": "Unauthorized Portfolio",
            "description": "Unauthorized submission.",
            "csrf_token": token
        }
    )

    assert response.status_code == 403

    assert count_entries() == 0


# TC-PORT-006
def test_unauthenticated_portfolio_access(client):

    for path in [
        "/student/portfolio",
        "/student/portfolio/new"
    ]:

        response = client.get(path)

        assert response.status_code == 302

        assert response.location.endswith("/login")

    response = client.post(
        "/student/portfolio/new",
        data={
            "title": "Unauthorized Entry",
            "description": "Unauthenticated submission."
        }
    )

    assert response.status_code == 302

    assert response.location.endswith("/login")

    assert count_entries() == 0


# TC-PORT-007
def test_invalid_portfolio_csrf_token(client):

    login(
        client,
        "test_student1",
        "StudentTest123"
    )

    client.get("/student/portfolio/new")

    response = client.post(
        "/student/portfolio/new",
        data={
            "title": "CSRF Test Portfolio",
            "description": "Invalid token submission.",
            "csrf_token": "invalid-token"
        }
    )

    assert response.status_code == 400

    assert count_entries() == 0


# TC-PORT-008
def test_portfolio_student_id_manipulation(client):

    login(
        client,
        "test_student1",
        "StudentTest123"
    )

    response = create_portfolio(
        client,
        "Ownership Verification",
        "Attempt to manipulate student ID.",
        extra_data={"student_id": "2"}
    )

    assert response.status_code == 200

    with flask_app.app_context():

        db = get_db()

        entry = db.execute(
            """
            SELECT student_id
            FROM portfolio_entries
            WHERE title = ?
            """,
            ("Ownership Verification",)
        ).fetchone()

        assert entry is not None

        # The entry must belong to the authenticated student.
        assert entry["student_id"] == 1


# TC-PORT-009
def test_portfolio_database_persistence(client):

    login(
        client,
        "test_student1",
        "StudentTest123"
    )

    response = create_portfolio(
        client,
        "Persistence Test",
        "Verify committed data remains in SQLite."
    )

    assert response.status_code == 200

    # Open a new, independent database connection.
    connection = sqlite3.connect(
        flask_app.config["DATABASE"]
    )

    try:

        entry = connection.execute(
            """
            SELECT title, description
            FROM portfolio_entries
            WHERE title = ?
            """,
            ("Persistence Test",)
        ).fetchone()

        assert entry is not None

        assert entry[0] == "Persistence Test"

        assert entry[1] == (
            "Verify committed data remains in SQLite."
        )

    finally:

        connection.close()
