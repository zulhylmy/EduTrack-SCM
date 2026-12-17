
from getpass import getpass

from werkzeug.security import generate_password_hash
from app import app
from database.db import get_db


def seed_users():
    with app.app_context():
        db = get_db()

        users = [
            ("student01", "student"),
            ("lecturer01", "lecturer")
        ]

        for username, role in users:
            existing_user = db.execute(
                "SELECT user_id FROM users WHERE username = ?",
                (username,)
            ).fetchone()

            if existing_user is None:
                password = getpass(
                    f"Enter test password for {username}: "
                )

                if not password:
                    raise ValueError("Password cannot be empty.")

                password_hash = generate_password_hash(password)

                db.execute(
                    """
                    INSERT INTO users
                    (username, password_hash, role)
                    VALUES (?, ?, ?)
                    """,
                    (username, password_hash, role)
                )

                print(f"Created account: {username} ({role})")
            else:
                print(f"Account already exists: {username}")

        db.commit()

        print("Test account setup completed successfully.")


if __name__ == "__main__":
    seed_users()
