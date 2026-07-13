from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QTextEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)

from database.db import (
    add_note,
    get_notes,
    get_note,
    update_note,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.current_note = None

        self.setWindowTitle("KnowledgePad")
        self.resize(1200, 750)

        self.create_ui()
        self.load_notes()


    def create_ui(self):

        self.notes_list = QListWidget()
        self.notes_list.itemClicked.connect(self.open_note)

        self.new_button = QPushButton("➕ Новая заметка")
        self.new_button.clicked.connect(self.new_note)

        left = QVBoxLayout()
        left.addWidget(self.new_button)
        left.addWidget(self.notes_list)


        self.editor = QTextEdit()
        self.editor.textChanged.connect(self.save_current)


        right = QVBoxLayout()
        right.addWidget(self.editor)


        main = QHBoxLayout()

        left_widget = QWidget()
        left_widget.setLayout(left)

        right_widget = QWidget()
        right_widget.setLayout(right)


        main.addWidget(left_widget, 1)
        main.addWidget(right_widget, 4)


        container = QWidget()
        container.setLayout(main)

        self.setCentralWidget(container)


    def load_notes(self):

        self.notes_list.clear()

        for note_id, title in get_notes():
            item = f"{note_id}: {title}"
            self.notes_list.addItem(item)


    def new_note(self):

        note_id = add_note()

        self.current_note = note_id

        self.editor.clear()

        self.load_notes()


    def open_note(self, item):

        note_id = int(item.text().split(":")[0])

        self.current_note = note_id

        note = get_note(note_id)

        if note:
            self.editor.setText(note[1])


    def save_current(self):

        if self.current_note:
            update_note(
                self.current_note,
                self.editor.toPlainText()
            )