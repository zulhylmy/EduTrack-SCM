
import pytest

from werkzeug.security import generate_password_hash

from app import app as flask_app
from database.db import get_db, init_db


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Create an isolated database for authentication tests."""

    monkeypatch.setitem(
        flask_app.config, "TESTING", True
    )

    monkeypatch.setitem(
        flask_app.config, "SECRET_KEY", "testing-only-secret"
    )

    monkeypatch.setitem(
        flask_app.config, "SESSION_COOKIE_SECURE", False
    )

    monkeypatch.setitem(
        flask_app.config,
        "DATABASE",
        str(tmp_path / "test_edutrack.sqlite3")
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
                    generate_password_hash("TestStudent123"),
                    "student"
                ),
                (
                    "test_lecturer",
                    generate_password_hash("TestLecturer123"),
                    "lecturer"
                )
            ]
        )

        db.commit()

    with flask_app.test_client() as test_client:
        yield test_client


def login(client, username, password):
    """Submit login credentials with a valid CSRF token."""

    response = client.get("/login")
    assert response.status_code == 200

    with client.session_transaction() as session:
        token = session["_csrf_token"]

    return client.post(
        "/login",
        data={
            "username": username,
            "password": password,
            "csrf_token": token
        },
        follow_redirects=True
    )


# TC-AUTH-001
def test_valid_student_login(client):
    response = login(
        client,
        "test_student",
        "TestStudent123"
    )

    assert response.status_code == 200
    assert response.request.path == "/student/dashboard"
    assert b"Student Dashboard" in response.data
    assert b"test_student" in response.data


# TC-AUTH-002
def test_valid_lecturer_login(client):
    response = login(
        client,
        "test_lecturer",
        "TestLecturer123"
    )

    assert response.status_code == 200
    assert response.request.path == "/lecturer/dashboard"
    assert b"Lecturer Dashboard" in response.data
    assert b"test_lecturer" in response.data


# TC-AUTH-003
def test_invalid_password(client):
    response = login(
        client,
        "test_student",
        "WrongPassword"
    )

    assert response.status_code == 200
    assert b"Invalid username or password." in response.data

    with client.session_transaction() as session:
        assert "user_id" not in session


# TC-AUTH-004
def test_unauthenticated_access(client):
    for path in [
        "/dashboard",
        "/student/dashboard",
        "/lecturer/dashboard"
    ]:
        response = client.get(path)

        assert response.status_code == 302
        assert response.location.endswith("/login")


# TC-AUTH-005
def test_student_cannot_access_lecturer_dashboard(client):
    login(
        client,
        "test_student",
        "TestStudent123"
    )

    response = client.get("/lecturer/dashboard")

    assert response.status_code == 403


# TC-AUTH-006
def test_lecturer_cannot_access_student_dashboard(client):
    login(
        client,
        "test_lecturer",
        "TestLecturer123"
    )

    response = client.get("/student/dashboard")

    assert response.status_code == 403


# TC-AUTH-007
def test_logout_and_session_clearance(client):
    login(
        client,
        "test_student",
        "TestStudent123"
    )

    with client.session_transaction() as session:
        assert "user_id" in session
        token = session["_csrf_token"]

    response = client.post(
        "/logout",
        data={"csrf_token": token},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert response.request.path == "/login"

    with client.session_transaction() as session:
        assert "user_id" not in session

    response = client.get("/student/dashboard")

    assert response.status_code == 302
    assert response.location.endswith("/login")


# TC-AUTH-008
def test_invalid_csrf_token(client):
    client.get("/login")

    response = client.post(
        "/login",
        data={
            "username": "test_student",
            "password": "TestStudent123",
            "csrf_token": "invalid-token"
        }
    )

    assert response.status_code == 400

    with client.session_transaction() as session:
        assert "user_id" not in session


# CR-001: Additional authentication regression tests

@pytest.mark.parametrize(
    "username,password,expected_path",
    [
        (
            "test_student",
            "TestStudent123",
            "/student/dashboard"
        ),
        (
            "test_lecturer",
            "TestLecturer123",
            "/lecturer/dashboard"
        )
    ]
)
def test_cr001_valid_login_after_failed_attempt(
    client, username, password, expected_path
):
    failed = login(client, username, "WrongPassword")

    assert failed.request.path == "/login"

    with client.session_transaction() as session:
        assert "user_id" not in session

    response = login(client, username, password)

    assert response.status_code == 200
    assert response.request.path == expected_path

    with client.session_transaction() as session:
        assert "user_id" in session


def test_cr001_unknown_username(client):
    response = login(
        client,
        "unknown_user",
        "TestStudent123"
    )

    assert response.request.path == "/login"
    assert b"Invalid username or password." in response.data

    with client.session_transaction() as session:
        assert "user_id" not in session


def test_cr001_empty_password(client):
    response = login(client, "test_student", "")

    assert response.request.path == "/login"
    assert b"Username and password are required." in response.data

    with client.session_transaction() as session:
        assert "user_id" not in session


def test_cr001_password_whitespace_not_ignored(client):
    response = login(
        client,
        "test_student",
        "TestStudent123 "
    )

    assert response.request.path == "/login"

    with client.session_transaction() as session:
        assert "user_id" not in session

