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
            content TEXT DEFAULT '',
            created DATETIME DEFAULT CURRENT_TIMESTAMP,
            modified DATETIME DEFAULT CURRENT_TIMESTAMP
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
        """
        SELECT id, title 
        FROM notes
        ORDER BY modified DESC
        """
    )

    result = cursor.fetchall()

    conn.close()

    return result


def get_note(note_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT title, content
        FROM notes
        WHERE id=?
        """,
        (note_id,)
    )

    result = cursor.fetchone()

    conn.close()

    return result


def update_note(note_id, title, content):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE notes
        SET title=?,
            content=?,
            modified=CURRENT_TIMESTAMP
        WHERE id=?
        """,
        (
            title,
            content,
            note_id
        )
    )

    conn.commit()
    conn.close()
    def search_notes(text):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, title
        FROM notes
        WHERE title LIKE ?
        OR content LIKE ?
        ORDER BY modified DESC
        """,
        (
            f"%{text}%",
            f"%{text}%"
        )
    )

    result = cursor.fetchall()

    conn.close()

    return result