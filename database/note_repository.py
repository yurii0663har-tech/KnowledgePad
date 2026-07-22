import sqlite3
from pathlib import Path

from models.note import Note


DB_PATH = Path("data/KnowledgePad.db")


class NoteRepository:

    def get_connection(self):

        DB_PATH.parent.mkdir(parents=True, exist_ok=True)

        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        return conn


    def create_database(self):

        with self.get_connection() as conn:

            conn.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT DEFAULT '',
                    category TEXT DEFAULT 'Без категории',
                    created DATETIME DEFAULT CURRENT_TIMESTAMP,
                    modified DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)


    def add_note(self, title="Новая заметка", content=""):

        with self.get_connection() as conn:

            cursor = conn.execute(
                """
                INSERT INTO notes(title, content)
                VALUES (?, ?)
                """,
                (title, content),
            )

            return cursor.lastrowid


    def get_notes(self):

        with self.get_connection() as conn:

            rows = conn.execute(
                """
                SELECT id, title
                FROM notes
                ORDER BY modified DESC
                """
            ).fetchall()

        return [
            (row["id"], row["title"])
            for row in rows
        ]


    def get_note(self, note_id):

        with self.get_connection() as conn:

            row = conn.execute(
                """
                SELECT title, content
                FROM notes
                WHERE id = ?
                """,
                (note_id,),
            ).fetchone()

        if row is None:
            return None

        return Note(
            id=note_id,
            title=row["title"],
            content=row["content"],
        )


    def update_note(self, note_id, title, content):

        with self.get_connection() as conn:

            conn.execute(
                """
                UPDATE notes
                SET title = ?,
                    content = ?,
                    modified = CURRENT_TIMESTAMP
                WHERE id = ?
                """,
                (
                    title,
                    content,
                    note_id,
                ),
            )


    def delete_note(self, note_id):

        with self.get_connection() as conn:

            conn.execute(
                """
                DELETE FROM notes
                WHERE id = ?
                """,
                (note_id,),
            )


    def search_notes(self, text):

        pattern = f"%{text}%"

        with self.get_connection() as conn:

            rows = conn.execute(
                """
                SELECT id, title
                FROM notes
                WHERE title LIKE ?
                   OR content LIKE ?
                ORDER BY modified DESC
                """,
                (
                    pattern,
                    pattern,
                ),
            ).fetchall()

        return [
            (row["id"], row["title"])
            for row in rows
        ]