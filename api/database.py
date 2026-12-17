"""SQLite persistence for movie review predictions."""

import os
import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Any


DEFAULT_DATABASE_PATH = Path(__file__).resolve().parents[1] / "movie_reviews.db"
DATABASE_PATH = Path(
    os.getenv("MOVIEMIND_DATABASE_PATH", str(DEFAULT_DATABASE_PATH))
).resolve()


class DatabaseError(RuntimeError):
    """Raised when a prediction database operation fails."""


def _connect() -> sqlite3.Connection:
    try:
        connection = sqlite3.connect(str(DATABASE_PATH), timeout=5.0)
    except sqlite3.Error as exc:
        raise DatabaseError("Could not connect to the predictions database.") from exc
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database() -> None:
    """Create the predictions table if it does not already exist."""
    try:
        DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with closing(_connect()) as connection:
            with connection:
                connection.execute(
                    """
                    CREATE TABLE IF NOT EXISTS predictions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        review TEXT NOT NULL,
                        sentiment TEXT NOT NULL,
                        confidence REAL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                    """
                )
    except (OSError, sqlite3.Error) as exc:
        raise DatabaseError("Could not initialize the predictions database.") from exc


def save_prediction(review: str, sentiment: str, confidence: float) -> int:
    """Save one successful prediction and return its database ID."""
    try:
        with closing(_connect()) as connection:
            with connection:
                cursor = connection.execute(
                    """
                    INSERT INTO predictions (review, sentiment, confidence)
                    VALUES (?, ?, ?)
                    """,
                    (review, sentiment, confidence),
                )
                return cursor.lastrowid
    except sqlite3.Error as exc:
        raise DatabaseError("Could not save the prediction.") from exc


def get_prediction_history() -> list[dict[str, Any]]:
    """Return saved predictions, newest first."""
    try:
        with closing(_connect()) as connection:
            rows = connection.execute(
                """
                SELECT id, review, sentiment, confidence, created_at
                FROM predictions
                ORDER BY created_at DESC, id DESC
                """
            ).fetchall()
            return [dict(row) for row in rows]
    except sqlite3.Error as exc:
        raise DatabaseError("Could not load prediction history.") from exc


def get_prediction_count() -> int:
    """Return the number of saved predictions."""
    try:
        with closing(_connect()) as connection:
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM predictions"
            ).fetchone()
            return int(row["total"])
    except sqlite3.Error as exc:
        raise DatabaseError("Could not count saved predictions.") from exc
