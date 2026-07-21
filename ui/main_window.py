from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QTextEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QMessageBox,
)

from PySide6.QtCore import QTimer

from database.db import (
    add_note,
    get_notes,
    get_note,
    update_note,
    delete_note,
    search_notes,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.current_note = None
        self.is_modified = False
        self.setWindowTitle("KnowledgePad")
        self.resize(1200, 750)

        self.timer = QTimer()
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.save_note)

        self.create_ui()
        self.load_notes()


    def create_ui(self):

        self.notes_list = QListWidget()
        self.notes_list.itemClicked.connect(self.open_note)

        self.search = QLineEdit()
        self.search.setPlaceholderText("🔍 Поиск заметок...")
        self.search.textChanged.connect(self.filter_notes)

        self.new_button = QPushButton("➕ Новая заметка")
        self.new_button.clicked.connect(self.new_note)

        self.delete_button = QPushButton("🗑 Удалить")
        self.delete_button.clicked.connect(self.delete_current_note)

        self.title = QLineEdit()
        self.title.setPlaceholderText("Название заметки")

        self.editor = QTextEdit()

        self.title.textChanged.connect(self.start_timer)
        self.editor.textChanged.connect(self.start_timer)

        left_layout = QVBoxLayout()
        left_layout.addWidget(self.search)
        left_layout.addWidget(self.new_button)
        left_layout.addWidget(self.delete_button)
        left_layout.addWidget(self.notes_list)

        right_layout = QVBoxLayout()
        right_layout.addWidget(self.title)
        right_layout.addWidget(self.editor)

        left_widget = QWidget()
        left_widget.setLayout(left_layout)

        right_widget = QWidget()
        right_widget.setLayout(right_layout)

        main_layout = QHBoxLayout()
        main_layout.addWidget(left_widget, 1)
        main_layout.addWidget(right_widget, 4)

        container = QWidget()
        container.setLayout(main_layout)

        self.setCentralWidget(container)


    def start_timer(self):

        if self.current_note:
            self.is_modified = True
            self.timer.start(2000)


    def save_note(self):

        if not self.current_note:
            return

        if not self.is_modified:
            return

        update_note(
            self.current_note,
            self.title.text(),
            self.editor.toPlainText()
        )

        self.is_modified = False


    def load_notes(self):

        self.notes_list.clear()

        notes = get_notes()

        for note_id, title in notes:
            self.notes_list.addItem(
            f"{note_id}: {title}"
        )

        if notes and self.current_note is None:
            first_item = self.notes_list.item(0)
            self.open_note(first_item)

        if notes and self.current_note is None:
            first_item = self.notes_list.item(0)
            self.open_note(first_item)


    def new_note(self):

        note_id = add_note()

        self.current_note = note_id

        self.title.setText("Новая заметка")
        self.editor.clear()

        self.load_notes()


    def open_note(self, item):

        note_id = int(item.text().split(":")[0])

        self.current_note = note_id

        note = get_note(note_id)

        if note:
        
            self.title.blockSignals(True)
            self.editor.blockSignals(True)

            self.title.setText(note[0])
            self.editor.setText(note[1])

            self.title.blockSignals(False)
            self.editor.blockSignals(False)

            self.is_modified = False


    def filter_notes(self, text):

        self.notes_list.clear()

        notes = search_notes(text)

        for note_id, title in notes:

            self.notes_list.addItem(
                f"{note_id}: {title}"
            )


    def delete_current_note(self):

        if not self.current_note:
            return

        answer = QMessageBox.question(
            self,
            "Удаление заметки",
            "Удалить выбранную заметку?",
            QMessageBox.Yes | QMessageBox.No
        )

        if answer == QMessageBox.Yes:

            delete_note(self.current_note)

            self.current_note = None
            self.title.clear()
            self.editor.clear()

            self.load_notes()
