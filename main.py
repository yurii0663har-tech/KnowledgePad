import sys

from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow


from database.note_repository import NoteRepository
def main():

   


    def add_note(self, title="Новая заметка", content=""):
    
        repository = NoteRepository()
        repository.create_database()

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()