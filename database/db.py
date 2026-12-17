
import sqlite3
from pathlib import Path

import click
from flask import current_app, g


def get_db():
    """Create or retrieve a database connection."""

    if "db" not in g:
        g.db = sqlite3.connect(
            current_app.config["DATABASE"]
        )

        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db


def close_db(error=None):
    """Close the database connection."""

    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_db():
    """Initialize the EduTrack database schema."""

    db = get_db()

    schema_path = Path(__file__).with_name("schema.sql")

    db.executescript(
        schema_path.read_text(encoding="utf-8")
    )

    db.commit()


@click.command("init-db")
def init_db_command():
    """Create the database tables."""

    init_db()

    click.echo("EduTrack database initialized successfully.")


def init_app(app):
    """Configure database integration with Flask."""

    Path(app.instance_path).mkdir(
        parents=True,
        exist_ok=True
    )

    app.config.setdefault(
        "DATABASE",
        str(Path(app.instance_path) / "edutrack.sqlite3")
    )

    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
