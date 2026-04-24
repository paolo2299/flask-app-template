"""Note CRUD operations backed by SQLite."""

import sqlite3

from .db import get_db

TABLE = "notes"


def create_note(title: str, body: str) -> int:
    """Insert a note row. Returns the new ID."""
    db = get_db()
    cursor = db.execute(
        f"INSERT INTO {TABLE} (title, body) VALUES (?, ?)",
        (title, body),
    )
    db.commit()
    return int(cursor.lastrowid or 0)


def list_notes() -> list[sqlite3.Row]:
    """List notes ordered by creation date, newest first."""
    db = get_db()
    return db.execute(
        f"SELECT id, title, body, created_at FROM {TABLE} ORDER BY created_at DESC, id DESC"
    ).fetchall()
