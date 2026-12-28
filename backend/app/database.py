
import os
import sqlite3
from pathlib import Path

# Database path (supports local and Docker environments)
DB_PATH = Path(
    os.getenv(
        "DB_PATH",
        str(Path(__file__).resolve().parents[1] / "summaries.db")
    )
)

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS summaries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            summary TEXT NOT NULL,
            key_points TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            extracted_text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_document(filename, extracted_text):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO documents (filename, extracted_text)
        VALUES (?, ?)
        """,
        (filename, extracted_text)
    )

    connection.commit()
    document_id = cursor.lastrowid
    connection.close()

    return document_id


def get_all_documents():
    connection = get_connection()

    cursor = connection.execute(
        """
        SELECT id, filename, created_at
        FROM documents
        ORDER BY created_at DESC
        """
    )

    documents = cursor.fetchall()
    connection.close()

    return [dict(row) for row in documents]


def save_summary(filename, summary, key_points):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO summaries (filename, summary, key_points)
        VALUES (?, ?, ?)
        """,
        (filename, summary, key_points)
    )

    connection.commit()
    summary_id = cursor.lastrowid
    connection.close()

    return summary_id


def get_all_summaries():
    connection = get_connection()

    cursor = connection.execute(
        """
        SELECT * FROM summaries
        ORDER BY created_at DESC
        """
    )

    summaries = cursor.fetchall()
    connection.close()

    return [dict(row) for row in summaries]


def get_document_by_id(document_id):
    connection = get_connection()

    cursor = connection.execute(
        """
        SELECT * FROM documents
        WHERE id = ?
        """,
        (document_id,)
    )

    document = cursor.fetchone()
    connection.close()

    return dict(document) if document else None
