
import sqlite3
from pathlib import Path


# Database location
BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "data" / "documents.db"


def get_connection():
    """Create a database connection."""

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """Create database tables if they don't exist."""

    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                stored_filename TEXT NOT NULL,
                file_path TEXT NOT NULL,
                uploaded_at TEXT DEFAULT CURRENT_TIMESTAMP,
                sha256 TEXT UNIQUE NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                chunk_index INTEGER NOT NULL,
                page INTEGER,
                text TEXT NOT NULL,

                FOREIGN KEY (document_id)
                    REFERENCES documents(id)
                    ON DELETE CASCADE
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_chunks_document_id
            ON chunks(document_id)
        """)


def insert_document(
    filename,
    stored_filename,
    file_path,
    sha256,
    chunks
):
    """Save document metadata and extracted chunks."""

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO documents (
                filename,
                stored_filename,
                file_path,
                sha256
            )
            VALUES (?, ?, ?, ?)
        """, (
            filename,
            stored_filename,
            str(file_path),
            sha256
        ))

        document_id = cursor.lastrowid

        connection.executemany("""
            INSERT INTO chunks (
                document_id,
                chunk_index,
                page,
                text
            )
            VALUES (?, ?, ?, ?)
        """, [
            (
                document_id,
                chunk["chunk_id"],
                chunk.get("page"),
                chunk["text"]
            )
            for chunk in chunks
        ])

        return document_id


def list_documents():
    """Return all uploaded documents."""

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT
                id,
                filename,
                uploaded_at
            FROM documents
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_all_chunks():
    """Retrieve all stored document chunks."""

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT
                c.id,
                c.document_id,
                c.chunk_index,
                c.page,
                c.text,
                d.filename

            FROM chunks c

            JOIN documents d
                ON c.document_id = d.id

            ORDER BY c.document_id, c.chunk_index
        """).fetchall()

        return [
            {
                "chunk_id": row["chunk_index"],
                "document_id": row["document_id"],
                "page": row["page"],
                "text": row["text"],
                "document_name": row["filename"]
            }
            for row in rows
        ]


def delete_document(document_id):
    """Delete a document and all its chunks."""

    with get_connection() as connection:

        cursor = connection.execute("""
            SELECT file_path
            FROM documents
            WHERE id = ?
        """, (document_id,))

        row = cursor.fetchone()

        if row is None:
            return None

        file_path = row["file_path"]

        connection.execute("""
            DELETE FROM documents
            WHERE id = ?
        """, (document_id,))

        return file_path


def find_document_by_hash(sha256):
    """Check whether a document has already been uploaded."""

    with get_connection() as connection:

        row = connection.execute("""
            SELECT id, filename
            FROM documents
            WHERE sha256 = ?
        """, (sha256,)).fetchone()

        return dict(row) if row else None
