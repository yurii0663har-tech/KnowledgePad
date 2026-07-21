import sys

from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow


from database.note_repository import NoteRepository
def main():

    def create_database(self):

        with self.get_connection() as conn:

            conn.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        content TEXT DEFAULT '',
                        created DATETIME DEFAULT CURRENT_TIMESTAMP,
                        modified DATETIME DEFAULT CURRENT_TIMESTAMP
                    )
                """)


    def add_note(self, title="Новая заметка", content=""):
    
        repository = NoteRepository()
        repository.create_database()

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()