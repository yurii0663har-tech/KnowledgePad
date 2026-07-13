import sqlite3
from pathlib import Path


DB_PATH = Path("data/KnowledgePad.db")


def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT DEFAULT ''
        )
    """)

    conn.commit()
    conn.close()


def add_note(title="Новая заметка", content=""):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO notes(title, content)
        VALUES (?, ?)
        """,
        (title, content)
    )

    conn.commit()
    note_id = cursor.lastrowid
    conn.close()

    return note_id


def get_notes():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, title FROM notes ORDER BY id DESC"
    )

    notes = cursor.fetchall()

    conn.close()

    return notes


def get_note(note_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT title, content FROM notes WHERE id=?",
        (note_id,)
    )

    note = cursor.fetchone()

    conn.close()

    return note


def update_note(note_id, content):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE notes
        SET content=?
        WHERE id=?
        """,
        (content, note_id)
    )

    conn.commit()
    conn.close()